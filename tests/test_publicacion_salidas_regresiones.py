import json
from pathlib import Path

import pytest
from playwright.sync_api import expect, sync_playwright

from repo_intelligence.core.catalog import load_catalog
from repo_intelligence.core.io import catalog_update
from repo_intelligence.guides.render import render_all
from repo_intelligence.llm import export
from repo_intelligence.menu.export import export_menu
from repo_intelligence.web.build import build_site


CANONICAL_URL = "https://codeberg.org/mrmn/PdfDing"


def _write_indices(root, compact, detail):
    (root / "INDICE_IA.json").write_text(json.dumps(compact), encoding="utf-8")
    (root / "INDICE_IA.detalle.json").write_text(json.dumps(detail), encoding="utf-8")


def _snapshot(root):
    return {path.relative_to(root): path.read_bytes() for path in root.rglob("*") if path.is_file()}


@pytest.fixture
def catalog(tmp_path):
    compact = {
        "categories": [{"num": 13, "title": "Documentos", "subs": [
            {"key": "gestion", "title": "Gestión"}, {"key": "pdf", "title": "Herramientas PDF"},
        ]}],
        "repos": [{"id": "pdfding", "name": "PdfDing", "gh": "example/pdf-mirror", "cat": 13,
                   "sub": "gestion", "role": "app", "one": "Organiza documentos PDF en una biblioteca navegable."}],
    }
    detail = {"repos": {"pdfding": {"repo": CANONICAL_URL, "desc": "Biblioteca de documentos PDF."}}}
    _write_indices(tmp_path, compact, detail)
    # En Unix el bloqueo del catálogo conserva su inode después de la primera lectura.
    with catalog_update(tmp_path):
        pass
    return tmp_path, compact, detail


@pytest.mark.parametrize("draft_signal", ["borrador", "editorial_review", "descripcion_revision", "nested_marker"])
def test_all_publishers_reject_drafts_before_changing_existing_outputs(catalog, draft_signal):
    root, compact, detail = catalog
    for name in (
        "Guia.md", "human/fichas/pdfding.md", "menu_portable/REPO_MENU.md",
        "menu_portable/REPO_MENU_cats/13-documentos.md", "web/index.html", "llm/categoria-13.md",
    ):
        previous_file = root / name
        previous_file.parent.mkdir(parents=True, exist_ok=True)
        previous_file.write_bytes(b"Publicacion anterior\r\n")

    card = detail["repos"]["pdfding"]
    if draft_signal == "borrador":
        compact["repos"][0]["borrador"] = True
    elif draft_signal == "nested_marker":
        card["getting_started"] = {"prerequisites": ["PENDIENTE: ejemplo sintético"]}
    else:
        card[draft_signal] = {"status": "draft"}
    _write_indices(root, compact, detail)
    previous = _snapshot(root)
    assert load_catalog(root).get("pdfding")["desc"] == card["desc"]

    for publish in (
        lambda: render_all(root),
        lambda: export_menu(root),
        lambda: build_site(root, root / "web"),
        lambda: export.export_llm(root, root / "llm"),
    ):
        with pytest.raises(ValueError, match=r"borrador.*pdfding"):
            publish()
        assert _snapshot(root) == previous


def test_llm_reexport_preserves_manual_files_and_retires_owned_files(catalog):
    root, compact, detail = catalog
    out = root / "llm"
    out.mkdir()
    manual = out / "categoria-propia.md"
    manual_category = out / "categoria-99.md"
    for path in (manual, manual_category):
        path.write_bytes(b"Aviso editorial manual\r\n")

    export.export_llm(root, out)
    assert (out / "categoria-13-gestion.md").is_file()

    compact["repos"][0]["sub"] = "pdf"
    _write_indices(root, compact, detail)
    export.export_llm(root, out)
    assert not (out / "categoria-13-gestion.md").exists()
    assert (out / "categoria-13-pdf.md").is_file()
    assert manual.read_bytes() == manual_category.read_bytes() == b"Aviso editorial manual\r\n"


def test_llm_preserves_existing_export_when_preparation_fails(catalog, monkeypatch):
    root, _, _ = catalog
    out = root / "llm"
    export.export_llm(root, out)
    previous = _snapshot(out)
    write_doc = export._write_doc

    def fail_on_second_doc(stage, name, *args):
        if name == "categoria-13.md":
            assert (stage / "categoria-13-gestion.md").is_file()
            raise OSError("fallo sintético de preparación")
        return write_doc(stage, name, *args)

    monkeypatch.setattr(export, "_write_doc", fail_on_second_doc)
    with pytest.raises(OSError, match="fallo sintético de preparación"):
        export.export_llm(root, out)
    assert _snapshot(out) == previous


def test_llm_preserves_manual_file_at_a_generated_filename(catalog):
    root, _, _ = catalog
    out = root / "llm"
    out.mkdir()
    (out / "categoria-13.md").write_bytes(b"Documento manual")
    previous = _snapshot(out)

    with pytest.raises(FileExistsError, match="categoria-13.md"):
        export.export_llm(root, out)
    assert _snapshot(out) == previous


