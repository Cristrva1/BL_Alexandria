(function (root) {
  "use strict";
  const fold = value => String(value || "").toLowerCase().normalize("NFD").replace(/\p{M}/gu, "");
  const stop = new Set("quiero necesito para como hacer con de del la el los las mi mis un una unos unas y o en por me que puedo usar crear repo repos repositorio repositorios sirve sirva herramienta".split(" "));
  const groups = [
    ["voz", "tts", "narracion", "speech", "sintesis"],
    ["transcribir", "transcribe", "transcripcion", "whisper", "stt", "subtitulos", "transcription"],
    ["presentacion", "presentaciones", "powerpoint", "ppt", "slides", "diapositivas"],
    ["imagenes", "imagen", "image", "fotos", "restauracion"],
    ["video", "videos", "reels", "shorts", "montaje"],
    ["datos", "data", "analitica", "analytics"],
    ["dashboard", "dashboards", "tablero", "tableros", "bi"],
    ["investigar", "investigacion", "research", "fuentes"],
    ["automatizar", "automatizacion", "workflow", "workflows", "flujos"],
    ["local", "ollama"],
    ["programar", "coding", "codigo", "desarrollo"],
    ["finanzas", "financiero", "trading", "mercados", "bolsa"],
  ];
  function terms(query) {
    return fold(query).split(/[^a-z0-9.+-]+/).filter(term => term && !stop.has(term));
  }
  function alternatives(term) {
    const group = groups.find(items => items.includes(term));
    return group || [term];
  }
  const highSetup = item => ["heavy", "hard"].includes(item.setup);
  const offlineRequest = /\b(?:off[- ]?line|sin (?:conexion(?: a internet)?|internet|red))\b/;
  const asksOffline = query => offlineRequest.test(fold(query));
  const withoutOffline = query => fold(query).replace(new RegExp(offlineRequest, "g"), " ").trim();
  function connectivity(item) {
    const access = item.access || {}, evidence = access.offline;
    if (["required", "depends"].includes(access.api)) return "mixed";
    if (["not_required", "optional"].includes(access.api) && evidence?.status === "verified"
      && evidence.source && evidence.checked_at) return "verified";
    return "unknown";
  }
  const audioWords = "a en partir pasar voz habla texto audio sonido grabacion transcribir transcripcion narrar narracion convertir sintesis sintetizar stt tts speech to text".split(" ");
  function audioDirections(query) {
    const text = fold(query).replace(/[^a-z0-9]+/g, " ");
    const directions = [];
    if (/\b(?:transcri(?:bir|bo|be|pcion(?:es)?|ba|ban)|stt|asr|speech to text|(?:voz|audio|habla|grabacion|sonido) (?:a|en) texto|texto a partir de (?:voz|audio))\b/.test(text)) directions.push("stt");
    if (/\b(?:tts|text to speech|texto (?:a|en) (?:voz|audio|habla|narracion)|(?:voz|audio|habla) a partir de texto|sintesis de voz|sintetizar voz|narrar|narracion)\b/.test(text)) directions.push("tts");
    return directions;
  }
  const matchesAudio = (item, directions) => !directions.length || directions.some(
    direction => item.sub ? item.sub === direction : item.tags?.includes(direction)
  );
  function search(repos, categories, goals, params) {
    const q = fold(params.get("q") || "").trim();
    const setup=q.match(/\b(?:configurar|configuracion|configura|preparar|setup|optimizar)\s+(?:de\s+)?(claude code|codex|antigravity)\b/);
    const setupArea=setup ? `configurar-${setup[1].replace(/\s+/g,"-")}` : "";
    const implicitRoutes=[];
    const offline=asksOffline(q), directions=audioDirections(q);
    let task=withoutOffline(q);
    if(/\bsin\s+(?:una?\s+)?(?:api|clave)/.test(task)) { implicitRoutes.push("no_api");task=task.replace(/\bsin\s+(?:una?\s+)?(?:api|clave)(?:\s+de\s+ia)?/g,""); }
    if(/\bmodelo[s]?\s+local(?:es)?\b/.test(task)) { implicitRoutes.push("local_model");task=task.replace(/\bmodelo[s]?\s+local(?:es)?\b/g,""); }
    if(/\b(?:con|suscripcion(?: de)?)\s+(?:mi\s+)?codex\b/.test(task)) { implicitRoutes.push("codex");task=task.replace(/\b(?:con|suscripcion(?: de)?)\s+(?:mi\s+)?codex\b/g,""); }
    if(/\b(?:con|suscripcion(?: de)?)\s+(?:mi\s+)?claude(?: code)?\b/.test(task)) { implicitRoutes.push("claude");task=task.replace(/\b(?:con|suscripcion(?: de)?)\s+(?:mi\s+)?claude(?: code)?\b/g,""); }
    if(/\b(?:con|suscripcion(?: de)?)\s+(?:mi\s+)?antigravity\b/.test(task)) { implicitRoutes.push("antigravity");task=task.replace(/\b(?:con|suscripcion(?: de)?)\s+(?:mi\s+)?antigravity\b/g,""); }
    const tokens = terms(task).filter(term => !directions.length || !audioWords.includes(term));
    const goal = goals.find(item => item.id === params.get("goal"));
    const cats = Object.fromEntries(categories.map(cat => [cat.num, cat]));
    const selected = repos.filter(item => {
      if (offline && connectivity(item) !== "verified") return false;
      if (!matchesAudio(item, directions)) return false;
      if (setupArea && !(item.areas || []).includes(setupArea)) return false;
      if (params.get("area") && !(item.areas || []).includes(params.get("area"))) return false;
      if (params.get("topic") && !(item.topics || []).includes(params.get("topic"))) return false;
      if (params.get("cat") && String(item.cat) !== params.get("cat")) return false;
      if (params.get("sub") && item.sub !== params.get("sub")) return false;
      if (params.get("route") && !(item.routes || []).includes(params.get("route"))) return false;
      if (implicitRoutes.some(route=>!(item.routes||[]).includes(route))) return false;
      if (goal && !(item.goals || []).includes(goal.id) && !goal.starters.includes(item.id)) return false;
      for (const field of ["role", "exec", "setup"]) if (params.get(field) && item[field] !== params.get(field)) return false;
      if (params.get("complejidad") && String((item.complejidad || {}).nivel || "") !== params.get("complejidad")) return false;
      if (params.get("mcp") === "1" && !item.mcp) return false;
      if (params.get("status") === "active" && item.status) return false;
      if (params.get("status") && params.get("status") !== "active" && item.status !== params.get("status")) return false;
      if (params.get("prov") && !item.prov.includes(params.get("prov"))) return false;
      const clientSupport = ["native","host","connector","project_integration"];
      const supported = [clientSupport.includes(item.access?.claude_code) ? "claude code" : "", clientSupport.includes(item.access?.codex) ? "codex" : "",clientSupport.includes(item.access?.antigravity) ? "antigravity" : ""];
      const hay = fold([item.name, item.id, item.one, item.lead, item.desc, item.choose_if, item.stack, item.first_try?.action, ...(item.practical_examples||[]).map(example=>example.scenario),item.que_es, item.que_hace, item.como_lo_hace, ...(item.combina_con||[]).map(combo=>combo.motivo), item.discovery_text, cats[item.cat]?.title, ...(item.tags || []), ...supported].join(" "));
      return tokens.every(term => alternatives(term).some(alias => hay.includes(alias)));
    });
    const score = item => (fold(item.id) === q || fold(item.name) === q ? 1000 : 0)
      + (q && fold(item.name).includes(q) ? 300 : 0)
      + tokens.filter(term => alternatives(term).some(alias=>fold(item.name+" "+item.one).includes(alias))).length * 35
      + (goal && goal.starters.includes(item.id) ? 100 - goal.starters.indexOf(item.id) : 0)
      + (item.pick ? 5 : 0) - (item.status ? 10 : 0);
    const sort = params.get("sort") || "relevance";
    return selected.sort((a, b) => {
      if (sort === "new") return String(b.added_at || "").localeCompare(String(a.added_at || "")) || a.name.localeCompare(b.name);
      if (sort === "name") return a.name.localeCompare(b.name);
      if (sort === "stars") return (b.stars || 0) - (a.stars || 0) || a.name.localeCompare(b.name);
      return score(b) - score(a) || a.name.localeCompare(b.name);
    });
  }
  function guided(repos, categories, goals, params) {
    const goal = goals.find(item => item.id === params.get("goal"));
    if (!goal) return [];
    const query = new URLSearchParams({goal:goal.id,status:"active"});
    if (params.get("route")) query.set("route",params.get("route"));
    if (params.get("q")) query.set("q", params.get("q"));
    const eligible = new Set(goal.guided || goal.starters);
    const candidates = search(repos,categories,goals,query).filter(item=>eligible.has(item.id));
    const readiness = {ready_app:50,agent:35,reading:30,setup:10,developer:0};
    const score = item => (readiness[item.getting_started?.audience] || 0)
      + (goal.starters.includes(item.id) ? 35-goal.starters.indexOf(item.id) : 0)
      + (item.setup === "easy" ? 10 : highSetup(item) ? -15 : 0);
    return candidates.sort((a,b)=>score(b)-score(a) || a.name.localeCompare(b.name)).slice(0,3);
  }
  const api = { fold, terms, search, guided, highSetup, asksOffline, withoutOffline, connectivity, audioDirections, matchesAudio };
  if (typeof module === "object" && module.exports) module.exports = api;
  else root.AlexandriaSearch = api;
})(typeof globalThis !== "undefined" ? globalThis : this);
