"""La publicación manual depende del mismo árbol que se comprobó en local."""
from __future__ import annotations

import hashlib
import importlib.util
import subprocess
from pathlib import Path

import pytest


@pytest.fixture
def local(tmp_path, monkeypatch):
    src = Path(__file__).resolve().parents[1] / "scripts/verificar_entrega.py"
    spec = importlib.util.spec_from_file_location("verificar_entrega", src)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    (tmp_path / "docs").mkdir()
    for filename in ("index.html", "catalog.json"):
        (tmp_path / "docs" / filename).write_bytes(b"vista\r\n")
    monkeypatch.setattr(module, "ROOT", tmp_path)
    monkeypatch.setattr(module, "git", lambda *args: {
        "status": "", "HEAD": "commit", "HEAD^{tree}": "tree",
    }.get(args[0] if args[0] == "status" else args[-1], "base"))
    calls = []
    monkeypatch.setattr(module, "run", lambda *args: calls.append(args))
    return module, calls


@pytest.mark.parametrize("workers", [0, 2])
def test_entrega_reproduce_y_comprueba_el_mismo_arbol(local, workers):
    module, calls = local
    result = module.certify("main", workers)
    assert result["commit"] == "commit" and result["tree"] == "tree"
    assert set(result["sha256_lf"].values()) == {hashlib.sha256(b"vista\n").hexdigest()}
    assert calls[:3] == [
        ("git", "merge-base", "--is-ancestor", "base", "commit"),
        ("git", "diff", "--check", "base", "commit"),
        ("uv", "sync", "--locked"),
    ]
    assert [cmd[-2:] for cmd in calls[3:6]] == [("guide", "build"), ("menu", "export"), ("web", "build")]
    assert [cmd[-1] for cmd in calls if "pytest" in cmd] == (["not serie", "serie"] if workers else ["-q"])
    assert calls[-1][-1] == "scripts/verificar_fichas.py"


@pytest.mark.parametrize("when", [0, 1, 2])
def test_entrega_rechaza_deriva_o_archivos_sin_seguimiento(local, monkeypatch, when):
    module, calls = local
    original = module.git
    steps = iter([""] * when + ["?? inesperado.md"])
    monkeypatch.setattr(module, "git", lambda *args: next(steps) if args[0] == "status" else original(*args))
    with pytest.raises(ValueError, match="cambios locales"):
        module.certify("main")
    if when == 0:
        assert not calls


def test_entrega_rechaza_otro_commit_y_propaga_fallos(local, monkeypatch):
    module, calls = local
    steps = iter([("a", "tree"), ("b", "tree")])
    monkeypatch.setattr(module, "revision", lambda: next(steps))
    with pytest.raises(ValueError, match="cambió"):
        module.certify("main")
    assert not any("pytest" in cmd for cmd in calls)

    def fail(*args):
        raise subprocess.CalledProcessError(1, args)

    monkeypatch.setattr(module, "revision", lambda: ("c", "tree"))
    monkeypatch.setattr(module, "run", fail)
    with pytest.raises(subprocess.CalledProcessError):
        module.certify("main")


def test_flujos_de_reserva_preparan_el_navegador_y_no_programan_metricas():
    folder = Path(__file__).resolve().parents[1] / ".github/workflows"
    for name in ("catalogo.yml", "metricas-mensuales.yml"):
        text = (folder / name).read_text(encoding="utf-8")
        assert text.index("uv sync --locked") < text.index("playwright install") < text.index("pytest -q")
        if name == "metricas-mensuales.yml":
            assert "schedule:" not in text
