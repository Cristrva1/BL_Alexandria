"""Alta de repos en el catálogo: ``repo-intelligence add``.

Reúne en un solo paso lo que antes hacían los scripts fechados de altas
(``catalog_expansion_20261116.py`` + ``apply_descripciones_4s.py`` +
``reciprocar_combinaciones.py``):

1. Lee y comprueba la visibilidad con la API de GitHub (``gh api``) antes de consultar
   el README, el árbol raíz o la última release.
2. Rechaza repos archivados, privados o ya catalogados (por id numérico, ``owner/repo``,
   URL o id del catálogo). Un repo de ``data/retired.json`` se rechaza salvo ``--force``.
3. Escribe la entrada compacta (``INDICE_IA.json``) y la ficha (``INDICE_IA.detalle.json``)
   con los campos de acceso, inicio, revisión editorial y las 4 secciones. Sin texto propio,
   deja marcadores ``PENDIENTE`` que los tests impiden publicar.
4. Valida y aplica ``combina_con``. La reciprocidad se completa sola dentro del límite de 6
   (misma política que ``analysis/combina_policy.py``). Con ``--ligero`` las combinaciones
   son opcionales (0 a 6) y la entrada queda exenta de la simetría.
5. Opcionalmente sugiere combinaciones (grupos ``alt``, subcategoría, áreas y hubs).

No instala ni ejecuta ningún proyecto catalogado.
"""
from __future__ import annotations

import base64
import glob
import hashlib
import importlib
import json
import re
import subprocess
import sys
from collections import Counter
from dataclasses import dataclass, field
from datetime import date as _date, datetime, timezone
from pathlib import Path
from typing import Any, Callable

from repo_intelligence.analysis.combina_policy import HUB_THRESHOLD, MAX_COMBOS, MIN_COMBOS, classify, combo_map, inbound
from repo_intelligence.core.io import catalog_update, read_json, write_catalog_batch
from repo_intelligence.core.catalog import is_public_repo, read_indices, slug
from repo_intelligence.core.taxonomy import goal_memberships, topic_repo_ids
from repo_intelligence.core.access import access_facts, access_routes
from repo_intelligence.tools.process import Limits, Outcome, run_tool

PENDING = "PENDIENTE"
LIGERO = "ligero"
ROLE = {"skill": "skill", "reference": "directory", "library": "library", "app": "app", "server": "platform", "model": "runtime",
        "mcp": "runtime", "agent": "app", "framework": "library", "engine": "runtime", "template": "library", "plugin": "library"}
AVOID = {"library": "buscas una aplicación lista y no quieres preparar un proyecto de código",
         "framework": "buscas una aplicación lista y no quieres preparar un proyecto de código",
         "mcp": "necesitas un producto autónomo y esta pieza requiere un cliente MCP",
         "reference": "necesitas una aplicación lista para ejecutar en lugar de material de consulta",
         "model": "no tienes el hardware o no aceptas la licencia de los pesos",
         "engine": "no quieres preparar modelos, dependencias y hardware propios",
         "server": "no quieres mantener un servidor, sus copias de seguridad y sus actualizaciones",
         "agent": "necesitas una herramienta estable y auditada para datos sensibles",
         "app": "necesitas una instalación sin cuentas ni dependencias adicionales",
         "skill": "no usas un agente compatible con skills",
         "plugin": "no usas el anfitrión para el que se publica el plugin",
         "template": "buscas una aplicación lista y no quieres preparar un proyecto de código"}
MANIFESTS = {"pyproject.toml", "package.json", "Cargo.toml", "go.mod", "CMakeLists.txt", "pom.xml", "build.gradle", "composer.json",
             "Gemfile", "requirements.txt", "Dockerfile", "docker-compose.yml", "compose.yaml", "mix.exs", "setup.py", "Makefile"}
AI_GROUPS = ("local", "local_choice", "optional", "required", "depends")
STALE_DAYS = 365
GITHUB_REPO = re.compile(r"[A-Za-z0-9][A-Za-z0-9-]*/[A-Za-z0-9_.-]+")


class AddError(RuntimeError):
    """Error de alta que detiene el lote completo (no se escribe nada)."""


class VisibilityError(AddError):
    """Rechazo anónimo cuando la identidad pública no está confirmada."""

    def __init__(self):
        super().__init__("Se requiere un repositorio público en GitHub.")


GhFn = Callable[[str], dict]


def gh_api(path: str) -> dict:
    """``gh api <path>`` autenticado. Lanza ``AddError`` si falla."""
    limits = Limits.load()
    result, raw = run_tool(["gh", "api", path], Path.cwd(), limits=Limits(min(60, limits.seconds), limits.max_bytes))
    if result != Outcome.OK:
        raise AddError(f"Consulta de GitHub sin confirmar ({result.name})")
    try:
        data = json.loads(raw)
        if not isinstance(data, dict):
            raise ValueError
        return data
    except ValueError:
        raise AddError("Respuesta de GitHub inválida") from None


def today() -> str:
    return _date.today().isoformat()


# --------------------------------------------------------------------------------------------
# Lectura de GitHub
# --------------------------------------------------------------------------------------------

def _valid_repo_name(name: str) -> bool:
    return isinstance(name, str) and bool(GITHUB_REPO.fullmatch(name)) and name.split("/")[1] not in {".", ".."}


def _is_public_identity(meta: dict) -> bool:
    return (isinstance(meta, dict) and _valid_repo_name(meta.get("full_name"))
            and type(meta.get("id")) is int and meta["id"] > 0
            and meta.get("private") is False and meta.get("visibility") in (None, "public"))


