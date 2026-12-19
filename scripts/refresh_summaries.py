"""Propón reparaciones de textos deficientes en borradores. Usa --apply para escribir el lote."""
from __future__ import annotations

import argparse
from pathlib import Path

from repo_intelligence.core.catalog import is_public_repo, read_indices
from repo_intelligence.core.io import catalog_update, read_yaml, write_catalog_batch
from repo_intelligence.core.paths import ProjectPaths
from repo_intelligence.extract.readme import find_readme, is_bad_summary, read_readme_text, summarize_readme


def refresh(paths: ProjectPaths, *, apply: bool = False) -> list[tuple[int, str]]:
    """Devuelve el número de fila y el campo. No registra texto de los clones."""
    root = paths.project_root
    with catalog_update(root, recover=apply):
        compact, detail = read_indices(root)
        records = read_yaml(paths.registry_file, {"repos": []})["repos"]
        locations = {r["id"]: Path(r["path"]) for r in records}
        if len(locations) != len(records):
            raise ValueError("Registro con IDs duplicados")
        changes = []
        for row, entry in enumerate(compact["repos"], 1):
            rid = entry["id"]
            if not is_public_repo(entry) or not entry.get("borrador") or rid not in locations:
                continue
            card = detail["repos"][rid]
            if any((card.get(key) or {}).get("status") not in (None, "draft", "pending")
                   for key in ("editorial_review", "descripcion_revision")):
                continue
            # Un extracto anterior, por sí solo, no acredita el contenido ni su procedencia.
            text = read_readme_text(find_readme(locations[rid]))
            if not text:
                continue
            for dest, field, limit in ((entry, "one", 175), (card, "desc", 400)):
                if not is_bad_summary(dest.get(field, "")):
                    continue
                candidate = summarize_readme(text, max_chars=limit).strip()
                if 60 <= len(candidate) <= limit and not is_bad_summary(candidate):
                    dest[field] = candidate
                    changes.append((row, field))
        if apply and changes:
            write_catalog_batch(root, {root / "INDICE_IA.json": compact, root / "INDICE_IA.detalle.json": detail})
        return changes


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="Aplica la propuesta solo a borradores")
    args = parser.parse_args()
    changes = refresh(ProjectPaths.load(), apply=args.apply)
    for row, field in changes:
        print(f"Fila {row}, campo {field}")
    print("Aplicados" if args.apply else "Propuestos", len(changes))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
