"""Presupuesto de transferencia y comprobación móvil en Chromium sin servicios externos."""
import base64
import gzip
import hashlib
import json
import re
import threading
from pathlib import Path
from urllib.parse import urlsplit

import pytest
from playwright.sync_api import expect, sync_playwright

from repo_intelligence.web.build import build_site, make_server

ROOT = Path(__file__).resolve().parents[1]
MAX_HOME_HTML = 1_300_000
MAX_HOME_GZIP = 360_000
MAX_CATALOG_GZIP = 1_600_000
MAX_PART = 2 * 1024**2


@pytest.fixture(scope="module")
def site(tmp_path_factory):
    output = tmp_path_factory.mktemp("web-performance")
    build_site(ROOT, output)
    return output


@pytest.fixture
def server(site):
    httpd, url = make_server(site, 0)
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    try:
        yield url
    finally:
        httpd.shutdown()
        httpd.server_close()
        thread.join(timeout=5)


def test_catalog_budget_and_detail_integrity(site):
    html = (site / "index.html").read_bytes()
    zipped = len(gzip.compress(html, compresslevel=6))
    assert len(html) <= MAX_HOME_HTML
    assert zipped <= MAX_HOME_GZIP
    assert html.index(b'src="search.js') < html.index(b'src="guided.js') < html.index(b'src="app.js')
    inline = re.search(rb'<script id="catalog-data" type="application/json">(.*?)</script>', html)
    index = json.loads(inline.group(1))
    canonical = json.loads((site / "catalog.json").read_bytes())
    assert [r["id"] for r in index["repos"]] == [r["id"] for r in canonical["repos"]]
    for i, expected in enumerate(index["detail_integrity"]):
        data = (site / f"catalog-details-{i}.js").read_bytes()
        assert len(data) <= MAX_PART
        assert expected["version"].encode() in data[:100]
        assert expected["integrity"] == "sha256-" + base64.b64encode(hashlib.sha256(data).digest()).decode()
        zipped += len(gzip.compress(data, compresslevel=6))
    assert zipped <= MAX_CATALOG_GZIP
    for asset in [site / "index.html", site / "catalog.json", *site.glob("*.js"), *site.glob("*.css")]:
        assert b"\r\n" not in asset.read_bytes()


@pytest.mark.parametrize("portable", [False, True])
@pytest.mark.serie
def test_mobile_home_search_back_and_direct_detail(site, server, portable):
    index = (site / "index.html").as_uri() if portable else server
    canonical = json.loads((site / "catalog.json").read_bytes())
    first = canonical["repos"][0]
    requests, errors = [], []
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        try:
            page = browser.new_page(viewport={"width": 390, "height": 844}, has_touch=True,
                                    is_mobile=True, reduced_motion="reduce")
            session = page.context.new_cdp_session(page)
            session.send("Emulation.setCPUThrottlingRate", {"rate": 4})
            if portable:
                page.context.set_offline(True)
            page.on("pageerror", lambda error: errors.append(str(error)))
            page.on("request", lambda req: requests.append(urlsplit(req.url).path.split("/")[-1]))
            page.goto(index)
            search = page.locator("#home-query")
            expect(search).to_be_visible(timeout=30000)
            ready_ms = page.evaluate("performance.now()")
            assert "catalog.json" not in requests and not any("catalog-details" in name for name in requests)
            search.fill(first["id"])
            start = page.evaluate("performance.now()")
            search.press("Enter")
            expect(page.locator("#results")).to_be_visible(timeout=30000)
            elapsed_ms = page.evaluate("performance.now()") - start
            print(f"mobile portable={portable}: home={ready_ms:.0f} ms, search={elapsed_ms:.0f} ms")
            assert json.loads(page.locator("#catalog-data").text_content()) == canonical
            assert requests.count("catalog-details-0.js") == 1
            page.go_back()
            expect(search).to_be_visible(timeout=30000)
            page.go_forward()
            expect(page.locator("#results")).to_be_visible()
            assert requests.count("catalog-details-0.js") == 1
            page.goto("about:blank")
            page.goto(index + "#/repo/" + first["id"])
            expect(page.locator("main h1")).to_have_text(first["name"], timeout=30000)
            assert not errors
        finally:
            browser.close()


@pytest.mark.serie
def test_failed_part_is_retried_without_mixing_versions(site, server):
    canonical = json.loads((site / "catalog.json").read_bytes())
    first = canonical["repos"][0]
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        try:
            page = browser.new_page(reduced_motion="reduce")
            requests = []
            page.on("request", lambda req: requests.append(urlsplit(req.url).path))
            page.route("**/catalog-details-0.js?*", lambda route: route.abort(), times=1)
            page.route("**/catalog-details-1.js?*", lambda route: route.fulfill(
                status=200, content_type="application/javascript", body="window.invalidPart = true"), times=1)
            page.goto(server + "#/repo/" + first["id"])
            retry = page.get_by_role("button", name="Reintentar")
            expect(retry).to_be_visible()
            assert "detail_integrity" in json.loads(page.locator("#catalog-data").text_content())
            assert not page.evaluate("Boolean(window.invalidPart)")
            page.wait_for_load_state("networkidle")
            retry.click()
            expect(page.locator("main h1")).to_have_text(first["name"], timeout=30000)
            assert requests.count("/catalog-details-0.js") == requests.count("/catalog-details-1.js") == 2
            assert requests.count("/catalog-details-2.js") == 1
            assert json.loads(page.locator("#catalog-data").text_content()) == canonical
        finally:
            browser.close()
