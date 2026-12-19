"""Regresiones de ingesta, selección, recuperación y aislamiento entre ejecuciones."""
import base64
import hashlib
import importlib.util
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import pytest
from typer.testing import CliRunner

from repo_intelligence.analysis import curation
from repo_intelligence.analysis.recommend import recommend
from repo_intelligence.cli import app
from repo_intelligence.core import io
from repo_intelligence.core.catalog import read_indices
from repo_intelligence.core.paths import ProjectPaths
from repo_intelligence.curate.add import run_add
from repo_intelligence.git import status
from repo_intelligence.git.discover import discover_repos
from repo_intelligence.tools.process import Outcome
from test_validar_biblioteca_drive import SUB, ficha, library, vb


def _maintenance(name):
    path = Path(__file__).resolve().parents[1] / "scripts" / f"{name}.py"
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


audit_sources = _maintenance("audit_sources")
refresh_summaries = _maintenance("refresh_summaries")
ingest_new_repos = _maintenance("ingest_new_repos")
extract_all_readmes = _maintenance("extract_all_readmes")


def test_catalog_uses_one_lock_for_the_same_root_under_different_tempdirs(tmp_path, monkeypatch):
    paths = []
    original = io.FileLock

    def observe(path, **kwargs):
        paths.append(Path(path).resolve())
        return original(path, **kwargs)

    monkeypatch.setattr(io, "FileLock", observe)
    for name in ("worker-a", "worker-b"):
        temp = tmp_path / name
        temp.mkdir()
        monkeypatch.setattr(tempfile, "tempdir", str(temp))
        with io.catalog_update(tmp_path):
            pass
    assert len(paths) == 2 and paths[0] == paths[1]


@pytest.mark.parametrize("via_cli", [True, False])
def test_simulation_does_not_recover_a_prepared_write(tmp_path, monkeypatch, via_cli):
    monkeypatch.chdir(tmp_path)
    pending = tmp_path / "data/.alta-pendiente"
    io.write_json(pending / "archivos.json", ["fixture.json"])
    io.write_json(pending / "0", {"example": 1})
    io.write_json(tmp_path / "INDICE_IA.json", {"categories": [{"num": 1}], "repos": [{"id": "x", "cat": 1}]})
    io.write_json(tmp_path / "INDICE_IA.detalle.json", {"repos": {"x": {"cat": 1}}})
    if via_cli:
        result = CliRunner().invoke(app, ["add", "x", "--simular"])
        assert result.exit_code and "pendiente" in result.output.lower()
    else:
        with pytest.raises(ValueError, match="pendiente"):
            run_add(tmp_path, {"repos": []}, simulate=True)
    assert not (tmp_path / "fixture.json").exists()
    assert (pending / "0").is_file()
    with io.catalog_update(tmp_path):
        assert io.read_json(tmp_path / "fixture.json", None) == {"example": 1}
    assert not pending.exists()


def test_new_inferred_records_remain_drafts(tmp_path):
    io.write_json(tmp_path / "INDICE_IA.json", {"categories": [{"num": 13}], "repos": []})
    io.write_json(tmp_path / "INDICE_IA.detalle.json", {"repos": {}})
    curation.merge_into_indices(tmp_path, "sample", {"cat": 13, "_auto": True}, {"desc": "Ejemplo"})
    assert read_indices(tmp_path)[0]["repos"][0].get("borrador")
    with pytest.raises(ValueError, match="borrador"):
        read_indices(tmp_path, for_publication=True)


