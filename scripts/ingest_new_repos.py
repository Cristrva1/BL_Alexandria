"""Incorporate newly discovered repos into INDICE without running repomix.

Copies README -> data/extracted, drafts compact+detalle, merges into indices.
"""
from __future__ import annotations

import sys
from pathlib import Path

from repo_intelligence.analysis.curation import (
    _load_existing_indices,
    build_draft_entries,
    build_profile,
    merge_into_indices,
    resolve_enrich_targets,
    save_draft,
    validate_local_id,
)
from repo_intelligence.core.io import read_json, read_yaml, replace_bytes
from repo_intelligence.tools.process import Limits
from repo_intelligence.core.paths import ProjectPaths
from repo_intelligence.extract.readme import find_readme


def main() -> int:
    paths = ProjectPaths.load()
    root = paths.project_root
    limit = Limits.load().max_bytes
    registry = read_yaml(paths.registry_file, {"repos": []})
    records = {r["id"]: r for r in registry.get("repos", []) if r.get("id")}
    if len(records) != len(registry.get("repos", [])):
        raise ValueError("Registro incompleto o con IDs repetidos")
    compact = read_json(root / "INDICE_IA.json", {})
    curated = {r["id"] for r in compact.get("repos", [])}
    targets = resolve_enrich_targets(list(records.keys()), curated, only_new=True, ids=None)
    print(f"new targets: {len(targets)}")
    for rid in targets:
        validate_local_id(rid)
        rec = dict(records[rid])
        rec.pop("readme", None)
        repo_path = Path(rec["path"])
        rm = find_readme(repo_path)
        dest = paths.extracted_dir / rid / "readme.md"
        if rm and not dest.parent.is_symlink():
            with rm.open("rb") as stream:
                raw = stream.read(limit + 1)
            if len(raw) <= limit and raw.strip():
                replace_bytes(dest, raw)
                rec["readme"] = str(rm)
        compact_idx, det_idx = _load_existing_indices(root)
        profile = build_profile(rec, paths)
        c_entry, d_entry = build_draft_entries(profile, compact_idx, det_idx.get("repos", {}))
        save_draft(root, rid, c_entry, d_entry, profile)
        if merge_into_indices(root, rid, c_entry, d_entry):
            print("  borrador pendiente de revisión")
    print("done")
    return 0


if __name__ == "__main__":
    sys.exit(main())
