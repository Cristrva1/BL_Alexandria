"""Regression checks for goal coverage, evidence and device restrictions."""
import json
from datetime import date
from pathlib import Path
import subprocess

from repo_intelligence.core.access import offline_verified
from repo_intelligence.web.catalog import build_catalog

ROOT = Path(__file__).resolve().parents[1]
MODULE = ROOT / "src/repo_intelligence/web/assets/guided.js"


def test_curated_goals_and_route_evidence():
    catalog = build_catalog(ROOT)
    goals = {item["id"] for item in catalog["discovery"]["goals"]}
    repos = {item["id"]: item for item in catalog["repos"]}
    assert not [rid for rid, item in repos.items() if not item["goals"] or set(item["goals"]) - goals]
    for rid, goal in {
        "langgraph": "agentes", "langfuse": "operar-modelos", "pytorch": "entrenar",
        "ace-step-1.5": "musica", "syncthing": "equipo", "listmonk": "campanas", "deeptutor": "estudiar",
    }.items():
        assert goal in repos[rid]["goals"]

    browser, local, offline = set(), set(), set()
    for rid, item in repos.items():
        start, access = item["getting_started"], item["access"]
        if start.get("browser_note"):
            browser.add(rid)
            assert start["browser_url"].startswith("https://")
            assert start["browser_source"] in access["sources"]
            date.fromisoformat(start["browser_checked_at"])
            trial = start["browser_first_try"]
            assert trial["action"] and trial["success"] and trial["execution"] == "proposed_not_executed"
        if requirements := start.get("local_requirements"):
            local.add(rid)
            assert requirements["source"] in access["sources"] and requirements["note"]
            date.fromisoformat(requirements["checked_at"])
        if offline_verified(item):
            offline.add(rid)
            proof = access["offline"]
            assert proof["source"] in access["sources"] and proof["scope"]
            assert proof["verification"] == "documentation"
            date.fromisoformat(proof["checked_at"])
    assert {"whisper-cpp", "activepieces", "slidev", "streamlit", "duckdb", "langfuse", "sim"} <= browser
    assert {"jan", "anything-llm", "faster-whisper", "whisper-cpp", "ollama", "comfyui"} <= local
    assert {"jan", "buzz"} <= offline

    script = r"""
const assert = require('node:assert/strict'), g = require(process.argv[1]);
const catalog = JSON.parse(require('fs').readFileSync(0,'utf8'));
const browser = {experience:'beginner',os:'browser'};
const local = {experience:'beginner',os:'windows',mode:'local',gpu:'no',ram:'small'};
const topics = catalog.discovery.areas.flatMap(a=>a.topics).filter(t=>!t.reference_only);
const selectors = [...catalog.discovery.goals.map(t=>({goal:t.id})), ...topics.map(t=>({topic:t.id}))];
for (const select of selectors) {
  const web = g.recommend(catalog,{...browser,...select});
  for (const pick of web.picks) {
    const start=pick.item.getting_started;
    assert.ok(pick.useBrowser || start.audience==='reading',pick.item.id);
    if(start.browser_note) {
      const step = g.startSteps(pick,web.profile)[0];
      assert.equal(step.href,start.browser_url);
      assert.equal(step.text,start.browser_note);
      assert.deepEqual(g.firstTry(pick),start.browser_first_try);
    }
  }
  const cpu = g.recommend(catalog,{...local,...select});
  assert.ok(cpu.picks.every(p=>!p.useBrowser && !['heavy','hard'].includes(p.item.setup)));
}
for(const goal of ['automatizar','presentaciones','voz','datos','agentes','operar-modelos']){
  assert.ok(g.recommend(catalog,{...browser,goal}).picks.some(p=>p.useBrowser),goal);
}
for (const [project,sub] of [['Gestionar contraseñas','privacidad'],['Sincronizar archivos','archivos'],['Servir modelos','serving']]) {
  const {picks}=g.recommend(catalog,{project});
  assert.ok(picks.length&&picks.every(p=>p.item.sub===sub),project);
}
const audio=g.recommend(catalog,{project:'Transcribir audio a texto sin conexión'});
assert.deepEqual(audio.picks.map(p=>p.item.id),['buzz']);
assert.ok(audio.picks[0].warnings.includes(audio.picks[0].item.access.offline.scope));
const gpuOnly={id:'unit',setup:'easy',access:{api:'optional',hardware:'gpu',local_model:'supported'}};
const synthetic={repos:[gpuOnly],discovery:{goals:[{id:'task',starters:['unit']}]}};
assert.equal(g.recommend(synthetic,{...local,goal:'task'}).excluded.device,1);
gpuOnly.getting_started={local_requirements:{cpu_only_os:['windows'],cpu_only_min_ram_gb:16,note:'test'}};
assert.equal(g.recommend(synthetic,{...local,goal:'task'}).excluded.preparation,1);
assert.ok(g.recommend(synthetic,{...local,ram:'medium',goal:'task'}).picks[0].warnings.includes('test'));
"""
    result = subprocess.run(
        ["node", "-e", script, str(MODULE)], input=json.dumps(catalog),
        capture_output=True, text=True, encoding="utf-8", timeout=90,
    )
    assert result.returncode == 0, result.stderr