def public_metadata(full_name: str, gh: GhFn) -> dict:
    """Lee únicamente la identidad y descarta diagnósticos del proveedor que la identifiquen."""
    if not _valid_repo_name(full_name):
        raise VisibilityError()
    try:
        meta = gh(f"repos/{full_name}")
    except (AddError, OSError, subprocess.SubprocessError, ValueError):
        raise VisibilityError() from None
    if not _is_public_identity(meta):
        raise VisibilityError()
    return meta


def fetch_identity(full_name: str, gh: GhFn = gh_api) -> dict:
    """Metadatos y fuentes de un repositorio cuya visibilidad ya se comprobó."""
    return _fetch_evidence(public_metadata(full_name, gh), gh)


def _fetch_evidence(meta: dict, gh: GhFn) -> dict:
    out: dict[str, Any] = {"metadata": meta}
    try:
        out["readme"] = gh(f"repos/{meta['full_name']}/readme")
    except AddError as error:
        out["readme_error"] = str(error)
    try:
        out["tree"] = gh(f"repos/{meta['full_name']}/git/trees/{meta.get('default_branch') or 'HEAD'}")
    except AddError:
        out["tree"] = {"sha": None, "tree": []}
    try:
        rel = gh(f"repos/{meta['full_name']}/releases/latest")
        if rel.get("tag_name"):
            out["release"] = f"{rel['tag_name']} ({(rel.get('published_at') or '')[:10]})"
    except AddError:
        pass
    return out


def verified_blob(document: dict, full: str) -> bytes:
    """Comprueba la procedencia y el identificador Git de los bytes recibidos."""
    if not isinstance(document, dict) or document.get("encoding", "base64") != "base64":
        return b""
    url, encoded = document.get("html_url"), document.get("content")
    if not isinstance(url, str) or not isinstance(encoded, str):
        return b""
    if not re.fullmatch(rf"https://github\.com/{re.escape(full)}/blob/[^?#\s]+/[^?#\s]+", url, re.I):
        return b""
    if any(part in (".", "..") for part in url.split("/")) or len(encoded) > Limits.load().max_bytes:
        return b""
    try:
        raw = base64.b64decode("".join(encoded.split()), validate=True)
    except ValueError:
        return b""
    sha = hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()
    return raw if sha == document.get("sha") else b""


def revision_source(spec: dict, fetched: dict, gh: GhFn) -> tuple[dict, str]:
    """Prefer the README, then an explicitly cited file pinned to this repository."""
    readme = fetched.get("readme") or {}
    full = fetched["metadata"]["full_name"]
    pattern = rf"https://github\.com/{re.escape(full)}/blob/([0-9a-f]{{40}})/([^?#]+)"

    def decoded(document: dict) -> str:
        try:
            return verified_blob(document, full).decode("utf-8").strip()
        except UnicodeError:
            return ""

    text = decoded(readme)
    if text:
        return readme, text
    for url in spec.get("fuentes") or []:
        match = re.fullmatch(pattern, url, re.IGNORECASE)
        if match:
            revision, path = match.groups()
            try:
                document = gh(f"repos/{full}/contents/{path}?ref={revision}")
            except AddError:
                continue
            text = decoded(document) if isinstance(document, dict) else ""
            if text and document.get("html_url") == url:
                return document, text
    return {}, ""


def summary(meta: dict) -> dict:
    """Ficha breve de identidad (lo que se imprime y se guarda en el informe)."""
    return {"full_name": meta.get("full_name"), "github_id": meta.get("id"), "stars": meta.get("stargazers_count"),
            "license": (meta.get("license") or {}).get("spdx_id"), "pushed_at": (meta.get("pushed_at") or "")[:10],
            "archived": bool(meta.get("archived")), "topics": list(meta.get("topics") or []), "homepage": meta.get("homepage") or None,
            "default_branch": meta.get("default_branch"), "language": meta.get("language"), "description": meta.get("description")}


# --------------------------------------------------------------------------------------------
# Comprobaciones
# --------------------------------------------------------------------------------------------

def _norm_url(value: str | None) -> str:
    return (value or "").lower().rstrip("/").removesuffix(".git").replace("http://", "https://").replace("://www.", "://")


def _same_retired_repo(meta: dict, entry: dict) -> bool:
    return (bool(meta.get("id")) and entry.get("github_id") == meta["id"]
            or (entry.get("gh") or "").lower() == meta["full_name"].lower())


def check_identity(meta: dict, rid: str, compact: dict, retired: dict, *, force: bool = False, now: str | None = None) -> tuple[list[str], list[str]]:
    """Devuelve (errores, avisos). Un error impide el alta."""
    if not _is_public_identity(meta):
        return [str(VisibilityError())], []
    errors: list[str] = []
    warnings: list[str] = []
    full = (meta.get("full_name") or "").lower()
    url = _norm_url(meta.get("html_url") or f"https://github.com/{full}")
    if meta.get("archived"):
        errors.append(f"{full}: archivado en GitHub")
    for repo in compact.get("repos", []):
        if repo.get("alias_of"):
            continue
        same_id = meta.get("id") and repo.get("github_id") == meta.get("id")
        same_name = (repo.get("gh") or "").lower() == full
        same_url = _norm_url(f"https://github.com/{repo.get('gh')}") == url if repo.get("gh") else False
        if same_id or same_name or same_url:
            errors.append(f"{full}: ya está en el catálogo como «{repo['id']}»")
        elif repo.get("id") == rid:
            errors.append(f"{full}: el id «{rid}» ya lo usa {repo.get('gh')}")
    for gone in retired.get("repos", []):
        if _same_retired_repo(meta, gone):
            text = f"{full}: retirado en data/retired.json (motivo «{gone.get('reason')}»)"
            (warnings if force else errors).append(text + (" — se añade por --force" if force else "; usa --force para reincorporarlo"))
    pushed = (meta.get("pushed_at") or "")[:10]
    if pushed:
        ref = datetime.fromisoformat(now or today())
        age = (ref - datetime.fromisoformat(pushed)).days
        if age > STALE_DAYS:
            warnings.append(f"{full}: sin push desde {pushed} ({age} días)")
    return errors, warnings


