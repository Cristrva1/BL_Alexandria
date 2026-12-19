"""Extrae README locales con los límites de análisis y conserva el último éxito."""
from __future__ import annotations

import json
import sys
from pathlib import Path

from repo_intelligence.core.paths import ProjectPaths
from repo_intelligence.core.io import read_yaml, replace_bytes
from repo_intelligence.analysis.curation import validate_local_id
from repo_intelligence.tools.markitdown_runner import convert_to_markdown
from repo_intelligence.tools.process import Outcome, Limits
from repo_intelligence.extract.readme import find_readme


def normalize_id(name: str) -> str:
    return name.lower().replace(" ", "-").replace("_", "-")


def build_id_map(paths: ProjectPaths) -> dict[str, str]:
    """Map folder names to canonical IDs from the registry."""
    registry = read_yaml(paths.registry_file, {"repos": []})
    mapping = {}
    for rec in registry.get("repos", []):
        folder = Path(rec.get("path", "")).name
        rid = rec.get("id", normalize_id(folder))
        mapping[folder] = rid
    return mapping


def main() -> int:
    paths = ProjectPaths.load()
    lib = paths.repo_library
    extracted_dir = paths.extracted_dir
    extracted_dir.mkdir(parents=True, exist_ok=True)

    if not lib.exists():
        print(f"ERROR: repo library not found at {lib}", file=sys.stderr)
        return 1

    id_map = build_id_map(paths)
    print(f"Loaded {len(id_map)} canonical IDs from registry")

    repos = sorted([p for p in lib.iterdir() if p.is_dir() and not p.name.startswith(".")])
    print(f"Found {len(repos)} repos in {lib}")

    manifest: list[dict] = []
    ok = 0
    failed = 0
    no_readme = 0
    converted = 0
    copied = 0

    ids = [id_map.get(repo.name, normalize_id(repo.name)) for repo in repos]
    for rid in ids:
        validate_local_id(rid)
    if len(set(map(str.casefold, ids))) != len(ids):
        raise ValueError("Identificadores de extracción duplicados")
    limit = Limits.load().max_bytes
    for repo_path, rid in zip(repos, ids):
        if repo_path.resolve() != repo_path or (extracted_dir / rid).resolve() != extracted_dir.resolve() / rid:
            raise ValueError("Carpeta de extracción redirigida")
        out_dir = extracted_dir / rid
        out_dir.mkdir(parents=True, exist_ok=True)

        readme = find_readme(repo_path)
        entry: dict = {
            "id": rid,
            "name": repo_path.name,
            "source_path": str(readme) if readme else None,
            "source_format": readme.suffix.lower() if readme else None,
            "chars": 0,
            "extracted_chars": 0,
            "truncated": False,
            "no_readme": False,
            "method": None,
        }

        if not readme:
            (out_dir / "NO_README.txt").write_text(
                f"No README found in {repo_path.name}\n", encoding="utf-8"
            )
            entry["no_readme"] = True
            no_readme += 1
            manifest.append(entry)
            print(f"  [NO README] {rid}")
            continue

        try:
            with readme.open("rb") as stream:
                raw = stream.read(limit + 1)
            if len(raw) > limit or not raw.strip():
                entry["truncated"] = len(raw) > limit
                raise OSError
            raw_text = raw.decode("utf-8", errors="replace")
        except OSError:
            entry["method"] = "read_error"
            failed += 1
            manifest.append(entry)
            print(f"  [READ ERROR] {rid}")
            continue

        entry["chars"] = len(raw_text)
        out_file = out_dir / "readme.md"

        # For .md files, copy directly (full content, no truncation)
        if readme.suffix.lower() in (".md", ".markdown", ".txt"):
            replace_bytes(out_file, raw_text.encode())
            entry["method"] = "copy"
            copied += 1
        else:
            # For .rst, .html, etc. try markitdown; fallback to raw copy
            if convert_to_markdown(readme, out_file) == Outcome.OK:
                entry["method"] = "markitdown"
                converted += 1
            else:
                replace_bytes(out_file, raw_text.encode())
                entry["method"] = "copy_raw"
                copied += 1

        (out_dir / "NO_README.txt").unlink(missing_ok=True)
        entry["extracted_chars"] = out_file.stat().st_size
        ok += 1
        manifest.append(entry)

        if ok % 20 == 0:
            print(f"  ... {ok} extracted")

    # Write manifest
    manifest_path = extracted_dir / "MANIFEST.json"
    replace_bytes(manifest_path, json.dumps(manifest, indent=2, ensure_ascii=False).encode())

    print()
    print(f"=== Summary ===")
    print(f"Total repos:     {len(repos)}")
    print(f"With README:     {ok}")
    print(f"No README:       {no_readme}")
    print(f"Copied (.md):    {copied}")
    print(f"Converted:       {converted}")
    print(f"Manifest:        {manifest_path}")

    # Stats on truncation
    truncated = [m for m in manifest if m["chars"] > 8000]
    print(f"Previously truncated (>8000 chars): {len(truncated)}")
    big = [m for m in manifest if m["chars"] > 50000]
    print(f"Very large (>50000 chars): {len(big)}")

    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
