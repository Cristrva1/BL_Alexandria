from __future__ import annotations

import shutil
from functools import wraps
from datetime import datetime, timezone
from pathlib import Path
from typing import Annotated

import typer
from rich.console import Console
from rich.table import Table

from repo_intelligence.analysis.decisions import INITIAL_DECISIONS
from repo_intelligence.analysis.recommend import recommend
from repo_intelligence.analysis.reports import (
    build_conflicts,
    build_daily_report,
    build_score_report,
    render_decision,
)
from repo_intelligence.core.io import RecoveryRequired, catalog_update, read_json, read_yaml, write_json, write_yaml
from repo_intelligence.core.paths import ProjectPaths
from repo_intelligence.git.discover import discover_repos
from repo_intelligence.git.snapshots import write_snapshot
from repo_intelligence.git.sync import safe_pull
from repo_intelligence.tools.process import Limits
from repo_intelligence.guides.render import render_all
from repo_intelligence.indexes.build_scan import build_scan_index
from repo_intelligence.menu.export import export_menu
from repo_intelligence.web.build import build_site, make_server

# New integral curation pipeline (submodule)
import repo_intelligence.analysis.curation as curation_mod

app = typer.Typer(help="Local intelligence for the BL_Alexandria repository library.")
guide_app = typer.Typer(help="Human guide commands.")
context_app = typer.Typer(help="Context pack commands.")
report_app = typer.Typer(help="Report commands.")
menu_app = typer.Typer(help="Portable AI menu commands.")
web_app = typer.Typer(help="Educational web catalog commands.")
llm_app = typer.Typer(help="Markdown para agentes de código (AGENTS.md / CLAUDE.md).")
app.add_typer(guide_app, name="guide")
app.add_typer(context_app, name="context")
app.add_typer(report_app, name="report")
app.add_typer(menu_app, name="menu")
app.add_typer(web_app, name="web")
app.add_typer(llm_app, name="llm")
console = Console()


def catalog_command(function):
    @wraps(function)
    def locked(*args, **kwargs):
        try:
            query = kwargs.get("simular") or (kwargs.get("sugerir_combos") and not kwargs.get("aplicar_combos"))
            with catalog_update(ProjectPaths.load().project_root, recover=not query):
                return function(*args, **kwargs)
        except RecoveryRequired as exc:
            raise typer.BadParameter(str(exc)) from exc
    return locked


@app.command()
def doctor(
    clones: Annotated[bool, typer.Option("--clones", help="Exigir la biblioteca de clones y Git.")] = False,
) -> None:
    """Check paths and external tools."""
    paths = ProjectPaths.load()
    table = Table(title="Repo Intelligence Doctor")
    table.add_column("Check")
    table.add_column("Status")
    table.add_column("Detail")

    table.add_row("project_root", "OK" if paths.project_root.exists() else "MISSING", str(paths.project_root))
    if clones:
        _validate_limits()
    ready = paths.repo_library.is_dir()
    table.add_row("repo_library", "OK" if ready else ("MISSING" if clones else "OPTIONAL"), str(paths.repo_library))
    for tool in ["git", "gh", "node", "npm", "pnpm", "uv", "docker", "repomix", "gitnexus", "markitdown"]:
        found = shutil.which(tool)
        table.add_row(tool, "OK" if found else ("MISSING" if tool == "git" and clones else "OPTIONAL"), found or "")
    console.print(table)
    if clones and (not ready or not shutil.which("git")):
        console.print("La exploración requiere Git y una carpeta de clones existente (REPO_LIBRARY_PATH).")
        raise typer.Exit(1)


def _validate_limits() -> None:
    try:
        Limits.load()
    except ValueError as exc:
        raise typer.BadParameter(str(exc)) from None


def _discover_clones(base: Path):
    _validate_limits()
    if not base.is_dir():
        raise typer.BadParameter("Falta la carpeta de clones. Define REPO_LIBRARY_PATH o usa discover --base.")
    try:
        return discover_repos(base)
    except ValueError as exc:
        raise typer.BadParameter(str(exc)) from exc


@app.command()
def discover(
    base: Annotated[Path | None, typer.Option(help="Override repo library path.")] = None,
) -> None:
    """Discover cloned repositories and rebuild the compact scan index."""
    paths = ProjectPaths.load()
    repo_base = base.expanduser().resolve() if base else paths.repo_library
    records = _discover_clones(repo_base)
    write_yaml(paths.registry_file, {"generated_at": _now(), "base": str(repo_base), "repos": [r.model_dump() for r in records]})
    build_scan_index(paths.project_root, paths.scan_index, records)
    console.print(f"Discovered {len(records)} repos")
    console.print(f"Wrote {paths.registry_file}")
    console.print(f"Wrote {paths.scan_index}")