# --------------------------------------------------------------------------------------------
# Construcción de entradas
# --------------------------------------------------------------------------------------------

def _curation_base(root: Path, date: str):
    """Helpers de acceso e inicio compartidos con las migraciones fechadas (scripts/)."""
    scripts = str(root / "scripts")
    if scripts not in sys.path:
        sys.path.insert(0, scripts)
    base = importlib.import_module("document_curation_20261114")
    base.DATE = date
    return base


def default_spec(full_name: str, meta: dict, *, cat: int, sub: str, kind: str = "app", rid: str | None = None,
                 name: str | None = None, one: str | None = None) -> dict:
    """Spec mínima para un alta individual: lo no aportado queda como ``PENDIENTE``."""
    rid = rid or slug_id(meta.get("name") or full_name.split("/")[-1])
    gh_desc = (meta.get("description") or "").strip()
    pending_one = one or f"{PENDIENTE_TXT} descripción en español (GitHub: {gh_desc[:90]})"
    return {"gh": meta.get("full_name") or full_name, "id": rid, "name": name or meta.get("name") or rid, "cat": cat, "sub": sub,
            "kind": kind, "one": pending_one, "how": f"{PENDIENTE_TXT} cómo funciona.",
            "examples": [f"{PENDIENTE_TXT} ejemplo 1", f"{PENDIENTE_TXT} ejemplo 2"],
            "try": [f"{PENDIENTE_TXT} primera prueba", f"{PENDIENTE_TXT} resultado esperado"],
            "tags": list(meta.get("topics") or [])[:5],
            "que_es": f"{PENDIENTE_TXT} ¿Qué es?", "que_hace": f"{PENDIENTE_TXT} ¿Qué hace?", "como_lo_hace": f"{PENDIENTE_TXT} ¿Cómo lo hace?",
            "fuentes": [meta.get("html_url") or f"https://github.com/{full_name}"], "borrador": True}


PENDIENTE_TXT = PENDING + ":"


def slug_id(value: str) -> str:
    out = "".join(ch.lower() if ch.isalnum() else "-" for ch in value)
    while "--" in out:
        out = out.replace("--", "-")
    return out.strip("-")


def validate_spec(spec: dict, compact: dict, *, batch_ids: set[str]) -> list[str]:
    errors = []
    rid = spec.get("id") or "?"
    for key in ("gh", "id", "cat", "sub", "kind", "one"):
        if not spec.get(key) and spec.get(key) != 0:
            errors.append(f"{rid}: falta «{key}»")
    if spec.get("kind") and spec["kind"] not in ROLE:
        errors.append(f"{rid}: tipo «{spec['kind']}» desconocido ({', '.join(sorted(ROLE))})")
    if not spec.get("borrador"):
        if not 60 <= len(spec.get("one") or "") <= 175:
            errors.append(f"{rid}: «one» debe tener 60-175 caracteres (tiene {len(spec.get('one') or '')})")
        if len(spec.get("examples") or []) != 2 or len(spec.get("try") or []) != 2:
            errors.append(f"{rid}: hacen falta 2 «examples» y «try» = [acción, resultado]")
        for f in ("que_es", "que_hace", "como_lo_hace", "how"):
            if not (spec.get(f) or "").strip():
                errors.append(f"{rid}: falta «{f}»")
        if not spec.get("fuentes"):
            errors.append(f"{rid}: faltan «fuentes»")
    cats = {int(c["num"]): {s["key"] for s in c.get("subs", [])} for c in compact.get("categories", [])}
    if spec.get("cat") is not None and int(spec["cat"]) not in cats:
        errors.append(f"{rid}: la categoría {spec['cat']} no existe")
    elif spec.get("sub") and spec["sub"] not in cats.get(int(spec["cat"]), set()):
        errors.append(f"{rid}: la subcategoría «{spec['sub']}» no existe en la categoría {spec['cat']}")
    ids = {r["id"] for r in compact.get("repos", []) if not r.get("alias_of")} | batch_ids
    combos = spec.get("combina_con") or []
    ligero = bool(spec.get("ligero"))
    lo = 0 if ligero or spec.get("borrador") else MIN_COMBOS
    if not lo <= len(combos) <= MAX_COMBOS:
        errors.append(f"{rid}: combina_con debe tener {lo}-{MAX_COMBOS} elementos (tiene {len(combos)}); usa --ligero para 0-{MAX_COMBOS}")
    seen = set()
    for combo in combos:
        cid = combo.get("id")
        if cid not in ids:
            errors.append(f"{rid}: combina_con apunta a «{cid}», que no existe")
        if cid == rid or cid in seen:
            errors.append(f"{rid}: combina_con repetido o autorreferente ({cid})")
        if cid in set(spec.get("alt") or []):
            errors.append(f"{rid}: «{cid}» es alternativa, no combinación")
        if not (combo.get("motivo") or "").strip():
            errors.append(f"{rid}: «{cid}» sin motivo")
        seen.add(cid)
    return errors


