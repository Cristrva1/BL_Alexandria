"""Unified, read-only view of the curated library.

`INDICE_IA.json` (compact, one entry per repo) and `INDICE_IA.detalle.json`
(rich detail by id) are the single source of truth. Every generator (human
guides, portable menu, explorer, scan fallback) reads them through this module
so that ordering, labels and derived fields are identical everywhere.
"""
from __future__ import annotations

import json
import re
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from repo_intelligence.core.io import catalog_update
from repo_intelligence.core.taxonomy import goal_memberships
from repo_intelligence.core.install_mode import decision as _decision
from repo_intelligence.core.install_mode import install_mode as _install_mode
from repo_intelligence.core.access import access_facts, access_routes

EXEC_LABELS: dict[str, tuple[str, str]] = {
    "local": ("🏠", "local"),
    "cloud": ("☁️", "cloud/API"),
    "hybrid": ("🔀", "híbrido"),
}
ROLE_LABELS: dict[str, tuple[str, str]] = {
    "platform": ("⚙️", "plataforma"),
    "runtime": ("🧩", "motor/runtime"),
    "library": ("📚", "librería/SDK"),
    "skill": ("🎨", "skill/prompt"),
    "directory": ("📂", "catálogo/recurso"),
    "app": ("🖥️", "app"),
}
SETUP_LABELS: dict[str, tuple[str, str]] = {
    "easy": ("🟢", "fácil"),
    "medium": ("🟡", "medio"),
    "hard": ("🟠", "difícil"),
    "heavy": ("🔴", "pesado"),
}
DECISION_LABELS: dict[str, tuple[str, str]] = {
    "use_now": ("✅", "Usar ahora"),
    "reference": ("📖", "Referencia"),
    "defer": ("⏳", "Diferir"),
}
STATUS_LABELS: dict[str, str] = {
    "archived": "⚠️ Archivado en GitHub: ya no recibe cambios.",
    "missing": "⚠️ El repositorio original ya no está disponible en GitHub; se conserva el clon local.",
    "local": "🧰 Carpeta interna del hub; no es un producto para instalar.",
    "alias": "🔁 Alias local de otro repo de la biblioteca.",
    "unverified": "⚠️ Procedencia y funcionalidad sin verificar; conservar como referencia.",
}


def slug(value: str) -> str:
    """ASCII slug used for file names (stable with the historical generator)."""
    text = re.sub(r"[^a-zA-Z0-9]+", "-", (value or "").lower()).strip("-")
    return text or "item"


def norm_id(value: str) -> str:
    return (value or "").lower().replace("_", "-").replace(".", "-")


def gh_anchor(heading: str) -> str:
    """Replicate GitHub's heading anchor algorithm (without duplicate suffixes)."""
    text = unicodedata.normalize("NFC", heading.strip().lower())
    kept = []
    for char in text:
        category = unicodedata.category(char)
        if char in {" ", "-", "_"} or category[0] in {"L", "N"} or category == "Mn":
            kept.append(char)
    return "".join(kept).replace(" ", "-")


def fmt_stars(value: Any) -> str:
    if not isinstance(value, int) or value < 0:
        return "—"
    if value >= 1_000_000:
        return f"{value / 1_000_000:.1f}M".replace(".0M", "M")
    if value >= 100_000:
        return f"{round(value / 1000)}k"
    if value >= 1000:
        return f"{value / 1000:.1f}k".replace(".0k", "k")
    return str(value)


def category_filename(num: int, title: str) -> str:
    return f"{int(num):02d}-{slug(title)}.md"


def md_cell(value: Any) -> str:
    """Make a value safe for a single Markdown table cell."""
    return str(value or "").replace("|", "\\|").replace("\n", " ").strip()


