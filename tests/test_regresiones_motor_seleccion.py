from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from shutil import copyfile

import pytest
from typer.testing import CliRunner

from repo_intelligence.analysis.recommend import recommend, write_context_pack
from repo_intelligence.cli import app
from repo_intelligence.core.access import access_routes
from repo_intelligence.core.catalog import load_catalog
from repo_intelligence.core.install_mode import install_mode
from repo_intelligence.core.io import read_json, write_json
from repo_intelligence.core.models import RepoRecord
from repo_intelligence.indexes.build_scan import build_scan_index


ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture
def catalog_root(tmp_path):
    for name in ("INDICE_IA.json", "INDICE_IA.detalle.json"):
        copyfile(ROOT / name, tmp_path / name)
    return tmp_path


def run_cli(root, monkeypatch, *args):
    monkeypatch.chdir(root)
    result = CliRunner().invoke(app, list(args))
    assert result.exit_code == 0, (result.output, result.exception)
    return result.output


def decision_path(root, result):
    return root / "data" / "decisions" / f"{Path(result['superguide_file']).stem}.json"


@pytest.mark.parametrize("route", ["no_api", "codex"])
def test_ruta_web_conserva_guia_y_filtra_fichas(catalog_root, monkeypatch, route):
    output = run_cli(catalog_root, monkeypatch, "recommend", "--project", "Quiero hacer una página web", "--route", route)
    assert "HTML + CSS" in output
    latest = catalog_root / "ai_index" / "CONTEXT_PACKS" / "latest.md"
    assert "HTML + CSS" in latest.read_text(encoding="utf-8")

    panel = recommend(catalog_root, "panel web para editar registros", access_route=route)
    matches = panel["recommended_repos"]
    assert panel["web_project"]["stack"] == "ToolJet"
    assert [repo["id"] for repo in matches] == (["tooljet", "appsmith"] if route == "no_api" else ["tooljet"])
    assert panel["web_project"]["repo_ids"] == [repo["id"] for repo in matches]
    assert all(route in access_routes(repo) for repo in matches)
    has_appsmith_card = "../../human/fichas/appsmith.md" in latest.read_text(encoding="utf-8")
    assert has_appsmith_card == (route == "no_api")


@pytest.mark.parametrize(("suffix", "tool", "expected"), [
    ("sin utilizar Claude Code", "codex", "codex"),
    ("sin utilizar Claude Code", "auto", "auto"),
    ("sin Claude Code ni Antigravity, con Codex", "auto", "codex"),
    ("without using Claude Code and Codex", "auto", "auto"),
    ("con Claude Code", "codex", "codex"),
])
def test_consulta_sql_respeta_cliente_y_negaciones(catalog_root, suffix, tool, expected):
    result = recommend(catalog_root, f"Necesito consultas SQL en DuckDB {suffix}", build_tool=tool)
    assert result["build_tool"] == expected
    assert "claude_code_daily" not in result["detected_intents"]
    assert not result["abstained"]
    assert result["recommended_repos"][0]["id"] == "duckdb"


@pytest.mark.parametrize("tool", ["auto", "codex"])
def test_consulta_sin_coincidencias_abstiene(catalog_root, monkeypatch, tool):
    output = run_cli(catalog_root, monkeypatch, "recommend", "--project", "zzqqxxvv", "--tool", tool)
    assert "Sin recomendaciones" in output
    path, = (catalog_root / "data" / "decisions").glob("*.json")
    result = read_json(path, {})
    assert result["abstained"]
    assert result["recommended_repos"] == result["global_tools"] == []
    assert "Sin recomendaciones" in (catalog_root / result["superguide_file"]).read_text(encoding="utf-8")


