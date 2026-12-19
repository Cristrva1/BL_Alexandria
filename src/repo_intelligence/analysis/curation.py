from __future__ import annotations

"""
Curation / enrichment logic for making repo additions integral and complete.

When a new repo is discovered:
- analyze step uses runners (repomix, markitdown...) to produce artifacts in data/packed and data/extracted.
- enrich/draft step builds a rich profile and proposes full compact + detalle entries.

Heuristics + extracted content are used to fill:
- cat, role, exec, setup, tags, one, alt
- desc, stack, choose_if, avoid_if, combines, etc.

This makes "add repo -> full technical + theoretical ficha" automatic and high quality.
"""

import json
import re
from datetime import datetime, timezone
from pathlib import Path, PureWindowsPath
from typing import Any

from repo_intelligence.git.status import shareable_remote
from repo_intelligence.core.io import catalog_update, read_json, read_yaml, replace_bytes, write_catalog_batch
from repo_intelligence.core.paths import ProjectPaths
from repo_intelligence.extract.manifests import detect_manifests, has_docker, infer_primary_language
from repo_intelligence.extract.readme import (
    clip_sentence,
    extract_features,
    extract_install_hints,
    extract_intro_and_desc,
    guess_tech_stack,
    read_readme_text,
    summarize_readme,
)
from repo_intelligence.tools import gitnexus_runner, markitdown_runner, repomix_runner
from repo_intelligence.tools.process import Limits, Outcome

# Strong keyword signals for category inference (extend as library grows)
CATEGORY_KEYWORDS: dict[int, list[str]] = {
    1: ["whatsapp", "evolution", "n8n", "chatwoot", "crm", "automation", "email", "notif", "mautic", "listmonk", "novu", "huginn", "activepieces"],
    2: ["skill", "prompt", "prompts", "awesome-agent", "karpathy", "context", "humanizer", "stop-slop", "marketingskills", "taste-skill", "ui-ux", "prompt-master", "arcads", "t3code", "superpowers"],
    3: ["agent", "framework", "orchestrat", "crew", "langchain", "langgraph", "dify", "flowise", "autogen", "ag2", "openhands", "deer", "gpt-researcher", "nemo-agent", "deepagent", "openclaw", "nemoclaw", "open-swe", "computer-use", "agent-protocol", "agent-reach", "mercury-agent", "loop-engineering", "deeptutor"],
    4: ["scrape", "crawl", "firecrawl", "crawl4ai", "playwright", "browser", "instaloader", "snscrape", "scrapy", "llm-scraper", "scrapegraph", "research", "archive"],
    5: ["mcp", "server", "public-apis", "connect", "neo4j", "context7", "davinci-resolve-mcp", "langchain-mcp"],
    6: ["mem0", "memory", "langfuse", "litellm", "observab", "loguru", "headroom", "sandbox", "agentmemory", "mempalace", "engram"],
    7: ["codegraph", "gitnexus", "graph", "repomix", "deepseek", "nanogpt", "how-to-train", "cosmos", "data-science", "awesome-bigdata", "openai-python", "llmc", "swe-bench", "timesfm"],
    8: ["notebook", "odysseus", "ecc", "open-notebook", "workspace", "local-ai", "hermes-desktop"],
    9: ["design", "ui", "frontend", "tailwind", "heroui", "shadcn", "penpot", "plasmic", "open-design", "gsap", "motion", "three", "magicui", "impeccable", "react-three"],
    10: ["analytics", "posthog", "metabase", "dash", "echarts", "uplot", "streamlit", "dataviz"],
    11: ["comfy", "stable-diffusion", "fooocus", "invoke", "diffusers", "controlnet", "gfpgan", "esrgan", "liveportrait", "deep-live", "face", "flux", "generative", "image", "vision", "ocr"],
    12: ["whisper", "tts", "supertonic", "voxcpm", "moviepy", "remotion", "lossless", "opencut", "openscreen", "video", "audio", "voice", "hyperframes", "videofy", "wan2gp", "wan"],
    13: ["markitdown", "ppt", "pdf", "reveal", "document", "present", "pdfding", "pdf-inspector"],
}

