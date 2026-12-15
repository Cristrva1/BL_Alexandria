"""Persistencia y reconciliación de métricas con proveedores sintéticos."""

import json
import subprocess
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest
import requests
from rich.text import Text
from typer.testing import CliRunner

from repo_intelligence.cli import app
from repo_intelligence.core.io import catalog_update
from repo_intelligence.quality import forges, metrics, score

START = datetime(2026, 1, 1, tzinfo=timezone.utc)
EXPIRED = START + timedelta(days=30)
RECOVERED = EXPIRED + timedelta(days=1)
COMPACT = Path("INDICE_IA.json")
DETAIL = Path("INDICE_IA.detalle.json")


def node(name, stars):
    return {
        "nameWithOwner": f"fixture/{name}", "stargazerCount": stars, "forkCount": 0,
        "createdAt": "2022-01-01T00:00:00Z", "isArchived": False, "hasIssuesEnabled": False,
        "owner": {"__typename": "Organization", "login": "fixture", "id": "synthetic"},
        "licenseInfo": {"spdxId": "MIT"},
    }


def target(rid):
    return {"id": rid, "gh": f"fixture/{rid}", "texts": []}


def read(root, path):
    return json.loads((root / path).read_text(encoding="utf-8"))


def seed_indices(root, entries):
    compact = {"repos": [{"cat": 1, "sub": "fixture", "puntuacion": 85, **entry} for entry in entries]}
    detail = {"repos": {entry["id"]: {"calidad": {"puntuacion": 84.7}, "que_es": "Ficha sintética"} for entry in entries}}
    for name, doc in ((COMPACT, compact), (DETAIL, detail)):
        (root / name).write_text(json.dumps(doc), encoding="utf-8")


def assert_synced(root, expected):
    scores = read(root, score.SCORES_FILE)["repos"]
    compact = {r["id"]: r["puntuacion"] for r in read(root, COMPACT)["repos"] if "puntuacion" in r}
    detail = read(root, DETAIL)["repos"]
    assert set(scores) == set(expected) == set(compact) == {rid for rid, d in detail.items() if "calidad" in d}
    for rid, s in scores.items():
        assert compact[rid] == round(s["puntuacion"])
        assert detail[rid]["calidad"]["puntuacion"] == s["puntuacion"]
        assert detail[rid]["calidad"]["fecha"] == s["fecha_metricas"]
    assert all(d["que_es"] == "Ficha sintética" for d in detail.values())
    return scores


def no_network(*args, **kwargs):
    pytest.fail("El flujo sin red intentó consultar un proveedor")


