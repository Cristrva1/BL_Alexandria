"""Proyecciones de calidad con identidades y cortes de escritura sintéticos."""
import json
from pathlib import Path

import pytest
from typer.testing import CliRunner

from repo_intelligence.cli import app
from repo_intelligence.core.catalog import read_indices
from repo_intelligence.quality import complexity, metrics, onboard, retirement, score, similar

COLLECT = metrics.collect
TODAY = "2026-12-01"
DETAIL = "INDICE_IA.detalle.json"
COMPACT = "INDICE_IA.json"
GROUPS = "data/grupos.json"


def put(root, name, doc):
    path = root / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(doc), encoding="utf-8")


def snapshot(root):
    return {p: (p.stat().st_mtime_ns, p.read_bytes()) for p in root.rglob("*") if p.is_file()}


@pytest.fixture()
def catalog(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    ids = ["alfa", "beta", "gamma"]
    compact = {"categories": [{"num": 1}], "repos": [
        {"id": rid, "gh": f"demo/{rid}", "cat": 1, "sub": "ejemplo"} for rid in ids]}
    put(tmp_path, COMPACT, compact)
    put(tmp_path, DETAIL, {"repos": {rid: {"que_es": "Una ficha"} for rid in ids}})
    put(tmp_path, "curation/grupos.yaml", {"grupos": [{"id": "par", "titulo": "Par", "miembros": ids[:2]}]})
    for i, rid in enumerate(ids):
        metrics.save_cache(tmp_path, rid, {"id": rid, "fecha": TODAY, "gh": f"demo/{rid}",
                                          "estrellas": i, "commits_365d": 1})

    def no_network(*args, **kwargs):
        pytest.fail("No se esperaba una consulta externa")

    monkeypatch.setattr(metrics, "collect", no_network)
    return tmp_path


def test_preview_and_failed_reconciliation_leave_every_file_unchanged(catalog):
    runner = CliRunner()
    assert runner.invoke(app, ["score", "--sin-red"]).exit_code == 0
    for rid in ("alfa", "beta"):
        metrics.save_cache(catalog, rid, {"id": rid, "gh": f"viejo/{rid}", "fecha": TODAY, "commits_365d": 0})
    before = snapshot(catalog)
    for flags, code in [(["score", "--mostrar", "gamma"], 0),
                        (["score", "--sin-red", "--mostrar", "alfa"], 2),
                        (["score", "--sin-red"], 2)]:
        result = runner.invoke(app, flags)
        assert result.exit_code == code, result.output
        assert "alfa" in result.stderr and "beta" in result.stderr
        if code == 0:
            assert json.loads(result.stdout)["fecha_metricas"] == TODAY
    for flags in (["score", "--id", "desconocido"], ["score", "--mostrar", "desconocido"],
                  ["complejidad", "--mostrar", "desconocido"]):
        assert runner.invoke(app, flags).exit_code == 2
    level = runner.invoke(app, ["complejidad", "--mostrar", "alfa"])
    assert level.exit_code == 0 and json.loads(level.stdout)["nivel"] in range(1, 5)
    assert {m["id"] for m in retirement.evaluate(catalog)["sin_datos"]} == {"alfa", "beta"}
    assert snapshot(catalog) == before

    for rid in ("alfa", "beta"):
        metrics.save_cache(catalog, rid, {"id": rid, "gh": f"demo/{rid}", "fecha": TODAY, "commits_365d": 1})
    assert runner.invoke(app, ["score", "--sin-red"]).exit_code == 0
    assert not retirement.evaluate(catalog)["sin_datos"]
    compact, detail = read_indices(catalog, for_publication=True)
    assert len(json.loads((catalog / score.SCORES_FILE).read_text(encoding="utf8"))["repos"]) == 3
    assert sum("puntuacion" in r for r in compact["repos"]) == 3
    assert sum("calidad" in d for d in detail["repos"].values()) == 3


@pytest.mark.parametrize("invalid", [
    {"id": "otro"}, {"gh": None}, {"full_name": "otro/alfa"}, {"fecha": "inválida"},
    {"proveedor_metricas": "codeberg"}, {"gh": "otro/alfa"},
])
def test_identity_is_never_inferred_from_cache_filename(catalog, invalid):
    metrics.save_cache(catalog, "alfa", {**metrics.load_cache(catalog, "alfa"), **invalid})
    assert metrics.load_target_cache(catalog, {"id": "alfa", "gh": "demo/alfa"}) is None


@pytest.mark.parametrize("operation,cut", [
    (name, step) for name, size in (("niveles", 2), ("grupos", 3), ("score", 4), ("alta", 4))
    for step in range(1, size + 1)
])
def test_recover_all_replacements(catalog, operation, cut, monkeypatch):
    compact, detail = read_indices(catalog)
    replace = Path.replace
    calls = []

    def fail_once(path, dest):
        calls.append(dest)
        if len(calls) == cut:
            raise PermissionError("interrupción sintética")
        return replace(path, dest)

    with monkeypatch.context() as patch:
        patch.setattr(Path, "replace", fail_once)
        with pytest.raises(PermissionError, match="interrupción"):
            if operation == "niveles":
                complexity.apply_all(catalog)
            elif operation == "grupos":
                similar.rebuild(catalog, TODAY)
            elif operation == "score":
                CliRunner().invoke(app, ["score", "--sin-red"], catch_exceptions=False)
            else:
                onboard.evaluate(catalog, ["alfa"], compact, detail["repos"], fetch=False, today=TODAY)
    pending = catalog / "data/.alta-pendiente"
    assert pending.is_dir()
    before = snapshot(catalog)
    assert CliRunner().invoke(app, ["score", "--mostrar", "alfa"]).exit_code == 2
    assert snapshot(catalog) == before
    compact, detail = read_indices(catalog, for_publication=True)
    assert not pending.exists()
    entry = compact["repos"][0]
    card = detail["repos"]["alfa"]
    if operation in ("niveles", "alta"):
        assert entry["complejidad"] == card["complejidad_detalle"]["nivel"]
    if operation != "niveles":
        group = json.loads((catalog / GROUPS).read_text(encoding="utf8"))["grupos"][0]
        assert group["id"] == entry["grupo"] == card["similares"]["grupo"] == "par"
    if operation in ("score", "alta"):
        scores = json.loads((catalog / score.SCORES_FILE).read_text(encoding="utf8"))["repos"]
        assert entry["puntuacion"] == round(scores["alfa"]["puntuacion"])
        assert card["calidad"]["puntuacion"] == scores["alfa"]["puntuacion"]
        for row in group["ranking"]:
            assert row["puntuacion"] == scores[row["id"]]["puntuacion"]
    assert all(b"\r\n" not in path.read_bytes() for path in calls)


@pytest.mark.parametrize("compact_fields,detail_fields", [
    ({"complejidad": 2}, {"complejidad_detalle": {"nivel": 4}}),
    ({"complejidad": 9}, {"complejidad_detalle": {"nivel": 9}}),
    ({"puntuacion": 15}, {"calidad": {"puntuacion": 16.1}}),
    ({"grupo": "par"}, {"similares": {"grupo": "otro"}}),
    ({}, {"similares": {"grupo": "par"}}),
    ({"puntuacion": 15}, {}),
])
def test_publication_blocks_divergent_fields(catalog, compact_fields, detail_fields):
    compact, detail = read_indices(catalog)
    compact["repos"][0].update(compact_fields)
    detail["repos"]["alfa"].update(detail_fields)
    put(catalog, COMPACT, compact)
    put(catalog, DETAIL, detail)
    with pytest.raises(ValueError, match="alfa"):
        read_indices(catalog, for_publication=True)


def test_loss_of_scores_file_is_not_authorization_to_drop_measured_cards(catalog):
    runner = CliRunner()
    assert runner.invoke(app, ["score", "--sin-red"]).exit_code == 0
    (catalog / score.SCORES_FILE).unlink()
    (catalog / metrics.CACHE_DIR / "alfa.json").unlink()
    before = snapshot(catalog)
    result = runner.invoke(app, ["score", "--sin-red"])
    assert result.exit_code == 2 and "alfa" in result.output
    assert snapshot(catalog) == before


def test_retirement_rejects_unpublished_refresh(catalog):
    assert CliRunner().invoke(app, ["score", "--sin-red"]).exit_code == 0
    metrics.save_cache(catalog, "alfa", {**metrics.load_cache(catalog, "alfa"), "fecha": "2026-12-02"})
    assert retirement.evaluate(catalog)["sin_datos"] == [
        {"id": "alfa", "motivo": "la puntuación corresponde a otra captura"}]


def test_redirect_cannot_overwrite_capture(catalog):
    original = metrics.load_cache(catalog, "alfa")

    def redirect(args, body=None):
        assert args == ["graphql"]
        return {"data": {"r0": {"nameWithOwner": "otro/alfa"}}}

    result = COLLECT(catalog, [{"id": "alfa", "gh": "demo/alfa"}], config={}, refresh=True, gh=redirect)
    assert result["alfa"] == metrics.load_cache(catalog, "alfa") == original