def build_entries(spec: dict, fetched: dict, root: Path, date: str, lote: str) -> tuple[dict, dict]:
    """Entrada compacta + ficha de detalle a partir de la spec y la identidad leída."""
    base = _curation_base(root, date)
    meta = fetched["metadata"]
    readme, text = fetched["revision_source"]
    readme = readme or {"html_url": meta["html_url"], "sha": None}
    rid = spec["id"]
    entry = {"id": rid, "kind": spec["kind"], "cat": int(spec["cat"]), "sub": spec["sub"], "one": spec["one"]}
    groups = {"local": base.LOCAL, "local_choice": base.LOCAL_CHOICE, "optional": base.OPTIONAL, "required": base.REQUIRED,
              "depends": base.PROVIDER}
    for key, group in groups.items():
        (group.add if spec.get("ai") == key else group.discard)(rid)
    (base.READY.add if spec.get("ready") else base.READY.discard)(rid)
    if spec.get("cmd"):
        base.ENTRY_COMMANDS[rid] = spec["cmd"]
    else:
        base.ENTRY_COMMANDS.pop(rid, None)
    if text:
        access = base.access_profile(entry, readme, text)
        access["antigravity"] = "not_documented"
        access.update(spec.get("access") or {})
    else:
        access = access_facts({})
    if text:
        start = base.starting(entry, readme, text, access, meta)
    else:
        start = {"audience": "unconfirmed", "kind": "unconfirmed", "command": "", "command_status": "unconfirmed",
                 "prerequisites": [], "steps": ["Completar la revisión de la documentación original."],
                 "entry_url": "", "source": None, "checked_at": date}
    if text and spec.get("url"):
        start["entry_url"] = spec["url"]
    if text and spec.get("steps"):
        start["steps"] = list(spec["steps"])
    lic = spec.get("license") or (meta.get("license") or {}).get("spdx_id")
    ligero = bool(spec.get("ligero"))
    repo = {"id": rid, "name": spec.get("name") or rid, "cat": int(spec["cat"]), "sub": spec["sub"], "role": ROLE[spec["kind"]],
            "exec": "hybrid" if access.get("api") in {"optional", "required", "depends"} else "local",
            "setup": spec.get("setup", "medium"), "mcp": spec["kind"] == "mcp" or bool(spec.get("mcp")),
            "prov": list(spec.get("prov") or []), "tags": list(spec.get("tags") or []), "stars": meta.get("stargazers_count", 0),
            "gh": meta["full_name"], "lib": False, "pick": False, "one": spec["one"], "alt": [], "doc": f"human/fichas/{slug(rid)}.md",
            "github_id": meta["id"], "lang": meta.get("language"), "license": lic, "added_at": date, "github_checked": date,
            "goals": list(spec.get("goals") or []), "source_archived": False}
    if ligero:
        repo["nivel"] = LIGERO
    if spec.get("borrador"):
        repo["borrador"] = True
    repo["routes"] = access_routes({"access": access})
    files = [i["path"] for i in (fetched.get("tree") or {}).get("tree", []) if i.get("type") == "blob"]
    manifests = [p for p in files if p in MANIFESTS]
    limits = "Revisar la versión, la licencia y los requisitos del README. La revisión es documental y no acredita una instalación ejecutada."
    if int(spec["cat"]) == 16:
        limits += " Las pruebas activas requieren un alcance autorizado y un entorno adecuado."
    if spec.get("caveat"):
        limits += " " + spec["caveat"].strip()
    scenarios = list(spec.get("examples") or [])
    action, success = (list(spec.get("try") or []) + ["", ""])[:2]
    detail = {
        "name": repo["name"], "cat": repo["cat"], "sub": repo["sub"], "desc": spec["one"], "how": spec.get("how") or "",
        "install": "Sigue la instalación y el ejemplo mínimo en " + (readme.get("html_url") or meta.get("html_url")),
        "cases": scenarios or [spec["one"]], "stack": ", ".join([v for v in [meta.get("language"), *manifests] if v]),
        "choose_if": "Tu objetivo encaja con estos ejemplos: " + "; ".join(scenarios), "avoid_if": spec.get("avoid") or AVOID[spec["kind"]],
        "limits": limits, "combines_with": [], "alternatives": [], "repo": meta.get("html_url"), "homepage": meta.get("homepage") or None,
        "license": lic, "lang": meta.get("language"), "updated": date, "doc": f"human/fichas/{slug(rid)}.md",
        "access": access, "getting_started": start, "first_step": start["steps"][0],
        "sources": {"readme_blob_sha": (fetched.get("readme") or {}).get("sha"), "root_tree_sha": (fetched.get("tree") or {}).get("sha"),
                    "readme_url": (fetched.get("readme") or {}).get("html_url"), "github_checked": date, "collection": f"altas-{lote}"},
        "why": "Usos propuestos: " + "; ".join(scenarios) + ".", "models": spec.get("models") or access["api_note"],
        "source_archived": False,
        "practical_examples": [{"scenario": s, "status": "illustrative"} for s in scenarios],
        "first_try": {"action": action, "success": success, "execution": "proposed_not_executed"},
        "editorial_review": {"status": "draft" if spec.get("borrador") else "source_reviewed", "checked_at": date,
                             "source": readme.get("html_url"), "source_blob_sha": readme.get("sha"),
                             "previous_category": [repo["cat"], repo["sub"]], "category_verdict": "confirmed",
                             "note": spec.get("note") or access.get("api_note", ""),
                             "checks": ["identity", "category", "examples", "installation_source", "api_costs", "claude_code", "codex",
                                        "antigravity", "local_model"], "installation_tested": False},
    }
    if not text:
        detail["editorial_review"].update(status="pending", checks=["identity"], source=None, category_verdict="pending")
        detail["install"] = start["steps"][0]
        detail["models"] = access["api_note"]
        detail["limits"] = "Documentación de acceso e instalación pendiente de revisión."
    if ligero:
        detail["nivel"] = LIGERO
    if spec.get("cmd") and spec["cmd"] not in text:
        detail.setdefault("_avisos", []).append(f"el comando de entrada «{spec['cmd']}» no aparece en el README")
    apply_four_sections(detail, spec, fetched, date, lote)
    if not text:
        detail["descripcion_revision"]["status"] = "pending"
    return repo, detail