@pytest.mark.parametrize("has_readme", [True, False])
def test_failed_extraction_cannot_supply_an_old_readme(tmp_path, monkeypatch, has_readme):
    monkeypatch.setattr(shutil, "which", lambda _: None)
    path = tmp_path / "clone"
    path.mkdir()
    readme = path / "README.md"
    if has_readme:
        readme.write_text("# Ejemplo\n\nContenido actual sobre documentos PDF.", encoding="utf-8")
    record = {"id": "ejemplo", "path": str(path), "readme": str(readme)}
    io.write_yaml(tmp_path / "registry/repos.yaml", {"repos": [record]})
    old = tmp_path / "data/extracted/ejemplo/readme.md"
    old.parent.mkdir(parents=True)
    old.write_text("# Anterior\n\nTexto obsoleto de otro documento.", encoding="utf-8")
    curation.run_enrich_for_new(tmp_path, force_analyze=True)
    draft = (tmp_path / "data/drafts/ejemplo.json").read_text(encoding="utf8")
    assert "obsoleto" not in draft
    assert ("Contenido actual" in draft) == has_readme
    assert "obsoleto" in old.read_text(encoding="utf8")


def test_remote_metadata_is_filtered_before_persistence(tmp_path, monkeypatch):
    clean = "https://example.invalid/team/docs.git"
    unsafe = ["https://user:fixture@example.invalid/team/docs.git", clean + "?fixture=1",
              clean + "#fixture", "ssh://person@example.invalid/team/docs.git"]
    data = "\n".join(f"origin\t{value} (fetch)" for value in unsafe + [clean])
    monkeypatch.setattr(status, "run_tool", lambda *a: (Outcome.OK, data.encode()))
    assert status.remotes(tmp_path) == [clean]
    record = {"id": "docs", "path": str(tmp_path), "remotes": unsafe}
    assert not curation.build_profile(record, ProjectPaths.load(tmp_path))["repo_url"]
    draft = curation.save_draft(tmp_path, "docs", {}, {"repo": unsafe[0]}, {"repo_url": unsafe[1]})
    assert "fixture" not in draft.read_text(encoding="utf8")


