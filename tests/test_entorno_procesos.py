import shutil
import sys
from pathlib import Path

import pytest
import yaml
from typer.testing import CliRunner

from repo_intelligence.analysis import curation
from repo_intelligence.cli import app
from repo_intelligence.core.paths import ProjectPaths
from repo_intelligence.git import sync
from repo_intelligence.tools import process
from repo_intelligence.tools.process import Limits, Outcome, produce_artifact, run_tool


def test_clone_root_precedence_and_diagnostics(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    monkeypatch.delenv("REPO_LIBRARY_PATH", raising=False)
    (tmp_path / "config").mkdir()
    (tmp_path / "config/paths.yaml").write_text("project_root: project\nrepo_library: yaml-root\n")
    paths = ProjectPaths.load()
    assert paths.repo_library == tmp_path / "project/yaml-root"
    runner = CliRunner()
    assert runner.invoke(app, ["doctor"]).exit_code == 0
    assert runner.invoke(app, ["doctor", "--clones"]).exit_code == 1
    missing = runner.invoke(app, ["discover"])
    assert missing.exit_code == 2 and "REPO_LIBRARY_PATH" in missing.output

    for name in ("first", "second"):
        monkeypatch.setenv("REPO_LIBRARY_PATH", name)
        base = tmp_path / "project" / name
        (base / name).mkdir(parents=True)
        assert ProjectPaths.load().repo_library == base
        assert runner.invoke(app, ["doctor", "--clones"]).exit_code == 0
        assert runner.invoke(app, ["discover"]).exit_code == 0
        result = yaml.safe_load(paths.registry_file.read_text(encoding="utf8"))
        assert result["repos"][0]["id"] == name
        assert Path(result["base"]) == base
    assert runner.invoke(app, ["discover", "--base", "project/first"]).exit_code == 0
    assert yaml.safe_load(paths.registry_file.read_text(encoding="utf8"))["repos"][0]["id"] == "first"


@pytest.mark.parametrize("value", ["-1", "0", "inf", "0.01", "", "999999999999999"])
def test_invalid_limit_fails_before_execution(tmp_path, monkeypatch, value):
    monkeypatch.setenv("REPO_TOOL_TIMEOUT_SECONDS", value)
    with pytest.raises(ValueError, match="REPO_TOOL_TIMEOUT_SECONDS"):
        run_tool(["fake"], tmp_path)


def test_bounded_external_tool(tmp_path):
    limits = Limits(10, 16)

    def run(code):
        return run_tool([sys.executable, "-c", code], tmp_path, limits=limits)

    assert run("print('ok')")[1].strip() == b"ok"
    assert run("print('x'*100000)")[0] == Outcome.TOO_LARGE
    assert run("raise SystemExit(1)") == (Outcome.FAILED, b"")
    assert run_tool(["alexandria-missing-tool-synthetic"], tmp_path) == (Outcome.MISSING, b"")


@pytest.mark.serie
def test_timeout_and_incomplete_artifact_preserve_previous(tmp_path, monkeypatch):
    output = tmp_path / "artifact.xml"
    output.write_bytes(b"previous")

    def invoke(code):
        return produce_artifact(output, lambda p: [sys.executable, "-c",
                                "from pathlib import Path; import sys; p=Path(sys.argv[1]); " + code, str(p)], tmp_path)

    monkeypatch.setenv("REPO_TOOL_TIMEOUT_SECONDS", "1")
    monkeypatch.setenv("REPO_TOOL_MAX_BYTES", "16")
    assert invoke("p.write_bytes(b'pending'); import time; time.sleep(30)") == Outcome.TIMEOUT
    assert output.read_bytes() == b"previous"
    monkeypatch.setenv("REPO_TOOL_TIMEOUT_SECONDS", "10")
    assert invoke("pass") == Outcome.INCOMPLETE
    assert invoke("p.write_bytes(b'x'*17)") == Outcome.TOO_LARGE
    assert invoke("p.write_bytes(b'error'); raise SystemExit(2)") == Outcome.FAILED
    assert output.read_bytes() == b"previous"
    assert invoke("p.write_bytes(b'new')") == Outcome.OK
    assert output.read_bytes() == b"new"


def test_analysis_continues_after_timeout_and_reports_missing(tmp_path, monkeypatch):
    monkeypatch.setattr(shutil, "which", lambda name: None if name == "markitdown" else name)
    calls = []

    def fake(args, cwd, **kwargs):
        calls.append(args[0])
        if args[0] == "gitnexus":
            return Outcome.FAILED, b""
        if cwd.name == "first":
            return Outcome.TIMEOUT, b""
        kwargs["artifact"].write_bytes(b"ok")
        return Outcome.OK, b""

    monkeypatch.setattr(process, "run_tool", fake)
    monkeypatch.setattr(curation.gitnexus_runner, "run_tool", fake)
    for name in ("first", "second"):
        repo = tmp_path / name
        repo.mkdir()
        (repo / "README.md").write_text("Example")
        result = curation.ensure_analyzed(ProjectPaths.load(tmp_path), name, repo)
        assert result["repomix_status"] == ("timeout" if name == "first" else "ok")
        assert result["gitnexus_status"] == "failed"
        assert result["markitdown_status"] == "missing"
        assert Path(result["readme_source"]) == repo / "README.md"
    assert calls == ["repomix", "gitnexus"] * 2


@pytest.mark.parametrize("fail_at", ["status", "pull"])
def test_pull_stops_on_unknown_state_and_never_retries(tmp_path, monkeypatch, fail_at):
    (tmp_path / ".git").mkdir()
    calls = []

    def fake(args, cwd):
        calls.append(args[1])
        return (Outcome.TIMEOUT, b"") if args[1] == fail_at else (Outcome.OK, b"")

    monkeypatch.setattr(sync, "run_tool", fake)
    assert sync.safe_pull(tmp_path)[0] == "timeout"
    assert calls == (["status"] if fail_at == "status" else ["status", "pull"])
