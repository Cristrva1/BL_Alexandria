"""Capturas públicas y conteo de escrituras confirmadas sin red real."""
import json
from datetime import datetime, timedelta, timezone

import pytest
from typer.testing import CliRunner

from repo_intelligence.cli import app
from repo_intelligence.quality import metrics


NOW = datetime(2026, 12, 14, tzinfo=timezone.utc)
TODAY = NOW.date().isoformat()
REPO = {"id": "uno", "gh": "ejemplo/uno", "github_id": 123}


def node():
    return {
        "nameWithOwner": REPO["gh"], "databaseId": REPO["github_id"], "isPrivate": False,
        "stargazerCount": 5, "forkCount": 0, "createdAt": "2020-12-01T00:00:00Z",
        "isArchived": False, "hasIssuesEnabled": False, "licenseInfo": {"spdxId": "MIT"},
        "owner": {"__typename": "Organization", "login": "ejemplo", "id": "ficticio"},
    }


@pytest.mark.parametrize("identity", [
    {"databaseId": 456, "isPrivate": False},
    {"databaseId": 123, "isPrivate": True},
    {"databaseId": 123},
    {"isPrivate": False},
    {"databaseId": None, "isPrivate": False},
    {"databaseId": "123", "isPrivate": False},
])
def test_reject_unverified_identity_before_secondary_queries(tmp_path, identity):
    targets = metrics.catalog_targets({"repos": [REPO]}, {})
    assert targets[0]["github_id"] == REPO["github_id"]

    def gh(args, body=None):
        assert args == ["graphql"]
        assert "databaseId" in body["query"] and "isPrivate" in body["query"]
        return {"data": {"r0": {"nameWithOwner": REPO["gh"], **identity}}}

    saved = []
    result = metrics.collect(tmp_path, targets, config={}, gh=gh, now=NOW, on_saved=saved.append,
                             http=lambda url: pytest.fail("No se debe consultar otra fuente"))
    assert "identificador público" in result["uno"]["error"]
    assert not saved and not (tmp_path / metrics.CACHE_DIR).exists()


def test_legacy_captures_require_matching_name_and_any_known_id(tmp_path):
    target = metrics.catalog_targets({"repos": [REPO]}, {})[0]
    old = {"id": "uno", "gh": "Ejemplo/UNO", "fecha": TODAY}
    metrics.save_cache(tmp_path, "uno", old)
    assert metrics.load_target_cache(tmp_path, target) == old
    for patch in ({"github_id": 456}, {"gh": "anterior/uno"}, {"isPrivate": True}, {"github_id": False}):
        metrics.save_cache(tmp_path, "uno", {**old, **patch})
        assert metrics.load_target_cache(tmp_path, target) is None


def test_failed_replace_is_never_counted_as_saved(tmp_path, monkeypatch):
    def gh(args, body=None):
        return {"data": {"r0": node()}} if args == ["graphql"] else []

    def fail(*args):
        raise PermissionError("fallo al guardar")

    monkeypatch.setattr(metrics, "save_cache", fail)
    saved = []
    with pytest.raises(PermissionError, match="fallo al guardar"):
        metrics.collect(tmp_path, metrics.catalog_targets({"repos": [REPO]}, {}), config={},
                        gh=gh, http=lambda url: None, now=NOW, on_saved=saved.append)
    assert saved == []


def test_summary_counts_completed_saves_not_same_day_dates(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr("repo_intelligence.cli._now", lambda: NOW.isoformat())
    entries = [{"id": rid, "gh": f"ejemplo/{rid}", "github_id": 123 + i, "cat": 1, "sub": "demo"}
               for i, rid in enumerate(("uno", "dos", "tres", "cuatro"))]
    compact = {"repos": entries}
    detail = {"repos": {row["id"]: {"que_es": "Datos sintéticos"} for row in entries}}
    for name, doc in (("INDICE_IA.json", compact), ("INDICE_IA.detalle.json", detail)):
        (tmp_path / name).write_text(json.dumps(doc), encoding="utf-8")
    for row, days in zip(entries[:3], (0, 0, 25), strict=True):
        metrics.save_cache(tmp_path, row["id"], {**row, "fecha": (NOW - timedelta(days=days)).date().isoformat()})

    def gh(args, body=None):
        if args != ["graphql"]:
            return []
        return {"data": {"r0": node(), **{f"r{i}": {"isPrivate": True, "databaseId": 123 + i}
                                         for i in range(1, 4)}}}

    collect = metrics.collect

    def simulated(root, targets, **kwargs):
        return collect(root, targets, now=NOW, gh=gh, http=lambda url: None, **kwargs)

    monkeypatch.setattr(metrics, "collect", simulated)
    runner = CliRunner()
    online = runner.invoke(app, ["score", "--refrescar"])
    assert online.exit_code == 0, online.exception or online.output
    assert "actualizadas 1, conservadas vigentes 1, conservadas antiguas 1 (≥ 25 días), sin captura válida 1" in online.stdout
    assert metrics.load_cache(tmp_path, "uno")["github_id"] == 123
    assert metrics.load_cache(tmp_path, "dos")["fecha"] == TODAY
    offline = runner.invoke(app, ["score", "--sin-red"])
    assert offline.exit_code == 0
    assert "actualizadas 0, conservadas vigentes 2, conservadas antiguas 1 (≥ 25 días), sin captura válida 1" in offline.stdout
    preview = runner.invoke(app, ["score", "--mostrar", "uno"])
    assert preview.exit_code == 0 and json.loads(preview.stdout)["fecha_metricas"] == TODAY
    assert "Capturas del catálogo" not in preview.output