def four_section_record(spec: dict, fetched: dict, date: str) -> dict:
    meta = fetched["metadata"]
    github = {"name_with_owner": meta["full_name"], "archived": bool(meta.get("archived")), "pushed_at": (meta.get("pushed_at") or "")[:10],
              "license": (meta.get("license") or {}).get("spdx_id"), "primary_language": meta.get("language"), "checked_at": date}
    if fetched.get("release"):
        github["latest_release"] = fetched["release"]
    record = {k: spec[k] for k in ("que_es", "que_hace", "como_lo_hace") if spec.get(k)}
    record["combina_con"] = [dict(c) for c in spec.get("combina_con") or []]
    if spec.get("notas"):
        record["notas"] = spec["notas"]
    record["fuentes"] = list(spec.get("fuentes") or [])
    record["github"] = github
    return record


def apply_four_sections(detail: dict, spec: dict, fetched: dict, date: str, lote: str) -> None:
    rec = four_section_record(spec, fetched, date)
    for f in ("que_es", "que_hace", "como_lo_hace"):
        detail[f] = (rec.get(f) or "").strip()
    detail["combina_con"] = [{k: v for k, v in {"id": c["id"], "motivo": (c.get("motivo") or "").strip(),
                                                 "orden_instalacion": (c.get("orden_instalacion") or "").strip()}.items() if v}
                             for c in rec["combina_con"]]
    detail["combines_with"] = [c["id"] for c in detail["combina_con"]]
    if rec.get("notas"):
        detail["descripcion_notas"] = rec["notas"].strip()
    if (spec.get("licencia_nota") or "").strip():
        detail["licencia_nota"] = spec["licencia_nota"].strip()
    detail["descripcion_fuentes"] = rec["fuentes"]
    detail["descripcion_revision"] = {"batch": f"altas-{lote}", "checked_at": date,
                                      "status": "draft" if spec.get("borrador") else "source_reviewed", "installation_tested": False}
    detail["descripcion_github"] = rec["github"]


# --------------------------------------------------------------------------------------------
# Combinaciones
# --------------------------------------------------------------------------------------------

def ligero_ids(compact: dict) -> set[str]:
    return {r["id"] for r in compact.get("repos", []) if r.get("nivel") == LIGERO}


def suggest_combos(rid: str, compact: dict, detail: dict, limit: int = MAX_COMBOS) -> list[dict]:
    """Combinaciones candidatas para ``rid`` con su razón. No escribe nada.

    Señales (de más a menos peso): lo que ya combinan sus alternativas (3), repos del mismo
    tema práctico en otra subcategoría (2), hubs de su categoría (1) y repos de su categoría
    en otra subcategoría (0,5). Los repos de su misma subcategoría suelen competir con él, así
    que solo cuentan si los combina una alternativa.
    Nunca propone alternativas, retirados, alias ni combinaciones ya presentes.
    """
    repos = {r["id"]: r for r in compact.get("repos", []) if is_public_repo(r)}
    me = repos.get(rid)
    if not me:
        raise AddError(f"«{rid}» no está en el catálogo")
    alts = set(me.get("alt") or [])
    own = {c["id"] for c in (detail.get(rid) or {}).get("combina_con") or []}
    combos = combo_map(detail)
    hub_counts = Counter(t for ts in combos.values() for t in ts)
    score: dict[str, float] = Counter()
    why: dict[str, list[str]] = {}

    def vote(cid: str, pts: float, reason: str) -> None:
        if cid == rid or cid in alts or cid in own or cid not in repos:
            return
        score[cid] += pts
        why.setdefault(cid, [])
        if reason not in why[cid]:
            why[cid].append(reason)

    for alt in alts:
        for cid in combos.get(alt, []):
            vote(cid, 3, f"lo combina {repos.get(alt, {}).get('name', alt)}, alternativa de este repo")
    for cid, n in hub_counts.items():
        if n >= HUB_THRESHOLD and cid in repos and repos[cid]["cat"] == me["cat"]:
            vote(cid, 1, f"hub de la categoría {me['cat']} ({n} repos lo combinan)")
    for area in (compact.get("discovery") or {}).get("areas", []):
        for topic in area.get("topics", []):
            members = topic_repo_ids(topic, repos)
            if rid in members:
                for cid in members:
                    if repos[cid]["sub"] != me["sub"]:
                        vote(cid, 2, f"misma área práctica ({area.get('title')} › {topic.get('title')})")
    for cid, r in repos.items():
        if r["cat"] == me["cat"] and r["sub"] != me["sub"]:
            vote(cid, 0.5, f"misma categoría, otra subcategoría ({r['sub']})")
    ranked = sorted(score, key=lambda c: (-score[c], -(repos[c].get("stars") or 0), c))[:limit]
    return [{"id": c, "puntos": score[c], "razon": "; ".join(why[c]),
             "motivo": f"Sugerida por {why[c][0]}. Revisa que la integración tenga sentido antes de publicarla.",
             "orden_instalacion": f"Instala primero {repos[rid]['name']} y después {repos[c]['name']}; comprueba cada pieza por separado."}
            for c in ranked]


