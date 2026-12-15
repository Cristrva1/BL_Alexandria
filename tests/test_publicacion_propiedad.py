import json
import subprocess
from pathlib import Path

import pytest

from repo_intelligence.core.publication import GUIDES, MENU, adopt_baseline, staged_publication
from repo_intelligence.guides.render import render_all
from repo_intelligence.menu.export import export_menu
from test_menu_export import _write_indices


@pytest.mark.parametrize("manifest,folder", [(GUIDES, "fichas"), (MENU, "REPO_MENU_cats")])
def test_retires_only_unchanged_owned_files_and_recovers(tmp_path, monkeypatch, manifest, folder):
    manual = tmp_path / folder / "manual.md"
    manual.parent.mkdir()
    manual.write_bytes(b"Nota\r\n")

    def publish(name):
        with staged_publication(tmp_path, manifest) as stage:
            (stage / folder).mkdir()
            (stage / folder / name).write_bytes(b"Documento\n")

    publish("antes.md")
    before = (tmp_path / manifest).read_bytes()
    assert str(tmp_path).encode() not in before
    original = Path.replace

    def fail(path, target):
        if target == tmp_path / manifest:
            raise PermissionError("fallo simulado")
        return original(path, target)

    with monkeypatch.context() as patch:
        patch.setattr(Path, "replace", fail)
        with pytest.raises(PermissionError, match="fallo simulado"):
            publish("nuevo.md")
    assert (tmp_path / manifest).read_bytes() == before
    assert (manual.parent / "antes.md").read_bytes() == b"Documento\n"
    assert not (manual.parent / "nuevo.md").exists()
    publish("nuevo.md")
    assert not (manual.parent / "antes.md").exists()
    assert manual.read_bytes() == b"Nota\r\n"
    (manual.parent / "nuevo.md").write_bytes(b"Edicion local")
    with pytest.raises(FileExistsError, match="nuevo.md"):
        publish("siguiente.md")
    assert (manual.parent / "nuevo.md").read_bytes() == b"Edicion local"


def test_build_keeps_notes_detects_collisions_and_bootstraps_from_git(tmp_path):
    _write_indices(tmp_path)
    compact = tmp_path / "INDICE_IA.json"
    data = json.loads(compact.read_bytes())
    data["repos"][0]["setup"] = "hard"
    compact.write_text(json.dumps(data))
    out = tmp_path / "menu_portable"
    notes = []
    for folder in ("fichas", "categorias", "comparativas", "playbooks"):
        notes.append(tmp_path / "human" / folder / "manual.md")
    notes.extend([out / "REPO_MENU_cats/manual.md", tmp_path / "docs/llm/manual.md"])
    for note in notes:
        note.parent.mkdir(parents=True)
        note.write_bytes(b"Manual\r\n")

    render_all(tmp_path)
    export_menu(tmp_path, out)
    assert all(note.read_bytes() == b"Manual\r\n" for note in notes)
    assert b"|D|" in (out / "REPO_MENU.md").read_bytes()
    assert b"\r\n" not in (out / "REPO_MENU.md").read_bytes()
    assert b"\r\n" not in (tmp_path / "human/fichas/n8n.md").read_bytes()

    for index in (tmp_path / "human" / GUIDES, out / MENU):
        index.unlink()

    def git(*args):
        subprocess.run(["git", *args], cwd=tmp_path, timeout=15, check=True, capture_output=True)

    git("init", "-q")
    git("add", "human", "menu_portable")
    git("-c", "user.name=Test", "-c", "user.email=test@example.org", "commit", "-qm", "baseline")
    adopt_baseline(tmp_path)
    for index in (tmp_path / "human" / GUIDES, out / MENU):
        files = json.loads(index.read_bytes())["files"]
        assert files and not any("manual.md" in name for name in files)
    assert "fichas/n8n.md" in json.loads((tmp_path / "human" / GUIDES).read_bytes())["files"]
    assert "REPO_MENU.md" in json.loads((out / MENU).read_bytes())["files"]

    for target, build in ((tmp_path / "human/fichas/n8n.md", render_all),
                          (out / "REPO_MENU.md", export_menu)):
        target.write_bytes(b"Edicion")
        with pytest.raises(FileExistsError, match=target.name):
            build(tmp_path)
        assert target.read_bytes() == b"Edicion"


def test_no_adoption_of_user_file_in_custom_destination(tmp_path):
    _write_indices(tmp_path)
    out = tmp_path / "custom"
    out.mkdir()
    manual = out / "REPO_MENU.md"
    manual.write_bytes(b"Manual")
    with pytest.raises(FileExistsError, match="REPO_MENU.md"):
        export_menu(tmp_path, out)
    assert manual.read_bytes() == b"Manual"
    assert list(out.iterdir()) == [manual]


def test_manifest_cannot_escape_the_destination(tmp_path):
    output = tmp_path / "out"
    output.mkdir()
    (output / MENU).write_text(json.dumps({"version": 1, "files": {"../manual.md": "wrong"}}))
    with pytest.raises(ValueError, match="Ruta"):
        with staged_publication(output, MENU):
            pass