def test_score_keeps_full_capture_and_repairs_indexes_after_partial_batch(tmp_path, monkeypatch):
    seed_indices(tmp_path, [{"id": rid, "gh": f"fixture/{rid}"} for rid in ("stable", "other", "first")])
    collect = metrics.collect
    now = START
    stages = []

    def gh(args, body=None):
        if args != ["graphql"]:
            return [{"login": "synthetic", "contributions": 7}]
        query = body["query"]
        if 'r1: repository' in query:
            stages.append("batch")
            if now == START:
                return {"data": {"r0": node("stable", 100), "r1": node("other", 10), "r2": None}}
            if now == EXPIRED:
                # GitHub incluye un nodo aparentemente válido con un error anidado.
                return {"data": {"r0": node("stable", 0), "r1": node("other", 90), "r2": None},
                        "errors": [{"path": ["r0", "defaultBranchRef"]}, {"path": ["r2"]}]}
            assert 'r0: repository(owner: "fixture", name: "stable")' in query
            assert 'r1: repository(owner: "fixture", name: "first")' in query
            return {"data": {"r0": node("stable", 1000), "r1": node("first", 0)}}
        name = "first" if 'name: "first"' in query else "stable" if 'name: "stable"' in query else "other"
        stages.append(name)
        raise metrics.MetricsError("proveedor sintético temporalmente indisponible")

    def collect_fixture(root, targets, **kwargs):
        return collect(root, targets, now=now, gh=gh, http=lambda _url: None, workers=1, **kwargs)

    def run(*flags):
        result = CliRunner().invoke(app, ["score", *flags])
        assert result.exit_code == 0, result.exception or result.output
        return result.output

    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(metrics, "collect", collect_fixture)
    monkeypatch.setattr("repo_intelligence.cli._now", lambda: now.isoformat())
    assert "Sin métricas (1)" in run()
    initial = assert_synced(tmp_path, {"stable", "other"})
    snapshot = tmp_path / metrics.CACHE_DIR / "stable.json"
    before = snapshot.read_bytes()
    assert len(metrics.load_cache(tmp_path, "stable")) >= 30
    assert not (tmp_path / metrics.CACHE_DIR / "first.json").exists()

    now = EXPIRED
    stages.clear()
    assert "se conserva la captura" in run()
    assert stages == ["batch", "stable", "first"]
    assert snapshot.read_bytes() == before
    scored = assert_synced(tmp_path, {"stable", "other"})
    assert scored["stable"]["puntuacion"] == initial["stable"]["puntuacion"]
    assert scored["stable"]["fecha_metricas"] == START.date().isoformat()
    assert scored["other"]["fecha_metricas"] == EXPIRED.date().isoformat()
    assert metrics.load_cache(tmp_path, "other")["estrellas"] == 90

    # Compatibilidad con una caché de error escrita por el código anterior.
    legacy_error = {"id": "first", "gh": "fixture/first", "fecha": now.date().isoformat(), "error": "falló"}
    metrics.save_cache(tmp_path, "first", legacy_error)
    monkeypatch.setattr(metrics, "collect", no_network)
    run("--sin-red", "--refrescar")
    assert assert_synced(tmp_path, {"stable", "other"}) == scored
    assert snapshot.read_bytes() == before

    now = RECOVERED
    monkeypatch.setattr(metrics, "collect", collect_fixture)
    run()
    recovered = assert_synced(tmp_path, {"stable", "other", "first"})
    assert recovered["stable"]["fecha_metricas"] == RECOVERED.date().isoformat()
    assert recovered["other"]["fecha_metricas"] == EXPIRED.date().isoformat()
    assert metrics.load_cache(tmp_path, "stable")["estrellas"] == 1000
    assert metrics.load_cache(tmp_path, "first")["estrellas"] == 0


def test_github_retries_expired_subprocess_and_reads_partial_json(monkeypatch):
    calls = []
    partial = {"data": {"r0": node("stable", 1), "r1": None}, "errors": [{"path": ["r1"]}]}

    def run(args, **kwargs):
        calls.append(args)
        if len(calls) == 1:
            raise subprocess.TimeoutExpired(args, timeout=120)
        return subprocess.CompletedProcess(args, 1, stdout=json.dumps(partial), stderr="fixture error")

    monkeypatch.setattr(metrics.subprocess, "run", run)
    monkeypatch.setattr(metrics.time, "sleep", lambda _seconds: None)
    assert metrics._gh(["graphql"], {"query": "{}"}, retries=2) == partial
    assert len(calls) == 2


def test_optional_registry_distinguishes_absence_from_exhausted_retries(monkeypatch):
    response = requests.Response()
    attempts = []

    def get(url, **kwargs):
        attempts.append(url)
        return response

    monkeypatch.setattr(metrics.requests, "get", get)
    monkeypatch.setattr(metrics.time, "sleep", lambda _seconds: None)
    url = "https://registry.example.invalid/fixture"
    response.status_code = 404
    assert metrics._http_json(url) is None
    assert attempts == [url]
    attempts.clear()
    response.status_code = 503
    with pytest.raises(metrics.MetricsError, match="Reintentos agotados"):
        metrics._http_json(url)
    assert len(attempts) == 3


def test_github_batch_outage_and_followup_failure_preserve_cache(tmp_path):
    targets = [target("stable"), target("first")]

    def gh(args, body=None):
        if args == ["graphql"]:
            return {"data": {"r0": node("stable", 77), "r1": node("first", 12)}}
        raise metrics.MetricsError("error sintético al consultar contribuidores")

    def healthy(args, body=None):
        return gh(args, body) if args == ["graphql"] else []

    baseline = metrics.collect(tmp_path, targets[:1], config={}, now=START, gh=healthy, http=lambda _url: None)

    def unavailable(*args, **kwargs):
        raise metrics.MetricsError("lote sintético indisponible")

    for failing, now, refresh in ((unavailable, START, True), (gh, EXPIRED, False)):
        result = metrics.collect(tmp_path, targets, config={}, now=now, refresh=refresh, gh=failing,
                                 http=lambda _url: None, workers=1)
        assert result["stable"] == baseline["stable"] == metrics.load_cache(tmp_path, "stable")
        assert result["first"]["error"]
        assert metrics.load_cache(tmp_path, "first") is None