@dataclass
class Catalog:
    root: Path
    compact: dict[str, Any]
    detail: dict[str, Any]
    categories: list[dict[str, Any]]
    recipes: list[dict[str, Any]]
    model_guidance: dict[str, Any]
    repos: list[dict[str, Any]]
    by_id: dict[str, dict[str, Any]] = field(default_factory=dict)

    @property
    def meta(self) -> dict[str, Any]:
        return self.compact.get("meta", {})

    @property
    def checked_at(self) -> str:
        return str(self.meta.get("stars_checked") or self.meta.get("updated") or "")

    def category(self, num: int) -> dict[str, Any]:
        for cat in self.categories:
            if int(cat.get("num", -1)) == int(num):
                return cat
        return {"num": num, "title": f"Categoría {num}", "subs": [], "emoji": "📁", "desc": ""}

    def category_file(self, num: int) -> str:
        file = self.category(num).get("file")
        if file:
            return Path(file).name
        return category_filename(num, self.category(num).get("title", ""))

    def public_categories(self) -> list[dict[str, Any]]:
        return [cat for cat in self.categories if int(cat.get("num", 0)) > 0]

    def sub_order(self, num: int) -> list[str]:
        return [sub["key"] for sub in self.category(num).get("subs", [])]

    def sub_title(self, num: int, key: str | None) -> str:
        for sub in self.category(num).get("subs", []):
            if sub.get("key") == key:
                return sub.get("title") or key or ""
        return key or "Otros"

    def in_category(self, num: int, include_aliases: bool = True) -> list[dict[str, Any]]:
        repos = [r for r in self.repos if int(r.get("cat") or 0) == int(num)]
        if not include_aliases:
            repos = [r for r in repos if not r.get("alias_of")]
        order = {key: index for index, key in enumerate(self.sub_order(num))}
        return sorted(repos, key=lambda r: (order.get(r.get("sub") or "", 99), sort_key(r)))

    def grouped(self, num: int, include_aliases: bool = True) -> list[tuple[str, list[dict[str, Any]]]]:
        groups: list[tuple[str, list[dict[str, Any]]]] = []
        for repo in self.in_category(num, include_aliases=include_aliases):
            key = repo.get("sub") or ""
            if groups and groups[-1][0] == key:
                groups[-1][1].append(repo)
            else:
                groups.append((key, [repo]))
        return groups

    def picks(self, num: int) -> list[dict[str, Any]]:
        return [r for r in self.in_category(num, include_aliases=False) if r.get("pick")]

    def recipes_using(self, repo_id: str) -> list[dict[str, Any]]:
        return [rc for rc in self.recipes if repo_id in (rc.get("repos") or [])]

    def get(self, repo_id: str) -> dict[str, Any] | None:
        return self.by_id.get(repo_id) or self.by_id.get(norm_id(repo_id))


def sort_key(repo: dict[str, Any]) -> tuple[Any, ...]:
    stars = repo.get("stars") if isinstance(repo.get("stars"), int) else -1
    return (0 if repo.get("pick") else 1, -stars, (repo.get("name") or repo.get("id") or "").lower())


def canonical_repo_url(compact: dict, detail: dict) -> str:
    gh = compact.get("gh")
    return detail.get("repo") or detail.get("repo_url") or (f"https://github.com/{gh}" if gh else "")


def merge_repo(
    compact: dict[str, Any], detail: dict[str, Any], *, project_root: Path | None = None,
) -> dict[str, Any]:
    merged: dict[str, Any] = {**detail, **compact}
    merged["name"] = compact.get("name") or detail.get("name") or compact.get("id")
    merged["cat"] = int(compact.get("cat") if compact.get("cat") is not None else detail.get("cat") or 0)
    merged["alternatives"] = list(compact.get("alt") or detail.get("alternatives") or [])
    merged["combines_with"] = list(detail.get("combines_with") or [])
    merged["cases"] = list(detail.get("cases") or [])
    merged["repo_url"] = canonical_repo_url(compact, detail)
    merged["install_mode"] = _install_mode(compact, project_root=project_root)
    merged["decision"] = _decision(compact, project_root=project_root)
    merged["access"] = access_facts(merged)
    merged["routes"] = access_routes(merged)
    return merged


def is_public_repo(repo: dict) -> bool:
    return int(repo.get("cat") or 0) > 0 and not repo.get("alias_of")


def _has_pending_text(value: Any) -> bool:
    if isinstance(value, str):
        return value.strip() == "PENDIENTE" or "PENDIENTE:" in value
    if isinstance(value, dict):
        return any(_has_pending_text(item) for item in value.values())
    if isinstance(value, list):
        return any(_has_pending_text(item) for item in value)
    return False


