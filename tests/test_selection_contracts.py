"""Selection, access and navigation contracts shared by terminal and browser."""
import json
import subprocess
from pathlib import Path
from shutil import copyfile

import pytest
from playwright.sync_api import expect, sync_playwright

from repo_intelligence.analysis.recommend import recommend
from repo_intelligence.core.access import offline_verified
from repo_intelligence.core.catalog import read_indices
from repo_intelligence.core.install_mode import install_mode
from repo_intelligence.core.io import write_json
from repo_intelligence.web.build import build_site
from repo_intelligence.web.catalog import build_catalog

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "src/repo_intelligence/web/assets"
TASKS = {
    "Transcribir audio a texto": "stt",
    "Pasar voz a texto": "stt",
    "Texto a voz": "tts",
    "Crear voz a partir de texto": "tts",
    "Quiero hacer un proyecto útil": "",
    "video offline": "",
    "video sin conexión": "",
}


def test_cli_and_browser_respect_the_same_tasks_and_setup_levels(tmp_path):
    for name in ("INDICE_IA.json", "INDICE_IA.detalle.json"):
        copyfile(ROOT / name, tmp_path / name)
    for task, direction in TASKS.items():
        result = recommend(tmp_path, task, max_repos=3, access_route="no_api")
        picks = result["recommended_repos"]
        if direction:
            assert len(picks) == 3 and all(item["sub"] == direction for item in picks), task
            assert result["capability_coverage"][direction] == [item["id"] for item in picks]
        else:
            assert result["abstained"] and not picks
    evidence = {"status": "verified", "source": "https://example.org/test", "checked_at": "2026-01-01"}
    fixtures = [
        {"api": "required", "offline": evidence},
        {"api": "depends", "offline": evidence},
        {"api": "not_required"},
        {"api": "optional", "offline": {"status": "verified"}},
        {"api": "not_required", "offline": evidence},
    ]
    assert [offline_verified({"access": a}) for a in fixtures] == [False, False, False, False, True]
    catalog = build_catalog(ROOT)
    levels = set(catalog["labels"]["setup"])
    assert {item["setup"] for item in catalog["repos"]} == levels == {"easy", "medium", "heavy", "hard"}
    for level in levels:
        mode = install_mode({"id": "fixture", "setup": level})
        assert (mode == "deferred") == (level in {"heavy", "hard"})
    script = r"""
const assert = require('node:assert/strict');
const guide = require(process.argv[1]), search = require(process.argv[2]);
const {tasks, c, fixtures} = JSON.parse(require('fs').readFileSync(0,'utf8'));
const find = (query, items=c.repos) => search.search(items,c.categories,c.discovery.goals,new URLSearchParams(query));
for (const [project,direction] of Object.entries(tasks)) {
  const result = guide.recommend(c,{project,mode:'no_api'});
  assert.equal(result.picks.length,direction?3:0,project);
  assert.ok(result.picks.every(p => p.item.sub===direction),project);
  if(direction) {
    const matches=find({q:project});
    assert.ok(matches.length && matches.every(item=>item.sub===direction),project);
  }
}
for (const q of ['offline','sin conexión','video offline','sin internet']) {
  assert.ok(find({q}).every(item=>search.connectivity(item)==='verified'),q);
}
const samples=fixtures.map((access,i)=>({id:String(i), name:'sample', access, routes:['local_model']}));
assert.deepEqual(find({q:'offline'},samples).map(i=>i.id),['4']);
assert.deepEqual(samples.map(search.connectivity),['mixed','mixed','unknown','unknown','verified']);
assert.equal(find({q:'modelos locales'},samples).length,samples.length);
assert.ok(find({q:'modelos locales'}).some(r=>r.access.api==='required'));
assert.ok(find({q:'sin API'}).every(r=>['not_required','optional'].includes(r.access.api)));
assert.equal(c.labels.setup.hard,'Difícil');
for(const setup of Object.keys(c.labels.setup)) {
  const items=find({setup});
  assert.ok(items.length && items.every(i=>i.setup===setup));
  const sample={id:'test',name:'test',setup,access:{api:'not_required',local_model:'supported'}};
  const cat={repos:[sample],discovery:{goals:[{id:'task',starters:['test']}]}};
  const high=['hard','heavy'].includes(setup);
  for(const experience of Object.keys(guide.labels.experience)){
    const options={goal:'task',experience,mode:'local',os:'windows',ram:'small',gpu:'no'};
    const result=guide.recommend(cat,options);
    assert.equal(result.picks.length,high && experience==='beginner'?0:1);
    const advanced=guide.recommend(cat,{...options,ram:'large',gpu:'yes'});
    assert.equal(advanced.picks.length,1);
    assert.equal(advanced.picks[0].warnings.some(w=>w.includes('preparación')),high);
  }
}
const low=guide.recommend(c,{topic:'negocio-comunidades',experience:'beginner',mode:'local',os:'windows',ram:'small',gpu:'no'});
assert.ok(!low.picks.some(p=>search.highSetup(p.item)&&!p.useBrowser));
"""
    result = subprocess.run(
        ["node", "-e", script, str(ASSETS / "guided.js"), str(ASSETS / "search.js")],
        input=json.dumps({"tasks": TASKS, "c": catalog, "fixtures": fixtures}),
        capture_output=True, text=True, encoding="utf-8", timeout=90,
    )
    assert result.returncode == 0, result.stderr