ROLE_HINTS = {
    "platform": ["server", "full", "self-host", "docker-compose", "web app", "dashboard"],
    "runtime": ["engine", "runner", "core", "framework"],
    "library": ["sdk", "client", "python package", "lib", "npm package"],
    "skill": ["skill", "prompt pack", "template", "cheatsheet"],
    "directory": ["awesome", "list of", "curated", "collection"],
    "app": ["app", "desktop", "cli tool", "ui tool"],
}

EXEC_HINTS = {
    "local": ["local", "self host", "run locally", "uv run", "python -m"],
    "cloud": ["api", "hosted", "saas", "openai", "anthropic"],
    "hybrid": ["hybrid", "local or", "docker or api"],
}

SETUP_HINTS = {
    "easy": ["pip install", "npm i", "one command", "uv add"],
    "medium": ["docker", "config", "env", "compose"],
    "heavy": ["gpu", "large model", "whisper", "comfy", "training", "graphrag"],
}


def _norm(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def _load_existing_indices(project_root: Path) -> tuple[dict[str, Any], dict[str, Any]]:
    compact = read_json(project_root / "INDICE_IA.json", {})
    detalle = read_json(project_root / "INDICE_IA.detalle.json", {})
    return compact, detalle


def resolve_enrich_targets(
    registry_ids: list[str],
    curated_ids: set[str],
    only_new: bool,
    ids: list[str] | None,
) -> list[str]:
    if ids:
        wanted = [i for i in ids if i in registry_ids]
        return wanted
    if only_new:
        return [i for i in registry_ids if i not in curated_ids]
    return list(registry_ids)


def get_new_repo_ids(project_root: Path | str) -> list[str]:
    """Return ids present in the configured registry but missing from INDICE."""
    paths = ProjectPaths.for_root(project_root)
    registry = read_yaml(paths.registry_file, {"repos": []})
    compact = read_json(paths.project_root / "INDICE_IA.json", {})
    curated = {r["id"] for r in compact.get("repos", [])}
    all_ids = [r.get("id") or _norm(r.get("name", "")) for r in registry.get("repos", [])]
    all_ids = [iid for iid in all_ids if iid]
    return resolve_enrich_targets(all_ids, curated, only_new=True, ids=None)


def ensure_analyzed(paths: ProjectPaths, repo_id: str, repo_path: Path, force: bool = False) -> dict[str, Any]:
    """Run heavy analysis tools for a repo. Returns paths to artifacts. Graceful on missing tools."""
    limits = Limits.load()
    packed_dir = paths.packed_dir
    extracted_dir = paths.extracted_dir
    packed_dir.mkdir(parents=True, exist_ok=True)
    extracted_dir.mkdir(parents=True, exist_ok=True)

    validate_local_id(repo_id)
    packed_file = packed_dir / f"{repo_id}.xml"
    extracted_readme = extracted_dir / repo_id / "readme.md"
    extracted_readme.parent.mkdir(parents=True, exist_ok=True)

    results: dict[str, Any] = {
        "packed": str(packed_file),
        "readme_extracted": str(extracted_readme),
        "ran": [],
        "light_only": False,
    }

    from shutil import which
    from repo_intelligence.extract.readme import find_readme

    def run(tool, invoke):
        status = Outcome.MISSING
        if which(tool):
            results["ran"].append(tool)
            try:
                status = Outcome(invoke())
            except OSError:
                status = Outcome.FAILED
        results[tool + "_code"] = int(status)
        results[tool + "_status"] = status.name.lower()
        if status != Outcome.OK:
            results["light_only"] = True
        return status

    if force or not packed_file.is_file() or not 200 <= packed_file.stat().st_size <= limits.max_bytes:
        run("repomix", lambda: repomix_runner.pack_repo(repo_path, packed_file))
    else:
        results["repomix_status"] = "cached"

    readme = find_readme(repo_path)
    if readme:
        status = run("markitdown", lambda: markitdown_runner.convert_to_markdown(readme, extracted_readme))
        if status == Outcome.OK:
            readme = extracted_readme
    run("gitnexus", lambda: gitnexus_runner.analyze_repo(repo_path))
    results["readme_source"] = str(readme) if readme else None
    return results


def _clean_text(t: str) -> str:
    t = re.sub(r"<[^>]+>", " ", t or "")
    t = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", t)
    t = re.sub(r"```.*?```", " ", t, flags=re.S)
    t = re.sub(r"\s+", " ", t).strip()
    return t[:600]

def build_profile(repo_record: dict[str, Any], paths: ProjectPaths, *,
                  analysis: dict[str, Any] | None = None) -> dict[str, Any]:
    """Aggregate all available signals into a rich profile for drafting."""
    rid = repo_record.get("id") or _norm(repo_record.get("name", ""))
    repo_path = Path(repo_record.get("path", ""))

    readme_path = Path(repo_record["readme"]) if repo_record.get("readme") else None
    if readme_path and readme_path.resolve().parent != repo_path.resolve():
        readme_path = None
    manifests = repo_record.get("manifests", []) or [str(p.relative_to(repo_path)) for p in detect_manifests(repo_path)]

    # Un archivo anterior se conserva para recuperación, pero no acredita esta ejecución.
    extracted_readme = paths.extracted_dir / rid / "readme.md"
    if analysis is not None:
        readme_path = Path(analysis["readme_source"]) if analysis.get("readme_source") else None
    if (analysis and analysis.get("markitdown_status") == "ok" and readme_path == extracted_readme
            and extracted_readme.is_file() and extracted_readme.stat().st_size <= Limits.load().max_bytes):
        try:
            raw_readme = extracted_readme.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            raw_readme = read_readme_text(readme_path)
    else:
        raw_readme = read_readme_text(readme_path)
    intro = extract_intro_and_desc(raw_readme)
    features = extract_features(raw_readme)
    stack = guess_tech_stack(raw_readme, manifests)
    stack_lang = infer_primary_language(manifests)
    if stack_lang and stack_lang not in stack:
        stack.insert(0, stack_lang)
    if has_docker(manifests) and "docker" not in stack:
        stack.append("docker")

    install_hints = extract_install_hints(raw_readme)
    one = summarize_readme(raw_readme, max_chars=220) or _clean_text(intro.get("desc", ""))[:220]

    # Try to enrich with packed content if present
    packed = paths.packed_dir / f"{rid}.xml"
    packed_snippet = ""
    if packed.exists():
        try:
            with packed.open(encoding="utf-8", errors="ignore") as source:
                packed_snippet = source.read(6000)
        except Exception:
            pass

    # Basic remote url
    remotes = [remote for remote in repo_record.get("remotes", []) if shareable_remote(remote)]
    repo_url = next((r for r in remotes if "github.com" in r), remotes[0] if remotes else "")

    return {
        "id": rid,
        "name": repo_record.get("name", rid),
        "path": str(repo_path),
        "repo_url": repo_url,
        "manifests": manifests,
        "intro": intro,
        "features": features,
        "stack": stack,
        "one": one,
        "install_hints": install_hints,
        "packed_snippet": packed_snippet,
        "raw_readme_head": raw_readme[:1500] if raw_readme else "",
    }


def infer_category(profile: dict[str, Any]) -> int | None:
    text = " ".join([
        profile.get("id", ""),
        profile.get("name", ""),
        profile.get("one", ""),
        profile.get("intro", {}).get("desc", ""),
        " ".join(profile.get("features", [])),
        " ".join(profile.get("stack", [])),
        profile.get("raw_readme_head", "")[:2000],
    ]).lower()

    scores: dict[int, int] = {}
    for cat, kws in CATEGORY_KEYWORDS.items():
        score = sum(1 for kw in kws if kw in text)
        if score > 0:
            scores[cat] = score
    if not scores:
        return None
    # prefer highest, tie-break lower numbers (more common cats first)
    return max(scores.items(), key=lambda x: (x[1], -x[0]))[0]


def infer_role_exec_setup(profile: dict[str, Any]) -> tuple[str, str, str]:
    text = " ".join([
        profile.get("id", ""), profile.get("name", ""), profile.get("one", ""),
        " ".join(profile.get("features", [])),
        profile.get("raw_readme_head", "")[:1500]
    ]).lower()
    stack = " ".join(profile.get("stack", [])).lower()
    manifests = " ".join(profile.get("manifests", "")).lower()

    role = "library"
    for r, hints in ROLE_HINTS.items():
        if any(h in text or h in stack for h in hints):
            role = r
            break
    if "awesome" in profile.get("id", "") or "list" in text:
        role = "directory"
    if any(k in text for k in ["skill", "prompt"]):
        role = "skill"

    exec_ = "local"
    for e, hints in EXEC_HINTS.items():
        if any(h in text for h in hints):
            exec_ = e
    if "api" in text or "hosted" in text:
        exec_ = "cloud" if exec_ == "local" else "hybrid"

    setup = "medium"
    for s, hints in SETUP_HINTS.items():
        if any(h in text or h in stack for h in hints):
            setup = s
    if "docker" in manifests or "docker" in stack:
        setup = "medium" if setup == "easy" else setup
    if profile.get("id") in {"repomix", "gitnexus", "markitdown"}:
        setup = "easy"

    return role, exec_, setup


def infer_tags(profile: dict[str, Any], cat: int | None) -> list[str]:
    tags: set[str] = set()
    text = (profile.get("one", "") + " " + " ".join(profile.get("stack", []))).lower()
    idn = profile.get("id", "").lower()

    base = ["automation"] if cat in (1, 3) else []
    if "mcp" in idn or "mcp" in text:
        tags.add("mcp")
    if any(x in text for x in ["agent", "orchestr"]):
        tags.add("agents")
    if any(x in text for x in ["image", "diffusion", "stable", "flux"]):
        tags.add("vision")
    if any(x in text for x in ["audio", "voice", "tts", "whisper", "video"]):
        tags.add("multimedia")
    if "scrap" in idn or "crawl" in text:
        tags.add("scraping")
    if "ui" in idn or "design" in text or "frontend" in text:
        tags.add("frontend")
    if "skill" in idn or "prompt" in text:
        tags.add("skills")
    tags.update(base)
    # from stack
    for s in profile.get("stack", []):
        tags.add(s.lower().replace("/", "-"))
    return sorted(list(tags))[:8]


def build_draft_entries(profile: dict[str, Any], existing_compact: dict[str, Any], existing_det: dict[str, Any]) -> tuple[dict[str, Any], dict[str, Any]]:
    """Produce compact + detalle dicts ready for merge into INDICE files."""
    rid = profile["id"]
    cat = infer_category(profile) or 0
    role, exec_, setup = infer_role_exec_setup(profile)
    tags = infer_tags(profile, cat)
    one = clip_sentence(profile.get("one", "") or "", 220)
    desc = clip_sentence(_clean_text(profile.get("intro", {}).get("desc", one) or one), 420)
    stack_str = ", ".join(profile.get("stack", [])) or "See repo"

    # Simple combines: look at existing that share tags or cat (very rough)
    combines: list[str] = []
    for other_id, other in existing_det.items():
        if other_id == rid:
            continue
        ocat = other.get("cat")
        if ocat == cat and len(combines) < 3:
            combines.append(other_id)

    # choose/avoid templates (sanitized)
    raw_choose = profile.get("intro", {}).get("title", "") or profile.get("one", "") or "necesitas las capacidades que ofrece este repo"
    # strip obvious markdown/html
    clean = re.sub(r"<[^>]+>|```|\[.*?\]\(.*?\)|^\s*#{1,6}\s*", "", raw_choose).strip()
    if len(clean) < 8:
        clean = profile.get("one", "")[:80] or "las capacidades descritas en el proyecto"
    choose_if = f"quieres {clean[:90].lower()}"
    avoid_if = "ya tienes una herramienta equivalente o no encaja con tu stack actual"

    if cat == 5:
        choose_if = "necesitas exponer herramientas o contexto a agentes vía MCP"
        avoid_if = "prefieres conexiones directas sin protocolo estándar"
    if cat in (11, 12):
        avoid_if = "el caso no requiere generación multimedia o ya usas alternativas dedicadas"

    compact = {
        "id": rid,
        "name": profile.get("name", rid),
        "cat": cat,
        "role": role,
        "exec": exec_,
        "setup": setup,
        "mcp": "mcp" in tags,
        "prov": [],
        "tags": tags,
        "one": one,
        "alt": [],
        "doc": f"human/fichas/{rid}.md",
    }

    detalle = {
        "name": profile.get("name", rid),
        "cat": cat,
        "desc": desc,
        "stack": stack_str,
        "choose_if": choose_if,
        "avoid_if": avoid_if,
        "combines_with": combines[:4],
        "alternatives": [],
        "repo": profile.get("repo_url", ""),
        "doc": f"human/fichas/{rid}.md",
    }

    # Add review marker
    compact["_auto"] = True
    detalle["_auto"] = True
    detalle["_generated_at"] = datetime.now(timezone.utc).isoformat()

    return compact, detalle


def validate_local_id(rid: str) -> None:
    if not isinstance(rid, str) or not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9._-]*", rid):
        raise ValueError("Identificador local no válido")


