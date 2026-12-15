from pathlib import Path

from repo_intelligence.tools.process import Outcome, run_tool


def analyze_repo(repo: Path, force: bool = False) -> Outcome:
    args = ["gitnexus", "analyze"]
    if force:
        args.append("--force")
    args.append(".")
    return run_tool(args, repo)[0]