@pytest.mark.parametrize("provider,identity,popularity", [
    ("codeberg", "source_repo", "estrellas"),
    ("huggingface", "model_id", "likes"),
])
def test_native_outage_uses_same_cache_and_scoring_contract(tmp_path, monkeypatch, provider, identity, popularity):
    entries = [{"id": rid, "repository_host": provider, identity: f"fixture/{rid}"} for rid in ("stable", "first")]
    seed_indices(tmp_path, entries)
    targets = metrics.catalog_targets(read(tmp_path, COMPACT), {})

    def fetch(session, target, now):
        if now == EXPIRED:
            raise requests.ConnectionError("proveedor nativo sintético")
        return {"full_name": target["source"], popularity: 12, "commits_90d": 2}

    monkeypatch.setattr(forges, provider, fetch)
    monkeypatch.setattr(requests.Session, "get", no_network)
    baseline = metrics.collect(tmp_path, targets[:1], config={}, now=START, gh=no_network)
    result = metrics.collect(tmp_path, targets, config={}, now=EXPIRED, gh=no_network)
    assert result["stable"] == baseline["stable"] == metrics.load_cache(tmp_path, "stable")
    assert result["first"]["error"]
    assert metrics.load_cache(tmp_path, "first") is None

    mirror = {"id": "first", "gh": "fixture/first", "fecha": START.date().isoformat(), "estrellas": 1200}
    metrics.save_cache(tmp_path, "first", mirror)
    assert metrics.load_target_cache(tmp_path, targets[1]) is None
    collect = metrics.collect
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(metrics, "collect", no_network)
    output = CliRunner().invoke(app, ["score", "--sin-red"])
    assert output.exit_code == 0, output.exception
    assert assert_synced(tmp_path, {"stable"})["stable"]["fecha_metricas"] == START.date().isoformat()

    result = collect(tmp_path, targets, config={}, now=RECOVERED, gh=no_network)
    assert all(m["fecha"] == RECOVERED.date().isoformat() for m in result.values())
    assert all(m["proveedor_metricas"] == provider for m in result.values())
    output = CliRunner().invoke(app, ["score", "--sin-red"])
    assert output.exit_code == 0, output.exception
    assert_synced(tmp_path, {"stable", "first"})


@pytest.mark.parametrize("added_later", [False, True], ids=["refresco", "alta"])
def test_partial_scores_keep_peer_published_after_calculation(tmp_path, added_later):
    entries = [{"id": rid, "gh": f"fixture/{rid}"} for rid in ("stable", "peer")]
    seed_indices(tmp_path, entries[:1] if added_later else entries)
    config = score.load_config(tmp_path)

    def calculate(rid, now):
        today = now.date().isoformat()
        capture = {"id": rid, "fecha": today, "estrellas": 12}
        return score.score_all({rid: capture}, read(tmp_path, COMPACT), read(tmp_path, DETAIL)["repos"],
                               config, today=today)

    earlier = calculate("stable", START)
    if added_later:
        seed_indices(tmp_path, entries)
    fresher = calculate("peer", RECOVERED)
    score.publish_scores(tmp_path, fresher, config, RECOVERED.date().isoformat(), reconcile_all=True)
    peer_detail = read(tmp_path, DETAIL)["repos"]["peer"]["calidad"]

    assert score.sync_indices(tmp_path, earlier) == 1
    assert read(tmp_path, DETAIL)["repos"]["peer"]["calidad"] == peer_detail
    assert read(tmp_path, COMPACT)["repos"][1]["puntuacion"] == round(fresher["peer"]["puntuacion"])

    score.publish_scores(tmp_path, earlier, config, RECOVERED.date().isoformat())
    assert assert_synced(tmp_path, {"stable", "peer"}) == {**earlier, **fresher}


