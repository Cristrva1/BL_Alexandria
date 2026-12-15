from __future__ import annotations

from pathlib import Path

from repo_intelligence.tools.process import Outcome, run_tool


def git(repo: Path, *args: str) -> str:
    status, output = run_tool(["git", *args], repo)
    if status != Outcome.OK:
        return ""
    return output.decode("utf8", errors="replace").strip()


def is_git_repo(path: Path) -> bool:
    return (path / ".git").exists()


def head(repo: Path) -> str | None:
    value = git(repo, "rev-parse", "HEAD")
    return value or None


def branch(repo: Path) -> str | None:
    value = git(repo, "branch", "--show-current")
    return value or None


def dirty(repo: Path) -> bool:
    status, output = run_tool(["git", "status", "--porcelain"], repo)
    return status != Outcome.OK or bool(output.strip())


def remotes(repo: Path) -> list[str]:
    raw = git(repo, "remote", "-v")
    urls: list[str] = []
    for line in raw.splitlines():
        parts = line.split()
        if len(parts) >= 2 and parts[1] not in urls:
            urls.append(parts[1])
    return urls