@app.command()
def snapshot() -> None:
    """Write a Git snapshot for every discovered repository."""
    paths = ProjectPaths.load()
    records = _discover_clones(paths.repo_library)
    output = write_snapshot(paths.snapshots_dir, records)
    console.print(f"Wrote {output}")


@app.command()
def pull(safe: Annotated[bool, typer.Option("--safe", help="Skip dirty repos and use fast-forward only.")] = True) -> None:
    """Pull local repositories safely."""
    if not safe:
        raise typer.BadParameter("Only safe pulls are supported in V1.")
    paths = ProjectPaths.load()
    records = _discover_clones(paths.repo_library)
    table = Table(title="Safe pull")
    table.add_column("Repo")
    table.add_column("Result")
    table.add_column("Message")
    for record in records:
        result, message = safe_pull(Path(record.path))
        table.add_row(record.name, result, _first_line(message))
    console.print(table)


@app.command()
def scan(
    changed_only: Annotated[
        bool, typer.Option("--changed-only", help="Accepted for compatibility; V1 always rebuilds.")
    ] = False,
) -> None:
    """Rebuild the compact AI scan index."""
    paths = ProjectPaths.load()
    registry = read_yaml(paths.registry_file, {"repos": []})
    if not registry.get("repos"):
        records = _discover_clones(paths.repo_library)
    else:
        from repo_intelligence.core.models import RepoRecord

        records = [RepoRecord(**item) for item in registry["repos"]]
    output = build_scan_index(paths.project_root, paths.scan_index, records)
    suffix = " (changed-only flag accepted; V1 rebuilds compact scan)" if changed_only else ""
    console.print(f"Wrote {output}{suffix}")


@app.command("scan-score")
def scan_score() -> None:
    """Resumen del índice de escaneo con los pesos declarados en scoring_rules.yaml (antes `score`)."""
    paths = ProjectPaths.load()
    scan_data = read_json(paths.scan_index, {"repos": []})
    rules = read_yaml(paths.project_root / "config" / "scoring_rules.yaml", {})
    payload = build_score_report(scan_data, rules)
    payload["generated_at"] = _now()
    output = paths.project_root / "data" / "reports" / "score.json"
    write_json(output, payload)
    console.print(f"Wrote {output}")


def _quality_command(function):
    """Una consulta no debe finalizar por accidente una escritura interrumpida."""
    @wraps(function)
    def locked(*args, **kwargs):
        try:
            with catalog_update(ProjectPaths.load().project_root, recover=kwargs.get("mostrar") is None):
                return function(*args, **kwargs)
        except ValueError as error:
            raise typer.BadParameter(str(error)) from error
    return locked


