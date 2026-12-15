from __future__ import annotations

from functools import lru_cache
from pathlib import Path
from typing import Any

import yaml

HIGH_SETUP = frozenset({"heavy", "hard"})

_DEFAULTS = {
    "global": ["repomix", "gitnexus"],
    "local_project": ["markitdown", "crawl4ai", "litellm"],
    "docker_local": [
        "activepieces",
        "langfuse",
        "evolution-api",
        "chatwoot",
        "novu",
        "mautic",
        "listmonk",
        "posthog",
        "metabase",
    ],
}


def _project_root() -> Path:
    # core/install_mode.py -> core -> repo_intelligence -> src -> project root
    return Path(__file__).resolve().parents[3]


@lru_cache(maxsize=32)
def _mode_sets(path: Path, version: tuple[int, int] | None) -> dict[str, frozenset[str]]:
    raw: dict[str, Any] = {}
    if version is not None:
        raw = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    if not isinstance(raw, dict):
        raise ValueError("repo_policy.yaml debe contener un mapa de configuración.")
    block = raw.get("repo_install_modes")
    if block is None:
        block = {}
    if not isinstance(block, dict):
        raise ValueError("repo_install_modes debe ser un mapa de modos de instalación.")
    modes = {}
    for mode, default in _DEFAULTS.items():
        repos = block.get(mode)
        if repos is None:
            repos = default
        if not isinstance(repos, list) or not all(isinstance(repo_id, str) for repo_id in repos):
            raise ValueError(f"repo_install_modes.{mode} debe ser una lista de identificadores.")
        modes[mode] = frozenset(repos)
    return modes


def install_mode(repo: dict[str, Any] | None, *, project_root: Path | None = None) -> str:
    repo = repo or {}
    repo_id = repo.get("id") or ""
    role = repo.get("role")
    root = project_root if project_root is not None else _project_root()
    path = root.absolute() / "config" / "repo_policy.yaml"
    try:
        stat = path.stat()
        version = (stat.st_mtime_ns, stat.st_size)
    except FileNotFoundError:
        version = None
    for mode, repos in _mode_sets(path, version).items():
        if repo_id in repos:
            return mode
    if role in {"skill", "directory"}:
        return "reference_only"
    if repo.get("setup") in HIGH_SETUP:
        return "deferred"
    return repo.get("install_mode") or "reference_only"


def decision(repo: dict[str, Any] | None, *, project_root: Path | None = None) -> str:
    mode = install_mode(repo, project_root=project_root)
    if mode in {"global", "local_project", "docker_local"}:
        return "use_now"
    if mode == "deferred":
        return "defer"
    return "reference"
