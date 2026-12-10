from concurrent.futures import ThreadPoolExecutor
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
from queue import Queue
import shutil
import subprocess
import sys
from threading import Event, current_thread

from filelock import Timeout
import pytest
from typer.testing import CliRunner

from repo_intelligence.analysis.curation import merge_into_indices, save_draft
from repo_intelligence.cli import app
from repo_intelligence.core import io
from repo_intelligence.core.catalog import read_indices
from repo_intelligence.curate import add
from test_add_command import _meta, _spec, fake_gh, project


ROOT = Path(__file__).resolve().parents[1]


def invoke(*args):
    result = CliRunner().invoke(app, list(args), catch_exceptions=False)
    assert result.exit_code == 0, result.output
    return result.output


def test_reenrich_preserves_ollama_and_other_entries(project, monkeypatch):
    monkeypatch.chdir(project)
    monkeypatch.setattr(shutil, "which", lambda _: None)
    clone = project / "biblioteca" / "ollama"
    clone.mkdir(parents=True)
    (clone / "README.md").write_text("# Clone de prueba\n\nA synthetic PDF parser.", encoding="utf8")
    before = read_indices(project)

    invoke("discover", "--base", str(clone.parent))
    invoke("enrich", "--id", "ollama", "--auto-merge")

    draft = io.read_json(project / "data/drafts/ollama.json", {})
    assert draft["compact"]["cat"] == 13
    assert draft["compact"]["cat"] != before[1]["repos"]["ollama"]["cat"]
    assert read_indices(project) == before


@pytest.mark.parametrize("redirect_root", [False, True])
def test_new_clone_uses_discover_registry_and_can_merge(tmp_path, monkeypatch, redirect_root):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(shutil, "which", lambda _: None)
    root = tmp_path / "catalogo" if redirect_root else tmp_path
    io.write_yaml(tmp_path / "config/paths.yaml", {
        "project_root": "catalogo" if redirect_root else ".",
        "repo_library": "biblioteca", "registry_file": "alterno/registro.yaml",
        "scan_index": "alterno/scan.json", "packed_dir": "alterno/packed",
    })
    compact_path = root / "INDICE_IA.json"
    detail_path = root / "INDICE_IA.detalle.json"
    io.write_json(compact_path, {"categories": [{"num": 13}], "repos": [{"id": "anterior", "cat": 13}]})
    io.write_json(detail_path, {"repos": {"anterior": {"cat": 13}}})

    origin = tmp_path / "origen"
    origin.mkdir()
    (origin / "README.md").write_text("# Demo\n\nA synthetic PDF parser for test documents.", encoding="utf8")
    (origin / "pyproject.toml").write_text("[project]\nname = 'demo'\nversion = '1.0.0'\n", encoding="utf8")
    subprocess.run(["git", "init", "-q", str(origin)], check=True)
    subprocess.run(["git", "-C", str(origin), "add", "."], check=True)
    subprocess.run([
        "git", "-C", str(origin), "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
        "-c", "commit.gpgsign=false", "-c", "core.hooksPath=.git/hooks-fixture", "commit", "-qm", "Fixture",
    ], check=True)
    clone = root / "biblioteca/demo"
    clone.parent.mkdir(parents=True)
    subprocess.run(["git", "clone", "-q", str(origin), str(clone)], check=True)
    io.write_yaml(root / "registry/repos.yaml", {"repos": [{"id": "registro-antiguo", "path": "."}]})

    invoke("discover")
    assert "demo" in invoke("analyze", "--new")
    assert "registro-antiguo" not in invoke("enrich", "--new", "--auto-merge")
    assert (root / "alterno/registro.yaml").is_file()
    assert (root / "alterno/packed").is_dir()
    compact, detail = read_indices(root)
    assert {entry["id"] for entry in compact["repos"]} == {"demo", "anterior"}
    assert detail["repos"]["demo"]["cat"] == 13
    assert detail["repos"]["demo"]["repo"] == ""
    profile = io.read_json(root / "data/drafts/demo.json", {})["profile"]
    assert "path" not in profile and profile["manifests"] == ["pyproject.toml"]


def test_legacy_cards_keep_values_and_supplement_missing_fields(tmp_path):
    compact_path = tmp_path / "INDICE_IA.json"
    detail_path = tmp_path / "INDICE_IA.detalle.json"
    entry = {"id": "demo", "cat": 13, "name": "Nombre editorial", "sub": "docs", "pick": False, "prov": []}
    card = {"desc": "Texto editorial", "repo": "https://example.invalid/demo", "combines_with": []}
    io.write_json(compact_path, {"repos": [entry]})
    io.write_json(detail_path, {"repos": {"demo": card}})

    merge_into_indices(tmp_path, "demo", {"id": "demo", "name": "Inferido", "cat": 7, "prov": ["otro"]}, {
        "cat": 7, "desc": "Inferido", "repo": "https://example.invalid/fuente", "combines_with": ["otro"],
        "stack": "Python", "_auto": True,
    })

    assert io.read_json(compact_path, {})["repos"] == [entry]
    assert io.read_json(detail_path, {})["repos"]["demo"] == {
        **card, "cat": 13, "sub": "docs", "name": "Nombre editorial", "stack": "Python",
    }