def test_llm_restores_previous_files_if_manifest_replacement_fails(catalog, monkeypatch):
    root, compact, detail = catalog
    out = root / "llm"
    export.export_llm(root, out)
    previous = _snapshot(out)
    compact["repos"][0]["sub"] = "pdf"
    _write_indices(root, compact, detail)
    replace = Path.replace

    def fail_on_manifest(path, target):
        if target == out / "index.json":
            raise PermissionError("fallo sintético de publicación")
        return replace(path, target)

    monkeypatch.setattr(Path, "replace", fail_on_manifest)
    with pytest.raises(PermissionError, match="fallo sintético de publicación"):
        export.export_llm(root, out)
    assert _snapshot(out) == previous


def test_web_and_agent_docs_share_the_canonical_repo_url(catalog):
    root, _, _ = catalog
    site = root / "web"
    build_site(root, site)
    web_card = json.loads((site / "catalog.json").read_bytes())["repos"][0]
    assert web_card["repo_url"] == CANONICAL_URL
    for name in ("categoria-13.md", "categoria-13-gestion.md"):
        text = (site / "llm" / name).read_text(encoding="utf-8")
        assert f"**Repo:** {web_card['repo_url']}" in text
        assert "https://github.com/example/pdf-mirror" not in text


@pytest.mark.serie  # navegador con esperas de Playwright (ADR-0001)
def test_repo_deep_links_on_first_load_in_chromium(catalog):
    root, _, _ = catalog
    site = root / "web"
    build_site(root, site)
    index = (site / "index.html").as_uri()

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        try:
            for slug, heading, title in (
                ("100%", "No está en el estante", "Ficha — Alexandría"),
                ("%E0%A4%A", "No está en el estante", "Ficha — Alexandría"),
                ("%70dfding", "PdfDing", "PdfDing — Alexandría"),
            ):
                context = browser.new_context()
                context.route("http**://**/*", lambda route: route.abort())
                page = context.new_page()
                errors = []
                page.on("pageerror", lambda error: errors.append(str(error)))
                page.goto(f"{index}#/repo/{slug}")
                expect(page.locator("main h1")).to_have_text(heading)
                expect(page).to_have_title(title)
                assert not errors
                context.close()
        finally:
            browser.close()


@pytest.mark.parametrize("failure", ["index.html", "catalog-details-5.js", ".alexandria-web.json"])
def test_web_and_llm_rollback_and_retry_together(catalog, monkeypatch, failure):
    root, compact, detail = catalog
    site = root / "docs"
    build_site(root, site)
    note = site / "adr/manual.md"
    note.parent.mkdir()
    note.write_bytes(b"manual")
    old = _snapshot(site)
    compact["repos"][0]["sub"] = "pdf"
    detail["repos"]["pdfding"]["desc"] = "Nueva versión sintética para verificar el segundo intento."
    _write_indices(root, compact, detail)
    replace = Path.replace

    def fail_once(path, target):
        if target == site / failure:
            raise OSError("sin espacio")
        return replace(path, target)

    with monkeypatch.context() as patch:
        patch.setattr(Path, "replace", fail_once)
        with pytest.raises(OSError, match="sin espacio"):
            build_site(root, site)
    assert _snapshot(site) == old
    build_site(root, site)
    assert note.read_bytes() == b"manual"
    assert (site / "llm/categoria-13-pdf.md").is_file()
    assert not (site / "llm/categoria-13-gestion.md").exists()
    assert _snapshot(site) != old


@pytest.mark.parametrize("name", ["llm/categoria-13.md", "llm/categoria-13-gestion.md", "app.js"])
def test_modified_generated_files_cannot_be_overwritten_or_retired(catalog, name):
    root, compact, detail = catalog
    site = root / "docs"
    build_site(root, site)
    (site / name).write_text("Edición manual", encoding="utf8")
    old = _snapshot(site)
    compact["repos"][0]["sub"] = "pdf"
    _write_indices(root, compact, detail)
    with pytest.raises(FileExistsError):
        build_site(root, site)
    assert _snapshot(site) == old
    if name.startswith("llm/"):
        with pytest.raises(FileExistsError):
            export.export_llm(root, site / "llm")
        assert _snapshot(site) == old


def test_web_does_not_install_a_partial_render(catalog, monkeypatch):
    root, compact, detail = catalog
    site = root / "web"
    build_site(root, site)
    old = _snapshot(site)
    detail["repos"]["pdfding"]["desc"] = "Modificación temporal del contenido."
    _write_indices(root, compact, detail)
    write = Path.write_text

    def fail_before_html(path, *args, **kwargs):
        if path.name == "index.html":
            raise OSError("preparación interrumpida")
        return write(path, *args, **kwargs)

    monkeypatch.setattr(Path, "write_text", fail_before_html)
    with pytest.raises(OSError, match="interrumpida"):
        build_site(root, site)
    assert _snapshot(site) == old


def test_render_targets_custom_detail_index_without_overwriting_old_scan(catalog, monkeypatch):
    root, _, _ = catalog
    monkeypatch.chdir(root)
    config = root / "config/paths.yaml"
    config.parent.mkdir()
    config.write_text("registry_file: custom/registry.yaml\ndetail_index: custom/details.json\n", encoding="utf8")
    old = root / "ai_index/REPOS.detail.json"
    old.parent.mkdir()
    old.write_bytes(b"previous")
    render_all(root)
    assert old.read_bytes() == b"previous"
    assert json.loads((root / "custom/details.json").read_bytes())["repos"][0]["id"] == "pdfding"
