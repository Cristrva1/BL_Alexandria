from pathlib import Path

from repo_intelligence.git.status import is_git_repo
from repo_intelligence.tools.process import Outcome, run_tool


def safe_pull(repo: Path) -> tuple[str, str]:
    if not is_git_repo(repo):
        return "skipped", "not a git repo"
    status, changes = run_tool(["git", "status", "--porcelain"], repo)
    if status != Outcome.OK:
        return status.name.lower(), "git status unavailable, pull skipped"
    if changes.strip():
        return "skipped", "dirty working tree"
    status, _ = run_tool(["git", "pull", "--ff-only"], repo)
    if status != Outcome.OK:
        return status.name.lower(), "verify HEAD and working tree before retrying"
    return "updated", "git pull --ff-only completed"