def test_duplicate_slugs_fail_before_writing_registry(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    for name in ("foo-bar", "foo_bar"):
        (tmp_path / "library" / name).mkdir(parents=True)
    result = CliRunner().invoke(app, ["discover", "--base", "library"])
    assert result.exit_code and "foo-bar" in result.output
    assert not (tmp_path / "registry/repos.yaml").exists()
    with pytest.raises(ValueError, match="foo-bar"):
        discover_repos(tmp_path / "library")


@pytest.mark.parametrize("name", ["alfa", "beta"])
def test_standalone_recommend_uses_configured_scan(tmp_path, monkeypatch, name):
    monkeypatch.chdir(tmp_path)
    io.write_yaml(tmp_path / "config/paths.yaml", {
        "project_root": name, "scan_index": "other/scan.json",
        "detail_index": "other/detail.json", "winners_index": "other/winners.json",
    })
    root = tmp_path / name
    io.write_json(root / "other/scan.json", {"repos": [{"id": name, "cat": 1}]})
    io.write_json(root / "other/detail.json", {"repos": [{"id": name, "name": "Nuevo"}]})
    io.write_json(root / "ai_index/REPOS.scan.json", {"repos": [{"id": "anterior", "cat": 1}]})
    result = recommend(root, name + " anterior")
    assert [(e["id"], e["name"]) for e in result["recommended_repos"]] == [(name, "Nuevo")]
    assert (root / result["latest_superguide_file"]).exists()


def test_only_dated_input_runs_reach_the_drive_queue(tmp_path):
    row = "estado: terminada\n| X-2121401671418863948 | nueva | " + SUB + " | |\n"
    root = library(tmp_path, [ficha()], {"grok/2026-12-10.md": row, "grok/2026-13-50.md": row})
    for agent in ("codex", "test"):
        folder = root / "90_Corridas" / agent
        folder.mkdir()
        (folder / "2026-12-11.md").write_text(row, encoding="utf8")
    report = vb.validate(root, since="2026-12-10")
    assert [x["run"] for x in report.to_review] == ["90_Corridas/grok/2026-12-10.md"]
    assert report.errors
    with pytest.raises(ValueError, match="fecha"):
        vb.validate(root, since="2026-02-30")


@pytest.mark.parametrize("issue", ["source", "date", "empty", "duplicate"])
def test_invalid_metadata_is_not_queued(tmp_path, issue):
    doc = {
        "source": ficha(fuente="https://example.invalid/x.com/autor/status/2121401671418863948"),
        "date": ficha(capturado="2026-02-30"),
        "empty": ficha(id=""),
        "duplicate": ficha().replace("responsable: grok", "responsable: muse\nresponsable: grok"),
    }[issue]
    row = "estado: terminada\n| X-2121401671418863948 | nueva | " + SUB + " | |\n"
    root = library(tmp_path, [doc], {"grok/2026-12-10.md": row})
    report = vb.validate(root, since="2026-12-10")
    assert report.errors and not report.to_review


@pytest.mark.serie
def test_two_real_writers_with_different_temp_directories(tmp_path):
    other = tmp_path / "temp-worker"
    other.mkdir()
    env = {**os.environ, "TMP": str(other), "TEMP": str(other), "TMPDIR": str(other)}
    worker = """
from pathlib import Path
import sys
from repo_intelligence.core.io import catalog_update, read_json, write_catalog_batch
root = Path(sys.argv[1])
print('ready', flush=True)
with catalog_update(root):
    state = root / 'state.json'
    write_catalog_batch(root, {state: {**read_json(state, {}), 'second': 2}})
"""
    with io.catalog_update(tmp_path):
        proc = subprocess.Popen([sys.executable, "-c", worker, str(tmp_path)], stdout=subprocess.PIPE, env=env)
        assert proc.stdout.readline().strip() == b"ready"
        with pytest.raises(subprocess.TimeoutExpired):
            proc.wait(timeout=0.4)
        io.write_catalog_batch(tmp_path, {tmp_path / "state.json": {"first": 1}})
    assert proc.wait(timeout=30) == 0
    assert io.read_json(tmp_path / "state.json", {}) == {"first": 1, "second": 2}


def test_local_draft_excludes_private_fields_and_never_rewrites_history(tmp_path):
    io.write_json(tmp_path / "INDICE_IA.json", {"categories": [{"num": 13}], "repos": []})
    io.write_json(tmp_path / "INDICE_IA.detalle.json", {"repos": {}})
    io.write_json(tmp_path / "data/retired.json", {"repos": [{"id": "old", "gh": "example/retired"}]})
    historical = tmp_path / "data/drafts/sample.json"
    io.write_json(historical, {"revision": 1})
    entry = {"cat": 13, "_auto": True, "one": "private-fixture"}
    card = {"repo": "https://example.invalid/team/private-fixture", "desc": "private-fixture", "_auto": True}
    current = curation.save_draft(tmp_path, "sample", entry, card, {})
    assert current.parent.name == ".local" and io.read_json(historical, {}) == {"revision": 1}
    assert curation.merge_into_indices(tmp_path, "sample", entry, card)
    assert not curation.merge_into_indices(tmp_path, "sample", entry, card)
    assert not curation.merge_into_indices(tmp_path, "old", entry, card)
    assert not curation.merge_into_indices(tmp_path, "other", entry, {"repo": "https://github.com/example/retired.git"})
    assert "private-fixture" not in str(read_indices(tmp_path))
    with pytest.raises(ValueError):
        curation.save_draft(tmp_path, "../invalid", {}, {}, {})


@pytest.mark.parametrize("condition", ["different-actor", "platform", "too-large", "empty-terms"])
def test_drive_checks_sender_and_refuses_missing_privacy_filter(tmp_path, monkeypatch, condition):
    actor = "muse" if condition == "different-actor" else "grok"
    row = "estado: terminada\n| X-2121401671418863948 | nueva | " + SUB + " | |\n"
    item = ficha(plataforma="Facebook" if condition == "platform" else "X")
    root = library(tmp_path, [item], {f"{actor}/2026-12-10.md": row})
    if condition == "too-large":
        monkeypatch.setattr(vb, "MAX_ERR", len(item) - 1)
    if condition == "empty-terms":
        terms = tmp_path / "terms.txt"
        terms.write_bytes(b"\n   ")
        assert vb.main([str(root), "--terminos-privados", str(terms)]) == 1
    else:
        report = vb.validate(root, since="2026-12-01")
        assert report.errors and not report.to_review


def test_message_requires_the_actual_title_date_and_platform(tmp_path):
    identifier = vb.message_id("Instagram", "2026-11-15", "Título")
    item = ficha(identifier, "", plataforma="Instagram", responsable="muse", formato="mensaje")
    row = f"estado: terminada\n| {identifier} | nueva | {SUB} | |\n"
    root = library(tmp_path, [item], {"muse/2026-11-15.md": row})
    assert vb.validate(root, since="2026-11-14").to_review
    (root / SUB).write_text(item.replace("Título", "Otro título"), encoding="utf8")
    report = vb.validate(root, since="2026-11-14")
    assert report.errors and not report.to_review


def test_audit_cache_requires_current_public_identity_and_verified_bytes(tmp_path, monkeypatch):
    full = "example/demo"
    entry = {"id": "example", "gh": full, "github_id": 42}
    folder = tmp_path / "data/extracted/example"
    io.write_json(folder / "access-review.json", {"id": "example", "gh": "another/demo", "error": "old"})
    raw = b"# Example\n\nNo API key needed.\n"
    meta = {"id": 42, "private": False, "full_name": full}
    doc = {"content": base64.b64encode(raw).decode(), "encoding": "base64", "path": "README.md",
           "sha": hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest(),
           "html_url": f"https://github.com/{full}/blob/main/README.md"}
    calls = []

    def fake(path):
        calls.append(path)
        return doc if path.endswith("/readme") else meta

    monkeypatch.setattr(audit_sources, "gh_api", fake)
    fresh = audit_sources.collect(tmp_path, entry)
    assert fresh["gh"] == full and fresh["evidence"] and not fresh["error"]
    assert audit_sources.collect(tmp_path, entry) == fresh
    for overrides in ({"private": True}, {"id": 43}, {"full_name": "new/demo"}, {"archived": True}):
        saved = meta.copy()
        meta.update(overrides)
        calls.clear()
        assert audit_sources.collect(tmp_path, entry)["error"]
        assert calls == [f"repos/{full}"]
        meta.update(saved)
        meta.pop("archived", None)
    doc["content"] = base64.b64encode(b"unconfirmed").decode()
    assert audit_sources.collect(tmp_path, entry, refresh=True)["error"]
    assert (folder / "readme.md").read_bytes() == raw
    assert io.read_json(folder / "access-review.json", None) == fresh


def test_refresh_preview_and_interrupted_second_file_are_recoverable(tmp_path, monkeypatch):
    clone = tmp_path / "clone"
    clone.mkdir()
    text = "Convierte los libros de ejemplo a un formato que se puede consultar con un lector de documentos."
    (clone / "README.md").write_text("# Demo\n\n" + text, encoding="utf8")
    rows = [{"id": "draft", "cat": 1, "borrador": True}, {"id": "approved", "cat": 1, "one": "Editorial"},
            {"id": "alias", "cat": 1, "borrador": True, "alias_of": "approved"}]
    cards = {r["id"]: {"cat": 1} for r in rows}
    io.write_yaml(tmp_path / "registry/repos.yaml", {"repos": [{"id": r["id"], "path": str(clone)} for r in rows]})
    io.write_json(tmp_path / "INDICE_IA.json", {"categories": [{"num": 1, "count": 2}], "repos": rows})
    detail = tmp_path / "INDICE_IA.detalle.json"
    io.write_json(detail, {"repos": cards})
    paths = ProjectPaths.load(tmp_path)
    before = read_indices(tmp_path)
    assert refresh_summaries.refresh(paths) == [(1, "one"), (1, "desc")]
    assert read_indices(tmp_path) == before
    replace = Path.replace

    def interrupted(path, target):
        if target == detail:
            raise PermissionError("fixture")
        return replace(path, target)

    with monkeypatch.context() as context:
        context.setattr(Path, "replace", interrupted)
        with pytest.raises(PermissionError):
            refresh_summaries.refresh(paths, apply=True)
    with pytest.raises(io.RecoveryRequired):
        refresh_summaries.refresh(paths)
    compact, detail_doc = read_indices(tmp_path)
    assert compact["repos"][0]["one"] == detail_doc["repos"]["draft"]["desc"] == text
    assert compact["repos"][1:] == rows[1:] and compact["categories"][0]["count"] == 2
    assert not refresh_summaries.refresh(paths, apply=True)


def test_local_ingest_keeps_last_good_extraction_on_oversize(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    io.write_yaml(tmp_path / "config/paths.yaml", {
        "project_root": "catalog", "repo_library": "copies", "extracted_dir": "extractions",
        "registry_file": "links/registry.yaml",
    })
    root = tmp_path / "catalog"
    clone = root / "copies/sample"
    clone.mkdir(parents=True)
    readme = clone / "README.md"
    readme.write_bytes(b"# Example\n\nThis repository describes a PDF library for reading and searching documents.")
    io.write_yaml(root / "links/registry.yaml", {"repos": [{"id": "sample", "path": str(clone)}]})
    io.write_json(root / "INDICE_IA.json", {"categories": [{"num": 13}], "repos": []})
    io.write_json(root / "INDICE_IA.detalle.json", {"repos": {}})
    assert ingest_new_repos.main() == 0
    snapshot = root / "extractions/sample/readme.md"
    assert snapshot.read_bytes() == readme.read_bytes()
    assert read_indices(root)[0]["repos"][0]["borrador"]
    assert not (tmp_path / "INDICE_IA.json").exists()
    monkeypatch.setenv("REPO_TOOL_MAX_BYTES", "24")
    assert extract_all_readmes.main() == 1
    assert snapshot.read_bytes() == readme.read_bytes()


@pytest.mark.parametrize("config", [[], {"scan_index": 44}, {"registry_file": " "}])
def test_invalid_path_types_fail_at_startup(tmp_path, config):
    io.write_yaml(tmp_path / "config/paths.yaml", config)
    with pytest.raises(ValueError, match="paths.yaml"):
        ProjectPaths.load(tmp_path)


@pytest.mark.parametrize("args", [["add", "sample", "--sugerir-combos"], ["score", "--mostrar", "sample"]])
def test_queries_cannot_finish_pending_writes(tmp_path, monkeypatch, args):
    monkeypatch.chdir(tmp_path)
    pending = tmp_path / "data/.alta-pendiente"
    io.write_json(pending / "archivos.json", ["sample.json"])
    io.write_json(pending / "0", {"ok": True})
    response = CliRunner().invoke(app, args)
    assert response.exit_code and "pendiente" in response.output.lower()
    assert (pending / "0").exists() and not (tmp_path / "sample.json").exists()


def test_legacy_crlf_blob_requires_an_intact_file(tmp_path, monkeypatch):
    from repo_intelligence.core import publication

    folder = tmp_path / "human/fichas"
    folder.mkdir(parents=True)
    target = folder / "sample.md"
    raw = b"<sub>Generado por ejemplo\r\nNo edites este archivo a mano.\r\n"
    oid = hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()
    listing = f"100644 blob {oid}\thuman/fichas/sample.md\0".encode()
    monkeypatch.setattr(publication, "run_tool", lambda *args: (Outcome.OK, listing))
    target.write_bytes(raw + b"manual")
    with pytest.raises(ValueError, match="modificada"):
        publication.adopt_baseline(tmp_path)
    target.write_bytes(raw)
    publication.adopt_baseline(tmp_path)
    saved = io.read_json(tmp_path / "human" / publication.GUIDES, {})
    assert "fichas/sample.md" in saved["files"]
    assert target.read_bytes() == raw
