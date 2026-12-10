"""Regresiones del alta con repositorios ficticios y catálogos temporales."""

import json
import shutil
from pathlib import Path

import pytest
from typer.testing import CliRunner

from repo_intelligence.analysis.recommend import recommend
from repo_intelligence.cli import app
from repo_intelligence.core.catalog import read_indices
from repo_intelligence.curate import add
from repo_intelligence.quality import onboard, retirement
from repo_intelligence.quality.similar import SimilarityModel, topic_membership
from repo_intelligence.web.catalog import build_catalog
from test_add_command import ROOT, _meta, _spec, fake_gh, project
from test_daily_stars import daily


def _read(path):
    return json.loads(path.read_text(encoding="utf8"))


@pytest.mark.parametrize("visibility", ["private", "internal", "unavailable"])
def test_rejection_without_identity_or_content_in_mixed_cli_batch(project, monkeypatch, visibility):
    requested = "fixture-shadow/requested-shadow"
    canonical = "fixture-shadow/canonical-shadow"
    hidden_id = "editorial-shadow"
    public = _spec("fixture-luz", "fixture-public/luz", ligero=True, alt=[hidden_id],
                   combina_con=[{"id": hidden_id, "motivo": "Pareja shadow."}])
    hidden = _spec(hidden_id, requested)
    path = project / "input.json"
    path.write_text(json.dumps({"lote": "luz", "repos": [hidden, public],
                                "alt_groups": [[hidden_id, "fixture-luz", "nmap"]]}), encoding="utf8")
    meta = _meta(canonical, 992001, private=visibility == "private", visibility=visibility,
                 pushed_at="2000-01-01T00:00:00Z", description="metadata-shadow", topics=["topic-shadow"])
    provider = fake_gh({public["gh"]: _meta(public["gh"], 992002)})
    calls = []

    def gh(endpoint):
        calls.append(endpoint)
        if endpoint == f"repos/{requested}":
            if visibility == "unavailable":
                raise add.AddError(f"404: {requested} / {canonical}")
            return meta
        assert "shadow" not in endpoint
        return provider(endpoint)

    def evaluate(root, ids, *args, **kwargs):
        assert root == project and ids == [public["id"]] and not kwargs["fetch"]
        return {}

    monkeypatch.chdir(project)
    monkeypatch.setattr(add, "gh_api", gh)
    monkeypatch.setattr(onboard, "evaluate", evaluate)
    response = CliRunner().invoke(app, ["add", "--desde", str(path), "--sin-metricas", "--force"])
    assert response.exit_code == 0, response.exception
    assert add.VisibilityError().args[0] in response.output
    assert [endpoint for endpoint in calls if "shadow" in endpoint] == [f"repos/{requested}"]
    assert f"repos/{public['gh']}/readme" in calls
    artifacts = ["INDICE_IA.json", "INDICE_IA.detalle.json", "curation/altas/luz.json", "reports/altas/luz.json",
                 "curation/descripciones-4s/48-altas-luz.json"]
    assert "shadow" not in response.output
    for rel in artifacts:
        assert "shadow" not in (project / rel).read_text(encoding="utf8")
    receipt = _read(project / "reports/altas/luz.json")
    assert receipt["skipped"] == [{"motivo": str(add.VisibilityError())}]
    assert [item["id"] for item in receipt["added"]] == [public["id"]]
    assert _read(project / "curation/altas/luz.json")["alt_groups"] == [["fixture-luz", "nmap"]]


def test_single_and_cached_private_identity_are_rejected_before_any_evidence(project, monkeypatch):
    full = "fixture-shadow/single-shadow"
    spec = _spec("single-shadow", full)
    meta = _meta("fixture-shadow/renamed-shadow", 992003, private=True)
    provider = fake_gh({full: meta})
    monkeypatch.chdir(project)
    monkeypatch.setattr(add, "gh_api", provider)
    response = CliRunner().invoke(app, ["add", full, "--categoria", "16", "--sub", "defensa", "--force"])
    assert response.exit_code == 1
    assert "shadow" not in response.output and str(add.VisibilityError()) in response.output
    assert provider.calls == [f"repos/{full}"]
    result = add.run_add(project, {"repos": [spec]}, force=True, gh=provider,
                         fetched_cache={full: {"metadata": meta, "readme": {"content": "shadow"}}})
    assert result.skipped == [{"motivo": str(add.VisibilityError())}]
    assert not result.added and not result.written and not result.warnings
    assert provider.calls == [f"repos/{full}"]
    with pytest.raises(add.VisibilityError):
        add.fetch_identity(f"{full}/readme", provider)
    assert provider.calls == [f"repos/{full}"]