def save_draft(project_root: Path, rid: str, compact: dict, detalle: dict, profile: dict) -> Path:
    validate_local_id(rid)
    drafts_dir = project_root / "data" / "drafts"
    # El histórico contiene borradores versionados. Nunca sobrescribirlos con datos del clon.
    if (drafts_dir / f"{rid}.json").exists():
        drafts_dir /= ".local"
    if drafts_dir.resolve() != project_root.resolve() / drafts_dir.relative_to(project_root):
        raise ValueError("Directorio de borradores redirigido")
    drafts_dir.mkdir(parents=True, exist_ok=True)
    draft_path = drafts_dir / f"{rid}.json"
    portable_profile = {k: v for k, v in profile.items() if k not in {"path", "raw_readme_head", "packed_snippet"}}
    if "manifests" in portable_profile:
        portable_profile["manifests"] = [
            PureWindowsPath(manifest).name if PureWindowsPath(manifest).anchor else manifest
            for manifest in profile["manifests"]
        ]
    if "repo_url" in portable_profile and not shareable_remote(profile["repo_url"]):
        portable_profile["repo_url"] = ""
    if detalle.get("repo") and not shareable_remote(detalle["repo"]):
        detalle = {**detalle, "repo": ""}
    payload = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "profile": portable_profile,
        "compact": compact,
        "detalle": detalle,
    }
    if draft_path.is_symlink():
        raise ValueError("Borrador redirigido")
    replace_bytes(draft_path, (json.dumps(payload, ensure_ascii=False, indent=2) + "\n").encode())
    return draft_path