def reciprocate(detail: dict, names: dict[str, str], *, exempt: set[str], only_sources: set[str] | None = None) -> dict[str, list[dict]]:
    """Añade la combinación recíproca B→A cuando A→B no la cumple la política y B tiene hueco (< 6).

    Igual que ``scripts/reciprocar_combinaciones.py``: no inventa integraciones, cita el motivo de A.
    Devuelve las altas por destino. Los repos exentos (``ligero``) no reciben recíprocas.
    """
    additions: dict[str, list[dict]] = {}
    for a, b in classify(combo_map(detail), exempt=exempt)["violation"]:
        if only_sources is not None and a not in only_sources and b not in only_sources:
            continue
        if len(detail[b].get("combina_con") or []) + len(additions.get(b, [])) >= MAX_COMBOS:
            continue
        src = next(c for c in detail[a]["combina_con"] if c["id"] == b)
        motivo = src["motivo"].strip().rstrip(".")
        additions.setdefault(b, []).append({
            "id": a, "motivo": f"Combinación recíproca: {names.get(a, a)} lo enlaza como «{motivo}».",
            "orden_instalacion": f"Orden indicado desde {names.get(a, a)}: {(src.get('orden_instalacion') or 'sin orden específico').strip()}",
            "reciproca_de": a})
    for b, new in additions.items():
        detail[b]["combina_con"] = list(detail[b].get("combina_con") or []) + new
        detail[b]["combines_with"] = [c["id"] for c in detail[b]["combina_con"]]
    return additions


def sync_four_files(root: Path, additions: dict[str, list[dict]], extra: dict[str, dict] | None = None) -> dict[str, dict]:
    """Copia las recíprocas al lote de ``curation/descripciones-4s`` que define cada destino."""
    last: dict[str, str] = {}
    for f in sorted(glob.glob(str(root / "curation/descripciones-4s/*.json"))):
        for rid, e in (json.loads(Path(f).read_text(encoding="utf8")).get("repos") or {}).items():
            if isinstance(e, dict) and e.get("combina_con"):
                last[rid] = f
    files: dict[str, dict] = dict(extra or {})
    for b, new in additions.items():
        f = last.get(b)
        if extra:
            f = next((k for k, doc in extra.items() if b in doc.get("repos", {})), f)
        if not f:
            continue
        if f not in files:
            files[f] = json.loads(Path(f).read_text(encoding="utf8"))
        doc = files[f]
        entry = doc.setdefault("repos", {}).setdefault(b, {"combina_con": []})
        have = {c["id"] for c in entry.get("combina_con") or []}
        entry["combina_con"] = list(entry.get("combina_con") or []) + [dict(n) for n in new if n["id"] not in have]
    return files


# --------------------------------------------------------------------------------------------
# Lote completo
# --------------------------------------------------------------------------------------------

@dataclass
class AddResult:
    added: list[dict] = field(default_factory=list)
    skipped: list[dict] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    reciprocal: dict[str, list[str]] = field(default_factory=dict)
    new_subs: list[str] = field(default_factory=list)
    written: list[str] = field(default_factory=list)
    compact: dict | None = None  # índices resultantes (también en simulación), para la evaluación de calidad
    detail: dict | None = None


def load_batch(path: Path) -> dict:
    text = path.read_text(encoding="utf8")
    if path.suffix.lower() in {".yaml", ".yml"}:
        import yaml
        return yaml.safe_load(text)
    return json.loads(text)


def _declare_subs(compact: dict, subs: list[dict], result: AddResult) -> None:
    for s in subs or []:
        cat = next((c for c in compact["categories"] if int(c["num"]) == int(s["cat"])), None)
        if cat is None:
            raise AddError(f"subcategoría nueva {s}: la categoría no existe")
        if s["key"] in {x["key"] for x in cat.get("subs", [])}:
            continue
        cat.setdefault("subs", []).append({"key": s["key"], "title": s["title"]})
        result.new_subs.append(f"{s['cat']}/{s['key']}")


def recount(compact: dict, date: str) -> None:
    for cat in compact["categories"]:
        cat["count"] = sum(int(r["cat"]) == int(cat["num"]) and not r.get("alias_of") for r in compact["repos"])
    memberships = goal_memberships(compact)
    for goal in (compact.get("discovery") or {}).get("goals", []):
        members = [r for r in compact["repos"] if goal["id"] in memberships[r["id"]]]
        goal["categories"] = sorted({r["cat"] for r in members})
    total = sum(is_public_repo(r) for r in compact["repos"])
    compact["meta"]["updated"] = date
    compact["meta"]["title"] = f"Índice IA — {total} repos curados de IA, automatización y herramientas"


def run_add(root: Path, batch: dict, *, gh: GhFn | None = None, force: bool = False, ligero: bool = False, simulate: bool = False,
            date: str | None = None, fetched_cache: dict[str, dict] | None = None) -> AddResult:
    """Da de alta un lote. Si cualquier repo falla la validación, no escribe nada."""
    with catalog_update(root, recover=not simulate):
        return _add(root, batch, gh or gh_api, force, ligero, simulate, date, fetched_cache)


