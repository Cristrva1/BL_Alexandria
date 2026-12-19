"""Cache primary README evidence for editorial review without installing repositories.

Run from the hub with ``uv run python scripts/audit_sources.py``. This does not
promote keyword matches to verified pricing or subscription compatibility.
"""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
import json
from pathlib import Path
import re
from tempfile import TemporaryDirectory
from urllib.parse import unquote

from filelock import FileLock

from repo_intelligence.analysis.curation import validate_local_id
from repo_intelligence.core.catalog import is_public_repo, read_indices
from repo_intelligence.core.io import replace_bytes
from repo_intelligence.core.paths import ProjectPaths
from repo_intelligence.core.publication import install_changes
from repo_intelligence.curate.add import AddError, gh_api, public_metadata, verified_blob
from repo_intelligence.tools.process import Limits


def collect(root: Path, repo: dict, refresh: bool = False) -> dict:
    """Solo se reutiliza evidencia idéntica de la identidad pública actual."""
    now = datetime.now(timezone.utc).isoformat()
    rid = repo["id"]
    validate_local_id(rid)
    failure = {"id": rid, "checked_at": now, "error": "Fuente pública sin confirmar", "evidence": []}
    try:
        full = repo["gh"]
        meta = public_metadata(full, gh_api)
        if (meta["full_name"].casefold() != full.casefold() or type(meta.get("id")) is not int
                or meta.get("archived") or meta.get("disabled") or
                (repo.get("github_id") is not None and repo["github_id"] != meta["id"])):
            return failure
        data = gh_api(f"repos/{full}/readme")
        raw = verified_blob(data, full)
        if not raw.strip() or not data.get("path") or not unquote(data["html_url"]).endswith("/" + data["path"]):
            return failure
        text = raw.decode("utf-8")
        identity = {"id": rid, "gh": full, "github_id": meta["id"], "url": data["html_url"],
                    "blob_sha": data["sha"], "path": data["path"]}
        folder = ProjectPaths.for_root(root).extracted_dir / rid
        if folder.resolve() != folder.parent.resolve() / rid:
            return failure
        folder.mkdir(parents=True, exist_ok=True)
        cache = folder / "access-review.json"
        snapshot = folder / "readme.md"
        with FileLock(folder / ".source.lock"):
            if snapshot.is_symlink() or cache.is_symlink():
                return failure
            if not refresh and cache.is_file() and snapshot.is_file() and cache.stat().st_size <= Limits.load().max_bytes:
                try:
                    old = json.loads(cache.read_bytes())
                except ValueError:
                    old = None
                if (isinstance(old, dict) and old.get("error") is None and old.get("checked_at")
                        and all(old.get(k) == v for k, v in identity.items())
                        and isinstance(old.get("evidence"), list)
                        and snapshot.stat().st_size == len(raw) and snapshot.read_bytes() == raw):
                    return old
            lines = text.splitlines()
            pattern = re.compile(r"api[ _-]?key|subscription|oauth|claude code|codex|ollama|localhost:11434|llama\.cpp|billing|pricing|pip install|npm install|npx |docker compose|cuda|vram", re.I)
            evidence = []
            for index, line in enumerate(lines):
                if len(line) < 1800 and pattern.search(line):
                    evidence.append({"line": index + 1, "text": "\n".join(lines[max(0, index-1):index+2])[:1400]})
                    if len(evidence) == 100:
                        break
            record = {**identity, "checked_at": now, "evidence": evidence, "error": None}
            with TemporaryDirectory(prefix=".review-", dir=folder) as tmp:
                stage = Path(tmp)
                (stage / snapshot.name).write_bytes(raw)
                (stage / cache.name).write_bytes((json.dumps(record, ensure_ascii=False, indent=2) + "\n").encode())
                install_changes(folder, stage, [snapshot.name, cache.name])
            return record
    except (AddError, OSError, ValueError, TypeError, KeyError):
        return failure


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refresh", action="store_true")
    parser.add_argument("--id", action="append", dest="ids")
    args = parser.parse_args()
    root = ProjectPaths.load().project_root
    compact, _ = read_indices(root, for_publication=True)
    repos = [r for r in compact["repos"] if is_public_repo(r) and r.get("gh")
             and r.get("repository_host", "github") == "github"]
    if args.ids:
        unknown = set(args.ids) - {r["id"] for r in repos}
        if unknown:
            parser.error("Unknown public repository ids: " + ", ".join(sorted(unknown)))
        repos = [r for r in repos if r["id"] in args.ids]
    records = []
    with ThreadPoolExecutor(max_workers=2) as pool:
        futures = {pool.submit(collect, root, repo, args.refresh): repo["id"] for repo in repos}
        for future in as_completed(futures):
            try:
                records.append(future.result())
            except Exception:
                records.append({"id": futures[future], "error": "Error de captura local", "evidence": []})
            if len(records) % 40 == 0:
                print(f"Reviewed sources: {len(records)}/{len(repos)}", flush=True)
    output = root / "data" / "reports" / "access-source-audit.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    previous = json.loads(output.read_text(encoding="utf-8")) if args.ids and output.exists() else []
    by_id = {record["id"]: record for record in previous}
    by_id.update({record["id"]: record for record in records})
    replace_bytes(output, (json.dumps(sorted(by_id.values(), key=lambda r: r["id"]), ensure_ascii=False, indent=2) + "\n").encode())
    failures = [r["id"] for r in records if r.get("error")]
    print(f"Sources cached: {len(records)}; unavailable: {failures}")
    if failures:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