def test_cli_rechaza_ruta_desconocida_sin_guardar(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    result = CliRunner().invoke(app, ["recommend", "--project", "Página web", "--route", "desconocida"])
    assert result.exit_code == 2
    assert "Unknown access route" in result.output
    assert not (tmp_path / "ai_index").exists()
    assert not (tmp_path / "data").exists()


def test_briefs_conservan_archivos_distintos_y_resultados_anteriores(catalog_root):
    prefix = "Quiero preparar un proyecto de ejemplo para mi equipo de trabajo que permita compartir y registrar "
    pdf, video = prefix + "documentos PDF", prefix + "video"
    legacy_stem = prefix.replace(" ", "-").lower()[:80]
    legacy = {"project": pdf, "abstained": True, "superguide_file": f"ai_index/SUPERGUIAS/{legacy_stem}.md"}
    legacy_guide = write_context_pack(catalog_root, legacy)
    assert legacy_guide == catalog_root / legacy["superguide_file"]
    legacy_text = legacy_guide.read_bytes()
    legacy_json = decision_path(catalog_root, legacy)
    write_json(legacy_json, legacy)

    with ThreadPoolExecutor(max_workers=2) as workers:
        first, second = workers.map(lambda brief: recommend(catalog_root, brief), (pdf, video))

    assert first["superguide_file"] != second["superguide_file"]
    assert legacy_guide.read_bytes() == legacy_text
    assert read_json(legacy_json, {}) == legacy
    guides = []
    for brief, result in ((pdf, first), (video, second)):
        assert read_json(decision_path(catalog_root, result), {}) == result
        guide = (catalog_root / result["superguide_file"]).read_bytes()
        assert brief.encode("utf-8") in guide
        guides.append(guide)

    latest = catalog_root / second["latest_superguide_file"]
    assert latest.read_bytes() in guides
    repeated = recommend(catalog_root, pdf)
    assert repeated["superguide_file"] == first["superguide_file"]
    assert latest.read_bytes() == (catalog_root / first["superguide_file"]).read_bytes()
    assert read_json(decision_path(catalog_root, second), {}) == second


def test_cli_conserva_una_decision_por_brief_ruta_y_cliente(catalog_root, monkeypatch):
    project = "panel web para editar registros"
    latest = catalog_root / "ai_index" / "CONTEXT_PACKS" / "latest.md"
    decisions = catalog_root / "data" / "decisions"
    saved = {}
    for route, tool in (("no_api", "auto"), ("codex", "auto"), ("codex", "codex")):
        run_cli(catalog_root, monkeypatch, "recommend", "--project", project, "--route", route, "--tool", tool)
        path, = set(decisions.glob("*.json")) - set(saved)
        decision = read_json(path, {})
        assert (decision["project"], decision["access_route"], decision["requested_tool"]) == (project, route, tool)
        guide = catalog_root / decision["superguide_file"]
        saved[path] = (path.read_bytes(), guide, guide.read_bytes())
        assert latest.read_bytes() == guide.read_bytes()

    assert len({guide for _, guide, _ in saved.values()}) == len(saved) == 3
    for path, (decision, guide, markdown) in saved.items():
        assert path.read_bytes() == decision
        assert guide.read_bytes() == markdown
    assert "--tool codex" in latest.read_text(encoding="utf-8")


def test_politicas_distintas_en_un_proceso_tambien_aplican_a_indices_derivados(tmp_path):
    roots = [tmp_path / "config-a", tmp_path / "config-b"]
    policies = ["  global: []\n  docker_local: []\n", "  local_project: []\n"]
    expected = [
        {"repomix": "reference_only", "markitdown": "local_project", "metabase": "reference_only"},
        {"repomix": "global", "markitdown": "reference_only", "metabase": "docker_local"},
    ]
    for root, policy in zip(roots, policies):
        config = root / "config" / "repo_policy.yaml"
        config.parent.mkdir(parents=True)
        config.write_text("repo_install_modes:\n" + policy, encoding="utf-8")
        repos = [{"id": rid, "name": rid, "cat": 1} for rid in expected[0]]
        write_json(root / "INDICE_IA.json", {"categories": [{"num": 1}], "repos": repos})
        write_json(root / "INDICE_IA.detalle.json", {"repos": {repo["id"]: {"desc": repo["id"]} for repo in repos}})
        stale = [{"id": rid, "name": rid, "install_mode": "global"} for rid in expected[0]]
        for name in ("REPOS.scan.json", "REPOS.detail.json"):
            write_json(root / "ai_index" / name, {"repos": stale})

    for idx in (0, 1, 0):
        root, modes = roots[idx], expected[idx]
        assert {rid: install_mode({"id": rid}, project_root=root) for rid in modes} == modes
        result = recommend(root, "repomix markitdown metabase")
        assert {repo["id"]: repo["install_mode"] for repo in result["recommended_repos"]} == modes
        assert {repo["id"] for repo in result["global_tools"]} & modes.keys() == {
            rid for rid, mode in modes.items() if mode == "global"
        }
        assert {repo["id"]: repo["install_mode"] for repo in load_catalog(root).repos} == modes

        output = root / "scan.json"
        records = [RepoRecord(id=rid, name=rid, path=str(root / rid)) for rid in modes]
        build_scan_index(root, output, records)
        scan = read_json(output, {})["repos"]
        assert {repo["id"]: repo["install_mode"] for repo in scan} == modes

    config = roots[0] / "config" / "repo_policy.yaml"
    config.write_text("repo_install_modes:\n  global: [repomix]\n", encoding="utf-8")
    assert install_mode({"id": "repomix"}, project_root=roots[0]) == "global"


def test_conflicts_cli_cubre_todos_los_pares_canonicos(catalog_root, monkeypatch):
    compact = read_json(catalog_root / "INDICE_IA.json", {})
    expected = {
        tuple(sorted((repo["id"], alternative)))
        for repo in compact["repos"] for alternative in repo.get("alt", [])
    }
    run_cli(catalog_root, monkeypatch, "conflicts")
    payload = read_json(catalog_root / "ai_index" / "CONFLICTS.json", {})
    assert [(row["repo_a"], row["repo_b"]) for row in payload["conflicts"]] == sorted(expected)