def _add(root: Path, batch: dict, gh: GhFn, force: bool, ligero: bool, simulate: bool,
         date: str | None, fetched_cache: dict | None) -> AddResult:
    date = date or batch.get("fecha") or today()
    lote = batch.get("lote") or f"manual-{date}"
    compact, detail_doc = read_indices(root)
    detail = detail_doc["repos"]
    retired_path = root / "data/retired.json"
    retired = read_json(retired_path, {})
    active_retirements = retired.get("repos", [])
    result = AddResult()
    if not isinstance(lote, str) or not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9._-]*", lote):
        raise AddError("Nombre de lote inválido")
    if not isinstance(date, str) or not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", date):
        raise AddError("Fecha de lote inválida")
    try:
        _date.fromisoformat(date)
    except ValueError:
        raise AddError("Fecha de lote inválida") from None
    specs = [dict(s) for s in batch.get("repos") or []]
    for s in specs:
        if ligero:
            s.setdefault("ligero", True)
    skipped_ids: set[str] = set()
    errors: list[str] = []
    built: list[tuple[dict, dict]] = []
    known = {"repos": list(compact["repos"])}
    for spec in specs:
        full = spec.get("gh") or ""
        try:
            fetched = (fetched_cache or {}).get(full.lower())
            meta = fetched.get("metadata") if fetched else public_metadata(full, gh)
            if not _is_public_identity(meta):
                raise VisibilityError()
        except VisibilityError as error:
            result.skipped.append({"motivo": str(error)})
            skipped_ids.add(spec.get("id"))
            continue
        if fetched and meta.get("full_name", "").lower() != full.lower():
            raise AddError("La identidad en caché no coincide con la solicitud")
        if meta.get("full_name", "").lower() != full.lower():
            result.warnings.append(f"{full}: el nombre canónico es {meta.get('full_name')}; se usa ese")
            spec["gh"] = meta["full_name"]
        errs, warns = check_identity(meta, spec.get("id") or "", known, retired, force=force, now=date)
        result.warnings += warns
        if errs:
            result.skipped.append({"gh": full, "motivo": "; ".join(errs), **summary(meta)})
            skipped_ids.add(spec.get("id"))
            continue
        if "access" in spec:
            allowed = set("antigravity api api_note claude_code codex cost cost_note hardware hardware_note local_model "
                          "local_note mode offline other_access scope sources subscription_note".split())
            spec["access"] = {k: v for k, v in (spec["access"] or {}).items() if k in allowed}
        spec["combina_con"] = [{k: v for k, v in c.items()
                                if k in {"id", "motivo", "orden_instalacion", "evidencia", "reciproca_de"}}
                               for c in spec.get("combina_con") or []]
        if not spec.get("id"):
            errors.append(f"{full}: falta el id editorial")
            continue
        fetched = fetched or _fetch_evidence(meta, gh)
        if not verified_blob(fetched.get("readme"), meta["full_name"]):
            fetched = {**fetched, "readme": {}}
        evidence = revision_source(spec, fetched, gh)
        fetched = {**fetched, "revision_source": evidence}
        if not evidence[1]:
            spec["borrador"] = True
            result.warnings.append(f"{full}: pendiente de documentación con contenido y revisión identificable.")
        known["repos"].append({"id": spec["id"], "github_id": meta["id"], "gh": meta["full_name"]})
        built.append((spec, fetched))
    # validación con los ids del lote que sí pasan
    kept_ids = {s["id"] for s, *_ in built}
    skipped_ids -= {r["id"] for r in known["repos"]}
    declared_subs = [{k: v for k, v in sub.items() if k in {"cat", "key", "title"}}
                     for sub in batch.get("subcategorias_nuevas") or []]
    if built:
        _declare_subs(compact, declared_subs, result)
    for spec, *_ in built:
        if any(c.get("id") in skipped_ids for c in spec.get("combina_con") or []):
            result.warnings.append(f"{spec['id']}: se quitan combinaciones con repos omitidos del lote")
        spec["combina_con"] = [c for c in spec.get("combina_con") or [] if c.get("id") not in skipped_ids]
        spec["alt"] = [a for a in spec.get("alt") or [] if a not in skipped_ids]
        errors += validate_spec(spec, compact, batch_ids=kept_ids)
    if errors:
        raise AddError("Lote no válido:\n- " + "\n- ".join(errors))
    four_path = root / f"curation/descripciones-4s/48-altas-{lote}.json"
    four_doc = read_json(four_path, {}) if built else {}
    four_doc.setdefault("batch", f"altas-{lote}")
    four_doc.setdefault("checked_at", date)
    four_doc.setdefault("method", batch.get("metodo") or (
        "Lectura del README y la documentación oficial enlazada; estado del repositorio leído con la "
        "API de GitHub autenticada. No se instaló ni ejecutó ningún proyecto."))
    four_doc.setdefault("repos", {})
    by_id = {r["id"]: r for r in compact["repos"]}
    reinstated = {}
    for spec, fetched in built:
        meta = fetched["metadata"]
        repo, d = build_entries(spec, fetched, root, date, lote)
        for warning in d.pop("_avisos", []):
            result.warnings.append(f"{spec['id']}: {warning}")
        compact["repos"].append(repo)
        detail[spec["id"]] = d
        by_id[spec["id"]] = repo
        four_doc["repos"][spec["id"]] = four_section_record(spec, fetched, date)
        result.added.append({"id": spec["id"], "nivel": LIGERO if spec.get("ligero") else "completo",
                             "borrador": bool(spec.get("borrador")), **summary(meta)})
        if force:
            for i, entry in enumerate(active_retirements):
                if _same_retired_repo(meta, entry):
                    reinstated[i] = {**entry, "reinstated_at": date, "reinstated_as": spec["id"], "reinstated_in": lote}
    # alternativas: grupos del lote + "alt" por repo (simétricas)
    batch_groups = [[rid for rid in group if rid not in skipped_ids] for group in batch.get("alt_groups") or []]
    groups = batch_groups.copy()
    for spec, *_ in built:
        for other in spec.get("alt") or []:
            groups.append([spec["id"], other])
    for group in groups:
        for left in group:
            for right in group:
                if left == right or left not in by_id or right not in by_id:
                    continue
                alts = by_id[left].setdefault("alt", [])
                if right not in alts:
                    alts.append(right)
                if len(alts) > 5:
                    raise AddError(f"{left}: se admiten hasta cinco alternativas.")
                detail[left]["alternatives"] = list(alts)
                if right in detail[left].get("combines_with", []):
                    raise AddError(f"{left}: «{right}» es alternativa y combinación a la vez")
    # reciprocidad automática dentro del límite de 6
    names = {r["id"]: r.get("name") or r["id"] for r in compact["repos"]}
    adds = reciprocate(detail, names, exempt=ligero_ids(compact), only_sources=set(kept_ids))
    result.reciprocal = {b: [c["id"] for c in v] for b, v in adds.items()}
    remaining = classify(combo_map(detail), exempt=ligero_ids(compact))["violation"]
    if remaining:
        raise AddError(f"Quedan combinaciones sin reciprocidad posible: {remaining[:10]}")
    recount(compact, date)
    result.compact, result.detail = compact, detail
    if simulate or not built:
        return result
    files = sync_four_files(root, adds, {str(four_path): four_doc})
    spec_path = root / f"curation/altas/{lote}.json"
    stored = read_json(spec_path, {})
    saved_specs = {s["id"]: s for s in stored.get("repos", [])}
    public_fields = set("access ai alt avoid borrador cat caveat cmd examples gh goals how id kind licencia_nota "
                        "license ligero mcp models name note one prov ready setup steps sub tags try url".split())
    for spec, _ in built:
        saved_specs[spec["id"]] = {k: v for k, v in spec.items() if k in public_fields}
    if "alt_groups" in batch or "alt_groups" in stored:
        combined_groups = [*(stored.get("alt_groups") or []), *batch_groups]
        public_groups = [tuple(rid for rid in group if rid not in skipped_ids) for group in combined_groups]
        stored["alt_groups"] = [list(g) for g in dict.fromkeys(public_groups) if len(g) > 1]
    if "subcategorias_nuevas" in batch:
        declared = [*(stored.get("subcategorias_nuevas") or []), *declared_subs]
        stored["subcategorias_nuevas"] = list({(s["cat"], s["key"]): s for s in declared}.values())
    for k, v in batch.items():
        if k in {"fecha", "metodo"}:
            stored.setdefault(k, v)
    stored.update(lote=lote, repos=list(saved_specs.values()))
    stored.setdefault("fecha", date)
    report = root / "reports/altas" / f"{lote}.json"
    audit = read_json(report, {})
    receipts = {a["id"]: a for a in [*audit.get("added", []), *result.added]}
    reciprocal = audit.get("reciprocal", {})
    for rid, sources in result.reciprocal.items():
        reciprocal[rid] = list(dict.fromkeys([*reciprocal.get(rid, []), *sources]))
    new_subs = list(dict.fromkeys([*audit.get("new_subs", []), *result.new_subs]))
    # Los recibos de altas son acumulativos; los rechazos y avisos describen esta ejecución.
    audit.update(lote=lote, checked_at=date, added=list(receipts.values()), skipped=result.skipped,
                 warnings=result.warnings, reciprocal=reciprocal, new_subs=new_subs)
    audit.setdefault("notes", ["Identidades consultadas en GitHub. Las pruebas de instalación se registran por separado."])
    documents = {root / "INDICE_IA.json": compact, root / "INDICE_IA.detalle.json": detail_doc,
                 **{Path(f): doc for f, doc in files.items()}, spec_path: stored, report: audit}
    if reinstated:
        retired.setdefault("history", []).extend(reinstated.values())
        retired["repos"] = [entry for i, entry in enumerate(active_retirements) if i not in reinstated]
        retired["updated_at"] = date
        documents[retired_path] = retired
    write_catalog_batch(root, documents)
    result.written = [str(path.relative_to(root)) for path in documents]
    return result