@pytest.mark.parametrize("existing", [False, True])
def test_retry_extends_each_existing_batch_artifact(project, existing):
    lote = "categorias-delgadas-1" if existing else "reintento-fixture"
    four = project / f"curation/descripciones-4s/48-altas-{lote}.json"
    specs = project / f"curation/altas/{lote}.json"
    report = project / f"reports/altas/{lote}.json"
    if existing:
        for path in (specs, report):
            path.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / path.relative_to(project), path)
    a = _spec("fixture-azul", "fixture-public/azul")
    b = _spec("fixture-verde", "fixture-public/verde", ligero=True, combina_con=[])
    provider = fake_gh({a["gh"]: _meta(a["gh"], 992004), b["gh"]: _meta(b["gh"], 992005)})

    original_four = _read(four)["repos"] if existing else {}
    original_specs = _read(specs)["repos"] if existing else []
    original_receipts = _read(report)["added"] if existing else []
    first = add.run_add(project, {"lote": lote, "repos": [a, b]}, date="2026-12-07",
                        gh=fake_gh({a["gh"]: _meta(a["gh"], 992004)}))
    assert [receipt["id"] for receipt in first.added] == [a["id"]]
    first_four = _read(four)["repos"][a["id"]]
    first_spec = _read(specs)["repos"][-1]
    first_receipt = _read(report)["added"][-1]
    first_detail = _read(project / "INDICE_IA.detalle.json")["repos"][a["id"]]

    second = add.run_add(project, {"lote": lote, "repos": [a, b]}, date="2026-12-08", gh=provider)
    assert [receipt["id"] for receipt in second.added] == [b["id"]]
    assert all(rid in second.detail for rid in (a["id"], b["id"]))
    assert {a["id"], b["id"]} <= {repo["id"] for repo in second.compact["repos"]}
    assert second.detail[a["id"]] == first_detail
    assert _read(four)["repos"][a["id"]] == first_four
    assert _read(four)["repos"][b["id"]]["github"]["checked_at"] == "2026-12-08"
    assert _read(four)["repos"].keys() == original_four.keys() | {a["id"], b["id"]}
    assert _read(specs)["repos"][:-1] == [*original_specs, first_spec]
    assert _read(specs)["repos"][-1]["id"] == b["id"]
    assert _read(report)["added"] == [*original_receipts, first_receipt, *second.added]
    assert all(set(ids) <= set(_read(report)["reciprocal"][rid]) for rid, ids in first.reciprocal.items())
    before = [path.read_bytes() for path in (four, specs, report)]
    result = add.run_add(project, {"lote": lote, "repos": [a, b]}, gh=provider)
    assert not result.added and not result.written
    assert [path.read_bytes() for path in (four, specs, report)] == before