def merge_into_indices(project_root: Path, rid: str, compact: dict[str, Any], detalle: dict[str, Any]) -> bool:
    """Registra inferencias como borradores y conserva los valores ya revisados."""
    idx_path = project_root / "INDICE_IA.json"
    det_path = project_root / "INDICE_IA.detalle.json"

    with catalog_update(project_root):
        idx, det = _load_existing_indices(project_root)
        repos = idx.setdefault("repos", [])
        det_repos = det.setdefault("repos", {})
        position = next((i for i, record in enumerate(repos) if record.get("id") == rid), None)
        existing_compact = repos[position] if position is not None else {}
        existing_det = det_repos.get(rid, {})
        if compact.get("_auto") or (detalle.get("_auto") and not existing_compact):
            # Un clon no demuestra visibilidad pública. El contenido queda en el
            # borrador local, el índice solo registra el estado de revisión.
            if existing_compact or existing_det:
                return False
            retired = read_json(project_root / "data/retired.json", {}).get("repos", [])
            remote = (detalle.get("repo") or "").casefold().removesuffix(".git")
            for row in retired:
                name = (row.get("gh") or "").casefold()
                if row.get("id") == rid or (name and remote.endswith(("/" + name, ":" + name))):
                    return False
            category = compact.get("cat", 0)
            if category not in {c["num"] for c in idx.get("categories", [])}:
                return False
            compact = {"id": rid, "cat": category, "borrador": True}
            detalle = {"cat": category, "repo": "", "borrador": True}
        merged_compact = existing_compact.copy()
        merged_det = existing_det.copy()

        for field in ("name", "cat", "sub", "doc"):
            if field in existing_compact:
                merged_det.setdefault(field, existing_compact[field])
            if field in existing_det:
                merged_compact.setdefault(field, existing_det[field])
        if "combines_with" not in merged_det and existing_det.get("combina_con") is not None:
            merged_det["combines_with"] = [combo["id"] for combo in existing_det["combina_con"]]
        for target, draft in ((merged_compact, compact), (merged_det, detalle)):
            for field, value in draft.items():
                if not field.startswith("_"):
                    target.setdefault(field, value)
        merged_compact["id"] = rid
        if merged_compact == existing_compact and merged_det == existing_det:
            return False

        if position is None:
            repos.append(merged_compact)
            repos.sort(key=lambda record: (record.get("cat", 99), record.get("id", "")))
        else:
            repos[position] = merged_compact
        det_repos[rid] = merged_det
        write_catalog_batch(project_root, {idx_path: idx, det_path: det})
        return True


