from pathlib import Path

from repo_intelligence.tools.process import Outcome, produce_artifact


def convert_to_markdown(input_path: Path, output_path: Path) -> Outcome:
    return produce_artifact(output_path, lambda path: ["markitdown", str(input_path), "-o", str(path)], Path.cwd())