@app.command("score")
@_quality_command
def score_command(
    refrescar: Annotated[bool, typer.Option("--refrescar", help="Vuelve a pedir todas las métricas aunque la caché esté vigente.")] = False,
    sin_red: Annotated[bool, typer.Option("--sin-red", help="Solo puntúa con la caché de data/metricas/cache (no llama a ninguna API).")] = False,
    ids: Annotated[list[str] | None, typer.Option("--id", help="Limita la obtención de métricas a estos ids (la puntuación se recalcula para todos).")] = None,
    solo_ids: Annotated[bool, typer.Option("--solo-ids", help="Publica solo los ids indicados y usa toda la caché válida para compararlos.")] = False,
    mostrar: Annotated[str | None, typer.Option("--mostrar", help="Calcula un desglose con la caché, sin red ni escritura.")] = None,
) -> None:
    """Métricas públicas + rúbrica de calidad (0-100) para cada repo del catálogo.

    Fuentes: GitHub, Codeberg, Hugging Face, pypistats, npm, Docker Hub y OpenSSF Scorecard.
    Caché en data/metricas/cache/<id>.json; resultado en data/metricas/puntuaciones.json,
    `puntuacion` en INDICE_IA.json y `calidad` en INDICE_IA.detalle.json. No instala nada.
    """
    import json as _json

    from repo_intelligence.quality import metrics as metrics_mod
    from repo_intelligence.quality import score as score_mod
    from repo_intelligence.quality.projections import read_pair

    root = ProjectPaths.load().project_root
    config = score_mod.load_config(root)
    compact, detail_doc = read_pair(root)
    detail = detail_doc["repos"]
    targets = metrics_mod.catalog_targets(compact, detail)
    selected = set(ids or [])
    chosen = [t for t in targets if not selected or t["id"] in selected]
    if solo_ids and not selected:
        raise typer.BadParameter("--solo-ids requiere al menos un --id.")
    required = selected | ({mostrar} if mostrar is not None else set())
    available = {t["id"] for t in targets}
    if unknown := required - available:
        raise typer.BadParameter(f"Ids sin fuente de métricas: {', '.join(sorted(unknown))}")
    metrics = {t["id"]: m for t in targets if (m := metrics_mod.load_target_cache(root, t))}
    saved: set[str] = set()
    if mostrar is None and not sin_red:
        metrics.update(metrics_mod.collect(root, chosen, config=config, refresh=refrescar or bool(selected),
                                           log=console.print, on_saved=saved.add))
    valid = {rid for rid, capture in metrics.items() if not capture.get("error")}
    missing = available - valid
    now = datetime.fromisoformat(_now())
    if mostrar is None:
        retained = valid - saved
        max_days = int(config.get("cache_dias", 25))
        fresh = sum(metrics_mod.is_fresh(metrics[rid], max_days, now) for rid in retained)
        stale = len(retained) - fresh
        typer.echo(f"Capturas del catálogo ({len(available)}): actualizadas {len(saved)}, conservadas vigentes {fresh}, "
                   f"conservadas antiguas {stale} (≥ {max_days} días), sin captura válida {len(missing)}.")
    if missing:
        typer.echo(f"Sin métricas ({len(missing)}): {', '.join(sorted(missing))}", err=True)
        if invalid := required & missing:
            raise typer.BadParameter(f"Ids sin captura válida: {', '.join(sorted(invalid))}")
    today = now.date().isoformat()
    membership = score_mod.load_groups(root)
    scores = score_mod.score_all(metrics, compact, detail, config, membership, today=today)
    if mostrar is not None:
        console.print_json(_json.dumps(scores[mostrar], ensure_ascii=False))
        return
    if solo_ids:
        scores = {rid: scores[rid] for rid in selected}
    out, n = score_mod.publish_scores(root, scores, config, today, reconcile_all=not solo_ids)
    console.print(f"Puntuados {n} repos. Escrito {out}")


@app.command("candidatos-retiro")
def candidatos_retiro_command(
    umbral: Annotated[float, typer.Option("--umbral", help="Puntuación por debajo de la cual un repo puede ser candidato.")] = 45.0,
    fecha: Annotated[str | None, typer.Option("--fecha", help="Fecha del informe (AAAA-MM-DD); por defecto, hoy.")] = None,
    root: Annotated[Path, typer.Option("--root", help="Raíz de la biblioteca.")] = Path("."),
) -> None:
    """Informe de candidatos a retiro (puntuación baja + sin actividad + sin caso único). No retira nada."""
    from repo_intelligence.quality import retirement

    data = retirement.evaluate(root, threshold=umbral, today=fecha)
    paths = retirement.write_report(root, data)
    console.print(f"{len(data['candidatos'])} candidatos de {data['evaluados']} repos; {len(data['cerca'])} cumplen dos de tres; "
                  f"{len(data['sin_datos'])} sin datos.")
    for e in data["candidatos"]:
        console.print(f"  {e['id']} ({e.get('estado')}): {e['puntuacion']:.0f}/100, {e['commits_365d']} commits en 365 días, "
                      f"alternativa {e['grupo']['recomendado']}")
    console.print("Escrito: " + ", ".join(str(p) for p in paths) + ". data/retired.json no se modifica.")


@app.command("grupos")
@catalog_command
def grupos_command(
    proponer: Annotated[bool, typer.Option("--proponer", help="Muestra grupos que la similitud propone y que no están curados.")] = False,
) -> None:
    """Grupos de similares: ranking por puntuación, recomendado y alternativas (curation/grupos.yaml → data/grupos.json)."""
    import json as _json

    from repo_intelligence.quality import similar as similar_mod

    root = ProjectPaths.load().project_root
    compact = _json.loads((root / "INDICE_IA.json").read_text(encoding="utf8"))
    curated = similar_mod.load_curated(root)
    errors = similar_mod.validate_curated(curated, compact)
    if errors:
        for e in errors:
            console.print(f"[red]{e}[/red]")
        raise typer.Exit(1)
    groups = similar_mod.rebuild(root, _now()[:10])
    console.print(f"{len(groups)} grupos, {sum(len(g['miembros']) for g in groups)} repos. Escrito data/grupos.json")
    if proponer:
        detail = _json.loads((root / "INDICE_IA.detalle.json").read_text(encoding="utf8"))["repos"]
        model = similar_mod.SimilarityModel(compact, detail)
        grouped = {m for g in groups for m in g["miembros"]} | set(curated.get("sin_grupo") or [])
        for g in similar_mod.propose_groups(model):
            fresh = [m for m in g if m not in grouped]
            if fresh:
                console.print(f"Propuesta: {', '.join(g)}  (sin grupo: {', '.join(fresh)})")