def test_enrich_recovers_both_indices_after_interrupted_replace(tmp_path, monkeypatch):
    compact_path = tmp_path / "INDICE_IA.json"
    detail_path = tmp_path / "INDICE_IA.detalle.json"
    io.write_json(compact_path, {"categories": [{"num": 13}], "repos": [{"id": "anterior", "cat": 13}]})
    io.write_json(detail_path, {"repos": {"anterior": {"cat": 13}}})
    replace = Path.replace

    def interrupt_second(source, target):
        if target == detail_path:
            raise OSError("Interrupted test write")
        return replace(source, target)

    with monkeypatch.context() as interrupt:
        interrupt.setattr(Path, "replace", interrupt_second)
        with pytest.raises(OSError, match="Interrupted test write"):
            merge_into_indices(tmp_path, "demo", {"id": "demo", "cat": 13}, {"cat": 13})

    compact, detail = read_indices(tmp_path)
    assert {entry["id"] for entry in compact["repos"]} == set(detail["repos"]) == {"anterior", "demo"}
    assert not (tmp_path / "data/.alta-pendiente").exists()


def test_save_draft_omits_local_metadata_and_retains_portable_values(tmp_path):
    profile = {
        "path": "X:/Users/fixture/clone", "repo_url": "file:///home/fixture/clone",
        "manifests": ["X:/Users/fixture/clone/package.json", "/home/fixture/clone/Dockerfile", "src/setup.py"],
        "install_hints": ["docker run -v demo:/home/node/.demo example.invalid/demo"],
        "features": ["Texto editorial"],
    }
    path = save_draft(tmp_path, "demo", {"id": "demo"}, {"repo": profile["repo_url"]}, profile)
    payload = io.read_json(path, {})
    assert payload["profile"] == {
        "repo_url": "", "manifests": ["package.json", "Dockerfile", "src/setup.py"],
        "install_hints": profile["install_hints"], "features": profile["features"],
    }
    assert payload["detalle"]["repo"] == "" and payload["compact"]["id"] == "demo"


def test_descriptions_serialize_with_add(project, monkeypatch):
    spec = spec_from_file_location("editor_fixture", ROOT / "scripts/apply_descripciones_4s.py")
    editor = module_from_spec(spec)
    spec.loader.exec_module(editor)
    monkeypatch.setattr(editor, "COMPACT", project / "INDICE_IA.json")
    monkeypatch.setattr(editor, "DETAIL", project / "INDICE_IA.detalle.json")
    card = read_indices(project)[1]["repos"]["ollama"]
    batch = project / "edicion.json"
    io.write_json(batch, {"batch": "prueba-edicion", "repos": {"ollama": {
        "que_es": "Descripción editorial de prueba.", "que_hace": card["que_hace"],
        "como_lo_hace": card["como_lo_hace"], "combina_con": card["combina_con"],
        "fuentes": ["https://example.invalid/documento"],
    }}})
    monkeypatch.setattr(sys, "argv", ["apply_descripciones_4s.py", str(batch), "--apply"])

    editor_has_snapshot = Event()
    resume_editor = Event()
    contention = Queue()
    apply_descriptions = editor.apply
    file_lock = io.FileLock

    def pause_after_read(*args):
        editor_has_snapshot.set()
        assert resume_editor.wait(15)
        return apply_descriptions(*args)

    def observe_add_lock(*args, **kwargs):
        lock = file_lock(*args, **kwargs)
        if current_thread().name.startswith("alta") and contention.empty():
            try:
                with lock.acquire(timeout=0):
                    contention.put(False)
            except Timeout:
                contention.put(True)
        return lock

    monkeypatch.setattr(editor, "apply", pause_after_read)
    monkeypatch.setattr(io, "FileLock", observe_add_lock)
    gh = fake_gh({"acme/demo": _meta("acme/demo", 990001)})
    with ThreadPoolExecutor(thread_name_prefix="editor") as edits, ThreadPoolExecutor(thread_name_prefix="alta") as additions:
        edited = edits.submit(editor.main)
        try:
            assert editor_has_snapshot.wait(10)
            added = additions.submit(add.run_add, project, {
                "lote": "prueba-concurrencia", "repos": [_spec("demo", "acme/demo", combina_con=[])],
            }, gh=gh, ligero=True)
            assert contention.get(timeout=10)
        finally:
            resume_editor.set()

        assert edited.result(timeout=10) == 0
        assert [repo["id"] for repo in added.result(timeout=10).added] == ["demo"]

    compact, detail = read_indices(project)
    assert "demo" in {repo["id"] for repo in compact["repos"]}
    assert "demo" in detail["repos"]
    assert detail["repos"]["ollama"]["que_es"] == "Descripción editorial de prueba."