@pytest.mark.parametrize("offline", [False, True], ids=["consulta-focalizada", "captura-reutilizada"])
def test_score_solo_ids_keeps_other_scores_and_uses_cached_peers(tmp_path, monkeypatch, offline):
    seed_indices(tmp_path, [{**target(rid), "exec": "local"} for rid in ("peer", "legacy", "new")])
    config = score.load_config(tmp_path)
    peer = {**target("peer"), "fecha": START.date().isoformat(), "estrellas": 10}
    legacy = {**target("legacy"), "fecha": START.date().isoformat(), "estrellas": 5}
    capture = {**target("new"), "fecha": RECOVERED.date().isoformat(), "estrellas": 100}
    metrics.save_cache(tmp_path, "peer", peer)
    previously_published = score.score_all(
        {"peer": peer, "legacy": legacy}, read(tmp_path, COMPACT), read(tmp_path, DETAIL)["repos"],
        config, today=START.date().isoformat(),
    )
    score.publish_scores(tmp_path, previously_published, config, START.date().isoformat(), reconcile_all=True)
    if offline:
        metrics.save_cache(tmp_path, "new", capture)

    def collect_fixture(root, targets, *, refresh, **kwargs):
        assert [(t["id"], t["gh"]) for t in targets] == [("new", "fixture/new")]
        assert refresh
        metrics.save_cache(root, "new", capture)
        return {"new": capture}

    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(metrics, "collect", no_network if offline else collect_fixture)
    monkeypatch.setattr("repo_intelligence.cli._now", lambda: RECOVERED.isoformat())
    flags = ["score", "--id", "new", "--solo-ids"] + (["--sin-red"] if offline else [])
    result = CliRunner().invoke(app, flags)
    assert result.exit_code == 0, result.exception or result.output
    assert "Puntuados 1 repos" in result.output
    published = assert_synced(tmp_path, {"peer", "legacy", "new"})
    assert {rid: published[rid] for rid in previously_published} == previously_published
    assert published["new"]["percentiles"] == {"estrellas": 0.75}
    assert published["new"]["fecha_metricas"] == capture["fecha"]

    monkeypatch.setattr(metrics, "collect", no_network)
    # El recálculo global conserva las publicaciones anteriores en caso de pérdida de caché.
    global_flags = ["score", "--id", "new", "--sin-red"]
    blocked = CliRunner().invoke(app, global_flags)
    assert blocked.exit_code == 2 and "legacy" in blocked.output
    assert assert_synced(tmp_path, {"peer", "legacy", "new"}) == published

    metrics.save_cache(tmp_path, "legacy", legacy)
    legacy_mode = CliRunner().invoke(app, global_flags)
    assert legacy_mode.exit_code == 0, legacy_mode.exception or legacy_mode.output
    rescored = assert_synced(tmp_path, {"peer", "legacy", "new"})
    assert rescored["new"]["percentiles"] == {"estrellas": 0.833}
    assert rescored["new"]["fecha_metricas"] == published["new"]["fecha_metricas"]
    assert rescored["peer"] != published["peer"]


def test_score_solo_ids_requires_valid_captures_without_writing_scores(tmp_path, monkeypatch):
    seed_indices(tmp_path, [target("peer"), target("missing")])
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(metrics, "collect", no_network)
    runner = CliRunner()
    for flags, message in (
        ([], "requiere al menos un --id"),
        (["--id", "unknown"], "Ids sin fuente de métricas"),
        (["--id", "missing"], "Ids sin captura válida"),
    ):
        result = runner.invoke(app, ["score", "--sin-red", "--solo-ids", *flags])
        assert result.exit_code == 2, result.exception or result.output
        assert message in Text.from_ansi(result.output).plain
    assert not (tmp_path / score.SCORES_FILE).exists()


def test_scores_batch_finishes_after_interrupted_replace(tmp_path, monkeypatch):
    seed_indices(tmp_path, [{"id": "stable", "gh": "fixture/stable"}, {"id": "missing", "gh": "fixture/missing"}])
    config = score.load_config(tmp_path)
    capture = {"id": "stable", "fecha": START.date().isoformat(), "estrellas": 12}
    scores = score.score_all({"stable": capture}, read(tmp_path, COMPACT), read(tmp_path, DETAIL)["repos"], config)
    replace = Path.replace

    def fail_detail(staged, destination):
        if destination == tmp_path / DETAIL:
            raise PermissionError("interrupción sintética")
        return replace(staged, destination)

    with monkeypatch.context() as patch:
        patch.setattr(Path, "replace", fail_detail)
        with pytest.raises(PermissionError, match="interrupción sintética"):
            score.publish_scores(tmp_path, scores, config, START.date().isoformat(), reconcile_all=True)
    with catalog_update(tmp_path):
        assert assert_synced(tmp_path, {"stable"}) == scores