@app.command("complejidad")
@_quality_command
def complejidad_command(
    mostrar: Annotated[str | None, typer.Option("--mostrar", help="Muestra nivel y motivos de un id.")] = None,
) -> None:
    """Nivel de complejidad 1-4 (Básico, Intermedio, Avanzado, Experto) con motivos; correcciones en curation/complejidad.yaml."""
    import json as _json

    from repo_intelligence.quality import complexity as cx

    root = ProjectPaths.load().project_root
    if mostrar is not None:
        from repo_intelligence.core.catalog import is_public_repo
        from repo_intelligence.quality.projections import read_pair

        compact, detail = read_pair(root)
        entry = next((r for r in compact["repos"] if r["id"] == mostrar and is_public_repo(r)), None)
        if not entry or mostrar not in detail["repos"]:
            raise typer.BadParameter(f"Id sin ficha pública: {mostrar}")
        level = cx.resolve(mostrar, entry, detail["repos"][mostrar], cx.load_overrides(root))
        console.print_json(_json.dumps(level, ensure_ascii=False))
        return
    dist = cx.apply_all(root)
    console.print("Complejidad: " + " · ".join(f"{n} {cx.NAMES[n]}: {dist.get(n, 0)}" for n in (1, 2, 3, 4)))


@app.command()
def conflicts() -> None:
    """Write functional-overlap conflicts derived from compact alt pairs."""
    paths = ProjectPaths.load()
    compact = read_json(paths.project_root / "INDICE_IA.json", {})
    payload = build_conflicts(compact.get("repos") or [])
    payload["generated_at"] = _now()
    output = paths.project_root / "ai_index" / "CONFLICTS.json"
    write_json(output, payload)
    console.print(f"Wrote {output}")


@app.command()
def decide(project_type: Annotated[str, typer.Option("--project-type")] = "repo_library_management") -> None:
    """Write a compact decision file for a project type."""
    if project_type not in INITIAL_DECISIONS:
        raise typer.BadParameter(f"Tipo de proyecto desconocido: {project_type}")
    paths = ProjectPaths.load()
    output = paths.project_root / "data" / "decisions" / f"{project_type}.md"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(render_decision(project_type, INITIAL_DECISIONS), encoding="utf-8")
    console.print(f"Wrote {output}")


@app.command("recommend")
def recommend_project(
    project: Annotated[str, typer.Option("--project", "-p", help="Describe the project you want to build.")] = "",
    project_file: Annotated[Path | None, typer.Option("--project-file", help="Markdown/text file with a long project brief.")] = None,
    tool: Annotated[str, typer.Option("--tool", help="Tool hint: auto, codex, claude-code, claude, antigravity, grok-build, open-code.")] = "auto",
    max_repos: Annotated[int, typer.Option("--max-repos", min=1, help="Maximum repositories to recommend.")] = 5,
    route: Annotated[str, typer.Option("--route", help="Access: no_api, claude, codex, local_model, api, reference, review.")] = "",
) -> None:
    """Recommend repositories and install modes for a concrete project."""
    paths = ProjectPaths.load()
    project_text = _load_project_text(project, project_file)
    try:
        result = recommend(paths.project_root, project_text, max_repos=max_repos, build_tool=tool, access_route=route)
    except ValueError as exc:
        raise typer.BadParameter(str(exc), param_hint="--route") from exc
    if web_project := result.get("web_project"):
        console.print(f'[bold]{web_project["title"]}[/bold]')
        console.print(f'Empieza con {web_project["stack"]}. {web_project["when"]}')
        console.print(f'Primera prueba. {web_project["trial"]}')
    elif result["abstained"]:
        console.print("Sin recomendaciones para este proyecto con los criterios elegidos.")
    else:
        table = Table(title="Recommended Repositories")
        table.add_column("Repo")
        table.add_column("Score")
        table.add_column("Install")
        table.add_column("Reason")
        for repo in result["recommended_repos"]:
            reason = repo.get("expert_reason") or ", ".join(repo.get("reasons", []))
            table.add_row(repo["id"], str(repo["score"]), repo["install_mode"], _first_line(reason, 110))
        console.print(table)
    console.print(f"Wrote {paths.project_root / result['superguide_file']}")
    console.print(f"Updated {paths.project_root / result['latest_superguide_file']}")


