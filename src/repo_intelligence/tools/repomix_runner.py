from pathlib import Path

from repo_intelligence.tools.process import Outcome, produce_artifact


def pack_repo(repo: Path, output: Path) -> Outcome:
    return produce_artifact(output, lambda path: ["repomix", "--output", str(path)], repo)