def test_drafts_and_old_scans_do_not_reappear_in_decisions_or_context(tmp_path):
    compact, detail = read_indices(ROOT)
    rid = "whisper-cpp"
    entry = next(r for r in compact["repos"] if r["id"] == rid)
    card = detail["repos"][rid]
    write_json(tmp_path / "ai_index/REPOS.scan.json", {"repos": [entry, {**entry, "id": "old-scan"}]})
    write_json(tmp_path / "ai_index/REPOS.detail.json", {"repos": [{"id": rid, **card}]})
    entry["borrador"] = True
    card["editorial_review"]["status"] = "draft"
    write_json(tmp_path / "INDICE_IA.json", compact)
    write_json(tmp_path / "INDICE_IA.detalle.json", detail)
    assert read_indices(tmp_path)[1]["repos"][rid]["editorial_review"]["status"] == "draft"
    result = recommend(tmp_path, "Transcribir audio a texto", 7, access_route="no_api")
    assert result["recommended_repos"]
    decision, = (tmp_path / "data/decisions").glob("*.json")
    for path in (decision, tmp_path / result["superguide_file"], tmp_path / result["latest_superguide_file"]):
        text = path.read_text(encoding="utf-8")
        assert rid not in text and "old-scan" not in text


def test_scan_only_is_labelled_and_cannot_bypass_a_partial_catalog(tmp_path):
    write_json(tmp_path / "ai_index/REPOS.scan.json", {"repos": [
        {"id": "sample", "cat": 1}, {"id": "pending", "cat": 1, "borrador": True}
    ]})
    result = recommend(tmp_path, "sample pending")
    assert [r["id"] for r in result["recommended_repos"]] == ["sample"]
    assert "sin revisión" in (tmp_path / result["latest_superguide_file"]).read_text(encoding="utf-8")
    write_json(tmp_path / "INDICE_IA.json", {"repos": []})
    with pytest.raises((FileNotFoundError, ValueError)):
        recommend(tmp_path, "sample")


@pytest.mark.serie
def test_malformed_links_and_blocked_storage_in_portable_chromium(tmp_path):
    build_site(ROOT, tmp_path)
    index = (tmp_path / "index.html").as_uri()
    errors = []
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        try:
            page = browser.new_page()
            page.on("pageerror", lambda error: errors.append(str(error)))
            page.add_init_script("""
                Object.defineProperty(window, 'sessionStorage', {
                    get() { throw new DOMException('Denied', 'SecurityError'); }
                });
            """)
            page.goto(index + "#/laboratorio?n=abc")
            for value in ("abc", "1.5", "Infinity", "2e100", "-1", "0"):
                page.goto(index + "#/laboratorio?n=" + value)
                page.locator('button[data-action="choose-lab"]').first.click()
                page.locator(".verdict").wait_for()
                assert page.locator("main h1").inner_text()
                assert page.locator('.pager a[href^="#/laboratorio"]').count() == 2
            page.goto(index + "#/inicio")
            page.goto(index + "#/tecnica/%ZZ")
            page.get_by_role("heading", name="Esta técnica no está disponible").wait_for()
            page.locator('main a[href="#/tecnicas"]').first.click()
            page.goto(index + "#/explorar?q=video+offline&cat=12")
            page.get_by_text("Sin resultados con uso sin conexión verificado").wait_for()
            assert "API necesaria" in page.locator("#results").inner_text()
            assert "conexión por confirmar" in page.locator("#results").inner_text()
            page.goto(index + "#/explorar?setup=hard")
            expect(page.locator("#filter-setup")).to_have_value("hard")
            expect(page.locator("#filter-setup option:checked")).to_have_text("Difícil")
            assert "Difícil" in page.locator("#results").inner_text()
            page.goto(index + "#/repo/whisper-cpp?section=start")
            page.get_by_role("heading", name="Probar en el navegador").wait_for()
            expect(page.locator("#repo-start")).to_contain_text("388 MB")
            page.goto(index + "#/repo/buzz?section=start")
            expect(page.locator("#repo-start")).to_contain_text("Uso sin conexión documentado")
            assert not errors
        finally:
            browser.close()