@guide_app.command("build")
@catalog_command
def guide_build(
    changed_only: Annotated[
        bool, typer.Option("--changed-only", help="Accepted for compatibility; V1 always rebuilds.")
    ] = False,
) -> None:
    """Rebuild human guides, cards, comparisons, playbooks, and detail index."""
    paths = ProjectPaths.load()
    stats = render_all(paths.project_root)
    console.print(
        "Generated guides: "
        f"{stats['repos']} repos, {stats['categories']} categories, "
        f"{stats['cards']} cards, {stats['comparisons']} comparisons, "
        f"{stats['playbooks']} playbooks"
    )
    if changed_only:
        console.print("changed-only accepted; V1 regenerates deterministic guide outputs.")


@menu_app.command("export")
@catalog_command
def menu_export(
    output: Annotated[Path | None, typer.Option("--output", "-o", help="Output directory (default: menu_portable/ in project root).")] = None,
) -> None:
    """Export a portable, AI-optimized menu of all curated repos.

    Produces a self-contained folder (REPO_MENU.md + per-category detail files
    + JSON mirror) that you can copy into the root of a NEW project so an AI
    agent reads it and picks repos to install without visiting the web.
    """
    paths = ProjectPaths.load()
    out_dir = output or (paths.project_root / "menu_portable")
    stats = export_menu(paths.project_root, out_dir)
    console.print(
        f"Portable menu exported to {stats['output_dir']}: "
        f"{stats['repos']} repos, {stats['categories']} categories, "
        f"{stats['files']} files."
    )
    console.print("Copy that folder to your new project root and point your agent at REPO_MENU.md.")


@web_app.command("build")
@catalog_command
def web_build(
    output: Annotated[Path | None, typer.Option("--output", "-o", help="Output directory (default: web/).")] = None,
) -> None:
    """Build the educational catalog site from the curated indices."""
    paths = ProjectPaths.load()
    out_dir = output or (paths.project_root / "web")
    stats = build_site(paths.project_root, out_dir)
    console.print(
        f"Educational site written to {stats['output_dir']}: "
        f"{stats['repos']} repos, {stats['categories']} categories, {stats['recipes']} recipes."
    )
    console.print("Open web/index.html or run `repo-intelligence web serve`.")


@llm_app.command("export")
@catalog_command
def llm_export(
    output: Annotated[Path | None, typer.Option("--output", "-o", help="Carpeta de salida (por defecto: docs/llm/).")] = None,
) -> None:
    """Genera un Markdown por categoría y por subcategoría para agentes; divide los que superan ~25k tokens."""
    from repo_intelligence.llm.export import export_llm

    paths = ProjectPaths.load()
    stats = export_llm(paths.project_root, output or (paths.project_root / "docs" / "llm"))
    console.print(f"Markdown para agentes escrito en {stats['output_dir']}: {stats['files']} archivos.")
    for f in stats["largest"]:
        console.print(f"  {f['archivo']}: ~{f['tokens_estimados']} tokens ({f['caracteres']} caracteres)")


@web_app.command("serve")
def web_serve(
    output: Annotated[Path | None, typer.Option("--output", "-o", help="Output directory (default: web/).")] = None,
    port: Annotated[int, typer.Option("--port", min=0, max=65535, help="Port to bind. The next free port is used if it is taken.")] = 8765,
    no_open: Annotated[bool, typer.Option("--no-open", help="Do not open a browser.")] = False,
) -> None:
    """Build the educational site and serve it locally."""
    import webbrowser

    paths = ProjectPaths.load()
    out_dir = output or (paths.project_root / "web")
    with catalog_update(paths.project_root):
        stats = build_site(paths.project_root, out_dir)
    httpd, url = make_server(Path(stats["output_dir"]), port)
    console.print(
        f"Alejandría en {url} — {stats['repos']} repos, "
        f"{stats['categories']} salas, {stats['recipes']} recetas."
    )
    console.print("Ctrl+C detiene el servidor.")
    if not no_open:
        webbrowser.open(url)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        httpd.shutdown()
    finally:
        httpd.server_close()