def _is_draft(entry: dict, card: dict) -> bool:
    reviews = (card.get("editorial_review"), card.get("descripcion_revision"))
    return bool(
        entry.get("borrador") or card.get("borrador")
        or any(isinstance(review, dict) and review.get("status") == "draft" for review in reviews)
        or _has_pending_text(entry) or _has_pending_text(card)
    )


def validate_quality(compact: dict, detail: dict) -> None:
    """Las proyecciones son opcionales, pero deben existir y coincidir en ambos índices."""
    cards = detail["repos"]
    for entry in compact["repos"]:
        rid = entry["id"]
        card = cards.get(rid)
        if not isinstance(card, dict):
            raise ValueError(f"Falta la ficha de detalle de {rid}.")
        for key, section, field in (("complejidad", "complejidad_detalle", "nivel"),
                                    ("puntuacion", "calidad", "puntuacion"),
                                    ("grupo", "similares", "grupo")):
            if key not in entry and section not in card:
                continue
            data = card.get(section)
            value = data.get(field) if isinstance(data, dict) else None
            if key == "complejidad":
                valid = type(value) is int and value in range(1, 5)
            elif key == "puntuacion":
                valid = type(value) in (int, float) and 0 <= value <= 100
                if valid:
                    value = round(value)
            else:
                valid = isinstance(value, str) and bool(value.strip())
            if not valid or type(entry.get(key)) is not type(value) or entry[key] != value:
                raise ValueError(f"Índices discordantes para {rid}: {key} y {section}.{field}.")


def read_indices(root: Path, *, for_publication: bool = False) -> tuple[dict, dict]:
    """Validate the canonical inputs. Editorial readers may inspect drafts."""
    with catalog_update(root):
        compact = json.loads((root / "INDICE_IA.json").read_text(encoding="utf-8"))
        detail = json.loads((root / "INDICE_IA.detalle.json").read_text(encoding="utf-8"))
    entries = compact.get("repos") if isinstance(compact, dict) else None
    cards = detail.get("repos") if isinstance(detail, dict) else None
    if not isinstance(entries, list) or not entries or not isinstance(cards, dict) or not cards:
        raise ValueError("Los índices deben contener un catálogo y fichas de detalle.")
    categories = compact.get("categories")
    if not isinstance(categories, list) or not categories:
        raise ValueError("Faltan las categorías del catálogo.")
    numbers = {int(category["num"]) for category in categories}
    ids = set()
    for entry in entries:
        rid = entry.get("id") if isinstance(entry, dict) else None
        if not isinstance(rid, str) or not rid.strip() or rid in ids:
            raise ValueError(f"Identificador ausente o repetido en el índice compacto: {rid}")
        if int(entry["cat"]) not in numbers or not isinstance(cards.get(rid), dict) or not cards[rid]:
            raise ValueError(f"Falta la categoría o la ficha de detalle de {rid}.")
        ids.add(rid)
    if ids != cards.keys():
        raise ValueError("Los identificadores de ambos índices deben coincidir.")
    if for_publication:
        validate_quality(compact, detail)
        drafts = sorted(entry["id"] for entry in entries if _is_draft(entry, cards[entry["id"]]))
        if drafts:
            raise ValueError("Completa las fichas en borrador antes de publicar: " + ", ".join(drafts))
    return compact, detail


def load_catalog(project_root: Path | str, *, for_publication: bool = False) -> Catalog:
    root = Path(project_root)
    compact, detail = read_indices(root, for_publication=for_publication)
    repos = [merge_repo(entry, detail["repos"][entry["id"]], project_root=root) for entry in compact["repos"]]
    by_id: dict[str, dict[str, Any]] = {}
    memberships = goal_memberships(compact)
    for repo in repos:
        repo["goals"] = memberships[repo["id"]]
        by_id[repo["id"]] = repo
        by_id.setdefault(norm_id(repo["id"]), repo)
    categories = sorted(compact.get("categories", []), key=lambda c: int(c.get("num", 0)))
    return Catalog(
        root=root,
        compact=compact,
        detail=detail,
        categories=categories,
        recipes=list(compact.get("recipes", [])),
        model_guidance=dict(compact.get("model_guidance", {})),
        repos=repos,
        by_id=by_id,
    )