def run_enrich_for_new(
    project_root: Path,
    only_new: bool = True,
    auto_merge: bool = False,
    force_analyze: bool = False,
    ids: list[str] | None = None,
) -> dict[str, Any]:
    """High level entry: analyze + draft + optional merge for new repos."""
    paths = ProjectPaths.for_root(project_root)
    project_root = paths.project_root
    registry = read_yaml(paths.registry_file, {"repos": []})
    records = {r["id"]: r for r in registry.get("repos", [])}
    if len(records) != len(registry.get("repos", [])):
        raise ValueError("Identificadores duplicados en el registro")

    compact_idx, det_idx = _load_existing_indices(project_root)
    curated_ids = {r["id"] for r in compact_idx.get("repos", [])}
    targets = resolve_enrich_targets(list(records.keys()), curated_ids, only_new, ids)

    results = {"analyzed": [], "drafted": [], "merged": []}

    for rid in targets:
        rec = records.get(rid)
        if not rec:
            continue
        repo_path = Path(rec["path"])

        # 1. analyze (heavy)
        analysis = ensure_analyzed(paths, rid, repo_path, force=force_analyze)
        results["analyzed"].append(rid)

        # 2. profile
        profile = build_profile(rec, paths, analysis=analysis)

        # 3. draft
        c_entry, d_entry = build_draft_entries(profile, compact_idx, det_idx.get("repos", {}))
        draft_path = save_draft(project_root, rid, c_entry, d_entry, profile)
        results["drafted"].append({"id": rid, "draft": str(draft_path)})

        # 4. Registrar solo el marcador editorial si la entrada es nueva.
        if auto_merge and merge_into_indices(project_root, rid, c_entry, d_entry):
            results["merged"].append(rid)

    return results