@context_app.command("build")
def context_build(
    query: Annotated[str, typer.Option("--query")] = "",
    project_file: Annotated[Path | None, typer.Option("--project-file")] = None,
    tool: Annotated[str, typer.Option("--tool")] = "auto",
    max_repos: Annotated[int, typer.Option("--max-repos", min=1)] = 3,
) -> None:
    """Create a portable AI context pack for a project/query."""
    paths = ProjectPaths.load()
    project_text = _load_project_text(query, project_file) if (query or project_file) else "general repository intelligence project"
    result = recommend(paths.project_root, project_text, max_repos=max_repos, build_tool=tool)
    console.print(f"Wrote {paths.project_root / result['superguide_file']}")
    console.print(f"Updated {paths.project_root / result['latest_superguide_file']}")
    console.print(f"Recommended {len(result['recommended_repos'])} repos")


@report_app.command("daily")
def report_daily() -> None:
    """Create a daily report from real index counts."""
    paths = ProjectPaths.load()
    compact = read_json(paths.project_root / "INDICE_IA.json", {})
    scan_data = read_json(paths.scan_index, {"repos": []})
    detalle = read_json(paths.project_root / "INDICE_IA.detalle.json", {})
    drafts_dir = paths.project_root / "data" / "drafts"
    drafts = len(list(drafts_dir.glob("*.json"))) if drafts_dir.exists() else 0
    packed_empty = (not paths.packed_dir.exists()) or (not any(paths.packed_dir.iterdir()))
    det_repos = detalle.get("repos") or {}
    detalle_n = len(det_repos) if isinstance(det_repos, dict) else len(det_repos)
    text = build_daily_report(
        generated_at=_now(),
        compact=len(compact.get("repos") or []),
        scan=len(scan_data.get("repos") or []),
        detalle=detalle_n,
        drafts=drafts,
        packed_empty=packed_empty,
    )
    output = paths.project_root / "data" / "reports" / "daily.md"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(text, encoding="utf-8")
    console.print(f"Wrote {output}")


@app.command()
def analyze(
    new: Annotated[bool, typer.Option("--new", help="Only newly discovered repos (not yet in INDICE_IA)")] = True,
    ids: Annotated[list[str], typer.Option("--id", help="Specific repo ids to analyze")] = None,
    force: Annotated[bool, typer.Option("--force", help="Re-run heavy tools even if artifacts exist")] = False,
) -> None:
    """Run deep analysis (repomix, markitdown, gitnexus) on repos and store artifacts.

    This is the first step for integral incorporation of new repositories.
    Artifacts go to data/packed/ and data/extracted/.
    """
    paths = ProjectPaths.load()
    registry = read_yaml(paths.registry_file, {"repos": []})
    _validate_limits()
    recs = {r["id"]: r for r in registry.get("repos", [])}

    targets = curation_mod.get_new_repo_ids(paths.project_root) if new else list(recs.keys())
    if ids:
        targets = [i for i in ids if i in recs]

    table = Table(title="Analysis")
    table.add_column("Repo")
    table.add_column("Artifacts")
    table.add_column("Tools run")

    for rid in targets:
        rec = recs.get(rid)
        if not rec:
            continue
        res = curation_mod.ensure_analyzed(paths, rid, Path(rec["path"]), force=force)
        states = [f"{key.removesuffix('_status')}={value}" for key, value in res.items() if key.endswith("_status")]
        table.add_row(rid, str(res["packed"]) if res["repomix_status"] in ("cached", "ok") else "—", ", ".join(states))
    console.print(table)
    console.print("Análisis terminado. Revisa el estado de cada herramienta antes de continuar.")


@app.command()
@catalog_command
def enrich(
    new: Annotated[bool, typer.Option("--new", help="Only new (not yet curated) repos")] = True,
    ids: Annotated[list[str], typer.Option("--id")] = None,
    auto_merge: Annotated[bool, typer.Option("--auto-merge", help="Registra solo el ID, la categoría y el estado de borrador de entradas nuevas. Requiere revisión.")] = False,
    force: Annotated[bool, typer.Option("--force", help="Force re-analysis")] = False,
) -> None:
    """Produce high-quality drafts (and optionally merge) with technical + theoretical ficha data.

    This is the key command that makes adding a repo *integral*:
    - infers category, role, tags, stack from content + manifests
    - generates desc, choose_if, avoid_if, combines etc.
    - writes data/drafts/<id>.json for review
    - --auto-merge reserves new IDs as drafts. Publishing requires human review.
    """
    paths = ProjectPaths.load()
    res = curation_mod.run_enrich_for_new(
        paths.project_root,
        only_new=new,
        auto_merge=auto_merge,
        force_analyze=force,
        ids=ids,
    )
    console.print(f"Analyzed: {len(res['analyzed'])}  Drafted: {len(res['drafted'])}  Merged: {len(res.get('merged', []))}")
    if res["drafted"]:
        console.print("Drafts saved under data/drafts/")
        for d in res["drafted"][:5]:
            console.print(f"  - {d['id']}: {d['draft']}")
    if auto_merge:
        console.print("Merged into INDICE files. Run `guide build` to refresh all catalogs and human guides.")