def apply_suggested(root: Path, rid: str, picks: list[dict], date: str | None = None) -> dict[str, list[str]]:
    """Escribe combinaciones sugeridas en ``rid`` (hasta 6) y completa la reciprocidad."""
    with catalog_update(root):
        return _apply_suggested(root, rid, picks, date)


def _apply_suggested(root: Path, rid: str, picks: list[dict], date: str | None) -> dict[str, list[str]]:
    compact, doc = read_indices(root)
    detail = doc["repos"]
    current = list(detail[rid].get("combina_con") or [])
    room = MAX_COMBOS - len(current)
    new = [{"id": p["id"], "motivo": p["motivo"], "orden_instalacion": p["orden_instalacion"]} for p in picks[:max(room, 0)]]
    detail[rid]["combina_con"] = current + new
    detail[rid]["combines_with"] = [c["id"] for c in detail[rid]["combina_con"]]
    names = {r["id"]: r.get("name") or r["id"] for r in compact["repos"]}
    adds = reciprocate(detail, names, exempt=ligero_ids(compact), only_sources={rid})
    last = None
    for f in sorted(glob.glob(str(root / "curation/descripciones-4s/*.json"))):
        if rid in (json.loads(Path(f).read_text(encoding="utf8")).get("repos") or {}):
            last = f
    files = sync_four_files(root, adds)
    if last:
        d = files.setdefault(last, json.loads(Path(last).read_text(encoding="utf8")))
        have = {c["id"] for c in d["repos"][rid].get("combina_con") or []}
        d["repos"][rid]["combina_con"] = list(d["repos"][rid].get("combina_con") or []) + [c for c in new if c["id"] not in have]
    write_catalog_batch(root, {root / "INDICE_IA.detalle.json": doc, **{Path(f): d for f, d in files.items()}})
    return {"añadidas": [c["id"] for c in new], **{f"recíproca en {b}": [c["id"] for c in v] for b, v in adds.items()}}