def test_forced_reactivation_is_recoverable_and_consumers_see_active_repo(project, monkeypatch):
    path = project / "data/retired.json"
    spec = _spec("fixture-reactivado", "fixture-public/reactivado", ligero=True, combina_con=[])
    entry = {"id": spec["id"], "github_id": 992006, "gh": "fixture-public/anterior", "reason": "sustituido",
             "retired_at": "2026-12-01", "evidence": "Evidencia ficticia", "replaced_by": ["wazuh"],
             "historical_url": "https://example.invalid/anterior"}
    ledger = _read(path)
    ledger["repos"].append(entry)
    old_history = {"id": "fixture-historico", "retired_at": "2026-10-01", "reinstated_at": "2026-11-01"}
    ledger["history"] = [old_history]
    path.write_text(json.dumps(ledger), encoding="utf8")
    before = path.read_bytes()
    provider = fake_gh({spec["gh"]: _meta(spec["gh"], entry["github_id"])})
    batch = {"lote": "reactivacion-fixture", "fecha": "2026-12-08", "repos": [spec]}
    refused = add.run_add(project, batch, gh=provider)
    assert "--force" in refused.skipped[0]["motivo"] and path.read_bytes() == before
    simulated = add.run_add(project, batch, gh=provider, force=True, simulate=True)
    assert simulated.added and path.read_bytes() == before

    replace = Path.replace

    def interrupt(source, target):
        if Path(target) == path:
            raise OSError("interrupción ficticia")
        return replace(source, target)

    with monkeypatch.context() as patch:
        patch.setattr(Path, "replace", interrupt)
        with pytest.raises(OSError, match="interrupción ficticia"):
            add.run_add(project, batch, gh=provider, force=True)
    assert path.read_bytes() == before
    recovered = add.run_add(project, batch, gh=provider, force=True)
    assert not recovered.added and not (project / "data/.alta-pendiente").exists()
    stored = _read(path)
    assert stored["repos"] == ledger["repos"][:-1]
    assert stored["history"] == [old_history, {**entry, "reinstated_at": batch["fecha"],
                                                "reinstated_as": spec["id"], "reinstated_in": batch["lote"]}]
    retired = daily.load_retired(project)
    assert all(r.get("github_id") != entry["github_id"] for r in retired)
    compact, detail = read_indices(project)
    star = {"id": entry["github_id"], "full_name": spec["gh"], "html_url": f"https://github.com/{spec['gh']}"}
    stars, conflicts = daily.plan_candidates([star], compact["repos"], retired)
    assert not stars and not conflicts
    assert daily.plan_candidates([star], [], retired)[0]
    assert spec["id"] in detail["repos"]
    recommended = recommend(project, spec["id"], max_repos=7)["recommended_repos"]
    assert spec["id"] in {r["id"] for r in recommended}
    web = build_catalog(project)
    assert spec["id"] in {r["id"] for r in web["repos"]}
    assert spec["id"] not in web["historical_repos"]
    evaluation = retirement.evaluate(project, today=batch["fecha"])
    assert spec["id"] in {r["id"] for r in evaluation["sin_datos"]}


def test_topic_votes_follow_taxonomy_rules_for_selectors_exclusions_and_references():
    def repo(rid, cat, sub, **extra):
        return {"id": rid, "name": rid, "cat": cat, "sub": sub, **extra}

    compact = {"repos": [repo("entry", 1, "uno"), repo("selector", 1, "dos"), repo("excluded", 1, "dos"),
                         repo("reference", 2, "tres"), repo("explicit", 2, "tres"),
                         repo("alias", 1, "dos", alias_of="selector"), repo("suppressed", 0, "dos")],
               "discovery": {"areas": [{"id": "area", "title": "Área", "topics": [
                   {"id": "work", "title": "Tema", "selectors": [{"cat": 1}],
                    "reference_repos": ["reference"], "repos": ["explicit", "alias", "suppressed"],
                    "exclude": ["excluded"]}]}]}}
    expected = {rid: {"work"} for rid in ("entry", "selector", "reference", "explicit")}
    assert topic_membership(compact) == expected
    model = SimilarityModel(compact, {}, [{"id": "candidate", "compact": repo("candidate", 1, "dos")}])
    assert model.topics == {**expected, "candidate": {"work"}}
    picks = {p["id"]: p["puntos"] for p in add.suggest_combos("entry", compact, {})}
    assert picks == {"selector": 2.5, "reference": 2, "explicit": 2, "excluded": 0.5}


def test_similarity_topics_match_every_topic_in_public_catalog():
    compact, _ = read_indices(ROOT)
    web = build_catalog(ROOT)
    expected = {(rid, topic["id"]) for area in web["discovery"]["areas"]
                for topic in area["topics"] for rid in topic["repo_ids"]}
    actual = {(rid, topic) for rid, topics in topic_membership(compact).items() for topic in topics}
    assert actual == expected
    assert {rid for rid, _ in actual} == {repo["id"] for repo in web["repos"]}
