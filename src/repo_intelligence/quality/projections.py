"""Proyecciones de calidad. El llamador mantiene catalog_update durante lectura, cálculo y escritura."""
from __future__ import annotations

import json
from pathlib import Path

from repo_intelligence.core.catalog import validate_quality
from repo_intelligence.core.io import write_catalog_batch


def read_pair(root: Path) -> tuple[dict, dict]:
    compact = json.loads((root / "INDICE_IA.json").read_text(encoding="utf-8"))
    detail = json.loads((root / "INDICE_IA.detalle.json").read_text(encoding="utf-8"))
    return compact, detail


def write_projections(root: Path, compact: dict, detail: dict, extra: dict[Path, dict] | None = None) -> None:
    ids = [r["id"] for r in compact["repos"]]
    if len(set(ids)) != len(ids) or set(ids) != detail["repos"].keys():
        raise ValueError("Los identificadores deben ser únicos y coincidir en ambos índices.")
    validate_quality(compact, detail)
    documents = {root / "INDICE_IA.json": compact, root / "INDICE_IA.detalle.json": detail}
    write_catalog_batch(root, {**documents, **(extra or {})})