@app.command("add")
@catalog_command
def add_command(
    repo: Annotated[str | None, typer.Argument(help="owner/repo de GitHub (o id del catálogo con --sugerir-combos).")] = None,
    categoria: Annotated[int | None, typer.Option("--categoria", help="Número de categoría técnica (INDICE_IA.json).")] = None,
    sub: Annotated[str | None, typer.Option("--sub", help="Clave de subcategoría dentro de la categoría.")] = None,
    tipo: Annotated[str, typer.Option("--tipo", help="app, library, framework, server, engine, model, mcp, skill, plugin, reference, agent, template.")] = "app",
    rid: Annotated[str | None, typer.Option("--id", help="Id del catálogo (por defecto, el nombre del repo).")] = None,
    nombre: Annotated[str | None, typer.Option("--nombre", help="Nombre visible.")] = None,
    una: Annotated[str | None, typer.Option("--una", help="Descripción de una línea en español (60-175 caracteres).")] = None,
    desde: Annotated[Path | None, typer.Option("--desde", help="Lote JSON o YAML con varios repos y sus 4 secciones.")] = None,
    ligero: Annotated[bool, typer.Option("--ligero", help="Alta ligera: combina_con opcional (0-6) y exenta de simetría.")] = False,
    force: Annotated[bool, typer.Option("--force", help="Permite reincorporar un repo de data/retired.json.")] = False,
    sugerir_combos: Annotated[bool, typer.Option("--sugerir-combos", help="Muestra combinaciones sugeridas (no escribe).")] = False,
    aplicar_combos: Annotated[bool, typer.Option("--aplicar-combos", help="Escribe las sugeridas y completa la reciprocidad (máx. 6).")] = False,
    simular: Annotated[bool, typer.Option("--simular", help="Valida y muestra el resultado sin escribir.")] = False,
    construir: Annotated[bool, typer.Option("--construir", help="Tras el alta, regenera guías, menú portable, web/ y docs/.")] = False,
    sin_metricas: Annotated[bool, typer.Option("--sin-metricas", help="No pide métricas públicas al dar de alta (la puntuación queda pendiente).")] = False,
) -> None:
    """Da de alta repos en el catálogo (o sugiere combinaciones para uno existente).

    Ejemplos:
      repo-intelligence add owner/repo --categoria 16 --sub deteccion --ligero
      repo-intelligence add --desde curation/altas/lote.json --construir
      repo-intelligence add zeek --sugerir-combos [--aplicar-combos]
    """
    import json as _json

    from repo_intelligence.curate import add as add_mod

    paths = ProjectPaths.load()
    root = paths.project_root
    compact = _json.loads((root / "INDICE_IA.json").read_text(encoding="utf8"))
    existing = {r["id"]: r for r in compact["repos"] if not r.get("alias_of")}
    by_gh = {(r.get("gh") or "").lower(): r["id"] for r in existing.values()}

    def show_suggestions(target: str) -> list[dict]:
        detail = _json.loads((root / "INDICE_IA.detalle.json").read_text(encoding="utf8"))["repos"]
        compact_now = _json.loads((root / "INDICE_IA.json").read_text(encoding="utf8"))
        picks = add_mod.suggest_combos(target, compact_now, detail)
        table = Table(title=f"Combinaciones sugeridas para {target}")
        table.add_column("id")
        table.add_column("puntos")
        table.add_column("razón")
        for p in picks:
            table.add_row(p["id"], f"{p['puntos']:g}", p["razon"])
        console.print(table)
        return picks

    if repo and desde is None and (repo in existing or repo.lower() in by_gh):
        target = repo if repo in existing else by_gh[repo.lower()]
        if not (sugerir_combos or aplicar_combos):
            raise typer.BadParameter(f"{repo} ya está en el catálogo como «{target}». Usa --sugerir-combos para ver combinaciones.")
        picks = show_suggestions(target)
        if aplicar_combos and not simular:
            console.print(add_mod.apply_suggested(root, target, picks))
        return

    fetched_cache = None
    if desde is not None:
        batch = add_mod.load_batch(desde)
    elif repo:
        if categoria is None or not sub:
            raise typer.BadParameter("Indica --categoria y --sub (o usa --desde lote.json).")
        try:
            fetched = add_mod.fetch_identity(repo, add_mod.gh_api)
        except add_mod.VisibilityError as error:
            console.print(f"[yellow]Omitido[/yellow] {error}")
            raise typer.Exit(1) from None
        spec = add_mod.default_spec(repo, fetched["metadata"], cat=categoria, sub=sub, kind=tipo, rid=rid, name=nombre, one=una)
        spec["ligero"] = True if spec.get("borrador") else ligero
        batch = {"lote": f"manual-{add_mod.today()}-{spec['id']}", "repos": [spec]}
        fetched_cache = {spec["gh"].lower(): fetched}
    else:
        raise typer.BadParameter("Indica owner/repo o --desde lote.json.")

    try:
        result = add_mod.run_add(root, batch, force=force, ligero=ligero, simulate=simular, fetched_cache=fetched_cache)
    except add_mod.AddError as error:
        console.print(f"[red]{error}[/red]")
        raise typer.Exit(1)
    table = Table(title="Altas" + (" (simulación)" if simular else ""))
    for col in ("id", "repo", "★", "licencia", "último push", "nivel"):
        table.add_column(col)
    for a in result.added:
        table.add_row(a["id"], a["full_name"], str(a["stars"]), str(a["license"]), a["pushed_at"],
                      a["nivel"] + (" · BORRADOR" if a["borrador"] else ""))
    console.print(table)
    for s in result.skipped:
        label = f"{s['gh']}: " if s.get("gh") else ""
        console.print(f"[yellow]Omitido[/yellow] {label}{s['motivo']}")
    for w in result.warnings:
        console.print(f"[yellow]Aviso[/yellow] {w}")
    if result.new_subs:
        console.print(f"Subcategorías nuevas: {', '.join(result.new_subs)}")
    if result.reciprocal:
        console.print(f"Recíprocas añadidas en {len(result.reciprocal)} repos: " + ", ".join(sorted(result.reciprocal)))
    if any(a["borrador"] for a in result.added):
        console.print("[yellow]Hay entradas en borrador (PENDIENTE). Completa sus textos antes de publicar: los tests lo exigen.[/yellow]")
    if result.added and result.compact is not None:
        from repo_intelligence.quality import onboard

        quality = onboard.evaluate(root, [a["id"] for a in result.added], result.compact, result.detail,
                                   simulate=simular, fetch=not sin_metricas)
        qt = Table(title="Calidad al alta" + (" (simulación)" if simular else ""))
        for col in ("id", "puntuación", "complejidad", "grupo de similares"):
            qt.add_column(col)
        for rid, q in quality.items():
            g = q["grupo"]
            qt.add_row(rid, "—" if q["puntuacion"] is None else f"{q['puntuacion']:.0f}/100",
                       f"{q['complejidad']['nivel']} {q['complejidad']['nombre']}",
                       (f"{g['titulo']} · posición {g['posicion']} de {g['total']}" if g["posicion"] is not None
                        else f"{g['titulo']} · sin posición") if g else "—")
        console.print(qt)
        for rid, q in quality.items():
            for warning in q["avisos"]:
                console.print(f"[yellow]Aviso[/yellow] {rid}: {warning}")
    if sugerir_combos:
        for a in result.added:
            show_suggestions(a["id"])
    if construir and not simular and result.added:
        if any(repo.get("borrador") for repo in result.compact["repos"]):
            raise typer.BadParameter("El catálogo contiene borradores pendientes de revisión. Completa sus fichas antes de construir.")
        render_all(root)
        export_menu(root, root / "menu_portable")
        build_site(root, root / "web")
        build_site(root, root / "docs")
        console.print("Regenerados: guías, menu_portable/, web/ y docs/. Ejecuta `uv run pytest -q`.")


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _first_line(value: str, limit: int = 100) -> str:
    line = value.splitlines()[0] if value else ""
    return line[:limit]


def _load_project_text(project: str, project_file: Path | None) -> str:
    chunks: list[str] = []
    if project:
        chunks.append(project.strip())
    if project_file:
        if not project_file.exists():
            raise typer.BadParameter(f"No existe el archivo: {project_file}")
        if not project_file.is_file():
            raise typer.BadParameter(f"No es un archivo: {project_file}")
        chunks.append(project_file.read_text(encoding="utf-8").strip())
    text = "\n\n".join(chunk for chunk in chunks if chunk)
    if not text:
        raise typer.BadParameter("Escribe --project o usa --project-file proyecto.md")
    return text
