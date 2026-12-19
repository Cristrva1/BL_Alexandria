"""Valida una copia local de la biblioteca de Drive (v2) contra `curation/drive/PROTOCOLO.md`.

Uso:
    uv run python scripts/validar_biblioteca_drive.py <copia_local_de_la_biblioteca>
        [--corridas-desde AAAA-MM-DD] [--terminos-privados archivo.txt] [--json informe.json]

Sale con código 1 si hay errores. Las coincidencias privadas pasan a private_review
y quedan fuera de to_review hasta corregir y validar de nuevo.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

KEYS = [
    "id", "responsable", "plataforma", "formato", "autor", "publicado", "capturado", "tipo",
    "prioridad", "fuente", "fuentes_extra", "repos", "enlaces", "contenido", "riesgo",
    "compartido_por", "legado",
]
ALLOWED = {
    "responsable": {"grok", "muse"},
    "plataforma": {"X", "Instagram", "Facebook", "Otro"},
    "formato": {"publicación", "hilo", "artículo", "reel", "carrusel", "video", "imagen", "mensaje", "otro"},
    "tipo": {
        "Técnica o estrategia", "Guía o tutorial", "Lista de recursos", "Herramienta o servicio",
        "Repositorio", "Skill o plugin", "Prompt", "Modelo o API", "Novedad", "Opinión o estudio",
        "Aprendizaje", "Entretenimiento", "Otro",
    },
    "prioridad": {"", "alta", "media", "exploratoria"},
    "contenido": {"completo", "parcial", "sin_contenido"},
}
RIESGOS = {"seguridad", "privacidad", "legal", "financiero", "pago", "instrucciones"}
DECISIONES = {
    "nueva", "fusion", "fusion_propuesta", "pendiente_contenido", "duplicado", "omitida",
    "correccion", "propuesta_subcategoria", "archivo_grande", "error_escritura",
}
ID_RE = re.compile(r"^(X-\d{5,25}|IG-[A-Za-z0-9_-]{5,40}|FB-[A-Za-z0-9]{4,100}|MSG-(IG|FB)-\d{8}-[0-9a-f]{6})$")
HEAD_RE = re.compile(r"^## (\S+) · (.+)$")
FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})(.*)$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
REPO_RE = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")
GH_URL_RE = re.compile(r"https?://(?:www\.)?github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)")
GH_RESERVED = {"orgs", "topics", "features", "marketplace", "sponsors", "settings", "apps", "collections",
               "trending", "login", "about", "pricing", "enterprise", "search", "explore", "users", "site"}
STATUS_RE = re.compile(r"Ya integrado en BL_Alexandria|Candidato BL_Alexandria|Estado catálogo", re.I)
MAX_WARN, MAX_ERR = 150_000, 300_000


def valid_date(value: str) -> bool:
    try:
        return bool(DATE_RE.fullmatch(value)) and date.fromisoformat(value).isoformat() == value
    except ValueError:
        return False


def id_from_url(url: str) -> str | None:
    """Deriva el ID de la plataforma de origen y su ruta, nunca de otra URL anidada."""
    try:
        parsed = urlsplit(url)
        if parsed.scheme not in {"http", "https"} or parsed.username is not None or parsed.port is not None:
            return None
    except ValueError:
        return None
    host = (parsed.hostname or "").removeprefix("www.")
    if host in {"x.com", "twitter.com", "mobile.twitter.com", "mobile.x.com"}:
        if m := re.match(r"/[^/\s]+/status(?:es)?/(\d+)(?:/|$)", parsed.path):
            return "X-" + m[1]
    if host in {"instagram.com", "m.instagram.com"}:
        if m := re.match(r"/(?:[^/\s]+/)?(?:p|reel|reels|tv)/([A-Za-z0-9_-]+)(?:/|$)", parsed.path):
            return "IG-" + m[1]
    if host in {"facebook.com", "m.facebook.com", "web.facebook.com", "mbasic.facebook.com"}:
        if m := re.search(r"/(?:reel|videos|posts|permalink|share/[rvp])/([A-Za-z0-9]+)(?:/|$)", parsed.path):
            return "FB-" + m[1]
        params = parse_qs(parsed.query)
        for key in ("story_fbid", "v"):
            values = params.get(key, [])
            if len(values) == 1 and re.fullmatch("[A-Za-z0-9]+", values[0]):
                return "FB-" + values[0]
    return None


def message_id(platform: str, date_iso: str, title: str) -> str:
    plat = "FB" if platform.lower().startswith("f") else "IG"
    return f"MSG-{plat}-{date_iso.replace('-', '')}-{hashlib.sha1(title.encode('utf-8')).hexdigest()[:6]}"


@dataclass
class Ficha:
    id: str
    title: str
    file: str
    line: int
    meta: dict
    body: str
    fences_closed: bool = True
    public_lines: list[str] = field(default_factory=list, repr=False)


@dataclass
class Report:
    errors: list = field(default_factory=list)
    warnings: list = field(default_factory=list)
    fichas: list = field(default_factory=list)
    stats: dict = field(default_factory=dict)
    to_review: list = field(default_factory=list)
    private_review: list = field(default_factory=list)

    def err(self, where, msg):
        self.errors.append(f"{where}: {msg}")

    def warn(self, where, msg):
        self.warnings.append(f"{where}: {msg}")


def split_outside_fences(lines):
    """Devuelve [(nº línea, texto, dentro_de_bloque)] y si quedó un bloque abierto."""
    out, fence = [], None
    for n, line in enumerate(lines, 1):
        m = FENCE_RE.match(line)
        if m:
            mark = m.group(1)
            if fence is None:
                fence = mark
                out.append((n, line, True))
                continue
            if mark[0] == fence[0] and len(mark) >= len(fence) and not m.group(2).strip():
                fence = None
                out.append((n, line, True))
                continue
        out.append((n, line, fence is not None))
    return out, fence is not None


def parse_meta(block_lines):
    meta, order = {}, []
    for raw in block_lines:
        if not raw.strip():
            continue
        key, sep, value = raw.partition(":")
        if not sep:
            meta["_malformed"] = True
            continue
        key = key.strip()
        if key in KEYS:
            if key in meta:
                meta["_duplicate"] = True
            meta[key] = value.strip()
        order.append(key)
    meta["_order"] = order
    return meta


def parse_file(path: Path, rel: str, rep: Report):
    with path.open("rb") as stream:
        raw = stream.read(MAX_ERR + 1)
    size = len(raw)
    if size > MAX_ERR:
        rep.err(rel, f"archivo supera el límite de {MAX_ERR // 1000} KB")
        return [], []
    elif size > MAX_WARN:
        rep.warn(rel, f"archivo de {size // 1000} KB: conviene dividirlo")
    lines = raw.decode("utf-8").splitlines()
    marked, open_fence = split_outside_fences(lines)
    heads = [(n, l) for n, l, inf in marked if not inf and l.startswith("## ")]
    if open_fence:
        where = f"{rel}:{heads[-1][0]}" if heads else rel
        rep.err(where, "bloque de código sin cerrar")
    if lines and not lines[0].startswith("# "):
        rep.warn(rel, "la primera línea debería ser el título '# …'")
    fichas = []
    headings = []
    for idx, (n, line) in enumerate(heads):
        m = HEAD_RE.match(line)
        if not m:
            rep.err(f"{rel}:{n}", "encabezado de ficha inválido")
            continue
        fid = m.group(1)
        if not ID_RE.fullmatch(fid):
            rep.err(f"{rel}:{n}", "ID con formato inválido")
            continue
        headings.append((fid, n))
        end = heads[idx + 1][0] - 1 if idx + 1 < len(heads) else len(lines)
        chunk = lines[n:end]
        j = 0
        while j < len(chunk) and not chunk[j].strip():
            j += 1
        if j >= len(chunk) or chunk[j].strip() != "```ficha":
            rep.err(f"{rel}:{n}", f"{fid}: falta el bloque ```ficha tras el encabezado")
            continue
        k = j + 1
        while k < len(chunk) and chunk[k].strip() != "```":
            k += 1
        open_ficha_fence = open_fence and idx == len(heads) - 1
        if k == len(chunk) and not open_ficha_fence:
            rep.err(f"{rel}:{n} {fid}", "falta el cierre ``` del bloque ficha")
        meta = parse_meta(chunk[j + 1:k])
        body = "\n".join(chunk[k + 1:])
        public_end = next((i for i, (_, value, fenced) in enumerate(marked[n + k:end], n + k)
                           if not fenced and value.strip().startswith("**Notas privadas:**")), end)
        fichas.append(Ficha(fid, m.group(2).strip(), rel, n, meta, body,
                            fences_closed=k < len(chunk) and not open_ficha_fence,
                            public_lines=lines[n - 1:public_end]))
    return fichas, headings


def check_ficha(f: Ficha, rep: Report, private_terms):
    where = f"{f.file}:{f.line} {f.id}"
    meta = f.meta
    if not ID_RE.match(f.id):
        rep.err(where, "ID con formato inválido")
    missing = [k for k in KEYS if k not in meta]
    if missing:
        rep.err(where, "faltan claves: " + ", ".join(missing))
    if meta.get("_malformed"):
        rep.err(where, "líneas sin 'clave: valor' en el bloque")
    extra = [k for k in meta["_order"] if k not in KEYS]
    if extra:
        rep.warn(where, f"claves desconocidas: {len(extra)}")
    if meta.get("_duplicate"):
        rep.err(where, "claves repetidas en el bloque ficha")
    if meta.get("id") != f.id:
        rep.err(where, "el id del bloque no coincide con el encabezado")
    for key, allowed in ALLOWED.items():
        if key in meta and meta[key] not in allowed:
            rep.err(where, f"{key} no es un valor permitido")
    for r in meta.get("riesgo", "").split():
        if r not in RIESGOS:
            rep.err(where, "riesgo no permitido")
    for key in ("publicado", "capturado"):
        v = meta.get(key, "")
        if v and not valid_date(v):
            rep.err(where, f"{key} no es AAAA-MM-DD")
    if not meta.get("capturado") and not meta.get("legado"):
        rep.err(where, "falta 'capturado' en una ficha nueva")
    prefix = f.id.removeprefix("MSG-").split("-", 1)[0]
    platform = {"X": "X", "IG": "Instagram", "FB": "Facebook"}.get(prefix)
    if meta.get("plataforma") != platform or meta.get("responsable") != ("grok" if prefix == "X" else "muse"):
        rep.err(where, "el ID no corresponde a la plataforma o al responsable")
    fuente = meta.get("fuente", "")
    if f.id.startswith("MSG-"):
        dates = (meta.get("publicado", ""), meta.get("capturado", ""))
        if fuente or not any(valid_date(day) and message_id(platform, day, f.title) == f.id for day in dates):
            rep.err(where, "el mensaje sin enlace requiere fecha, plataforma y título coincidentes")
    if fuente:
        derived = id_from_url(fuente)
        if derived and derived != f.id:
            rep.err(where, "el ID no corresponde a la fuente")
        if not derived and not f.id.startswith("MSG-"):
            rep.err(where, "no se puede derivar un ID de la fuente")
    elif not f.id.startswith("MSG-"):
        rep.err(where, "falta la fuente")
    repos = meta.get("repos", "").split()
    for r in repos:
        if not REPO_RE.match(r):
            rep.err(where, "repo no tiene forma owner/repo")
    for u in meta.get("enlaces", "").split() + meta.get("fuentes_extra", "").split():
        if not u.startswith("http"):
            rep.err(where, "enlace no es una URL")
    declared = {r.lower() for r in repos}
    in_body = {f"{o}/{re.sub(r'.git$', '', n)}".lower().rstrip(".")
               for o, n in GH_URL_RE.findall(f.body.split("**Notas privadas:**")[0]) if o.lower() not in GH_RESERVED}
    undeclared = sorted(in_body - declared)
    if undeclared:
        rep.warn(where, f"repos en el texto que faltan en 'repos': {len(undeclared)}")
    if STATUS_RE.search(f.body):
        rep.warn(where, "el texto marca estados de Alexandría (lo lleva Codex)")
    count = 0
    for offset, line in enumerate(f.public_lines):
        for pattern in private_terms:
            for match in pattern.finditer(line):
                if not count:
                    position = f"{f.line + offset}:{match.start() + 1}"
                count += 1
    if count:
        rep.warn(where, f"PRIV-01 términos privados fuera de 'Notas privadas': {count}, primera posición {position}")
    return bool(count)


def parse_run(path: Path, rel: str, rep: Report):
    with path.open("rb") as stream:
        raw = stream.read(MAX_ERR + 1)
    if len(raw) > MAX_ERR:
        rep.err(rel, "la corrida supera el límite de tamaño")
        return []
    lines = raw.decode("utf-8").splitlines()
    state = lines[0].strip() if lines else ""
    if state not in ("estado: terminada", "estado: en_curso"):
        rep.err(rel, "la primera línea debe ser 'estado: terminada' o 'estado: en_curso'")
    rows = []
    for n, line in enumerate(lines, 1):
        if not line.startswith("|") or set(line.replace("|", "").strip()) <= {"-", " "}:
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if cells and cells[0] == "id":
            continue
        if len(cells) < 3:
            rep.err(f"{rel}:{n}", "fila con menos de 3 columnas")
            continue
        rows.append((n, cells[0], cells[1], cells[2], state))
    return rows


def _counts(values, allowed):
    return dict(Counter(value if value in allowed else "inválido" for value in values))


def build_stats(fichas, per_cat, repo_owners, run_rows):
    return {
        "fichas": len(fichas),
        "por_categoria": dict(sorted(per_cat.items())),
        "responsable": _counts((f.meta.get("responsable") for f in fichas), ALLOWED["responsable"]),
        "contenido": _counts((f.meta.get("contenido") for f in fichas), ALLOWED["contenido"]),
        "riesgo": _counts((r for f in fichas for r in f.meta.get("riesgo", "").split()), RIESGOS),
        "repos_unicos": len(repo_owners),
        "repos_en_varias_fichas": sum(len(owners) > 1 for owners in repo_owners.values()),
        "corridas": _counts((r["decision"] for r in run_rows), DECISIONES),
    }


def validate(root: Path, since: str | None = None, private_terms=()):
    if since is not None and not valid_date(since):
        raise ValueError("La fecha de inicio debe ser AAAA-MM-DD.")
    root = root.resolve()
    rep = Report()
    terms = sorted({t.strip() for t in private_terms if t.strip()}, key=len, reverse=True)
    patterns = [re.compile(rf"(?<!\w){re.escape(term)}(?!\w)", re.I) for term in terms]
    redact = re.compile("|".join(map(re.escape, terms)), re.I) if terms else None

    def safe(value):
        return redact.sub("[…]", value) if redact and isinstance(value, str) else value

    for name in ("00_LEEME_PROTOCOLO.md", "00_INDICE.md"):
        if not (root / name).is_file():
            rep.err(name, "falta en la raíz")
    runs_dir = root / "90_Corridas"
    for agent in ("grok", "muse"):
        if not (runs_dir / agent).is_dir():
            rep.warn(f"90_Corridas/{agent}", "no existe la carpeta de corridas")
    fichas: list[Ficha] = []
    per_cat = Counter()
    locations_by_id = defaultdict(list)
    for path in sorted(root.rglob("*.md")):
        rel = path.relative_to(root).as_posix()
        parts = rel.split("/")
        if parts[0] == "90_Corridas" or len(parts) == 1:
            continue
        if len(parts) != 3 or not re.match(r"^\d\d_", parts[2]):
            rep.warn(rel, "ruta fuera de la estructura <área>/<categoría>/<NN_subcategoría>.md")
            continue
        if path.resolve() != path:
            rep.err(rel, "archivo redirigido")
            continue
        found, headings = parse_file(path, rel, rep)
        for fid, line in headings:
            locations_by_id[fid].append(f"{rel}:{line}")
        fichas.extend(found)
        per_cat["/".join(parts[:2])] += len(found)
    owners = {(f.id, f.file): f.meta.get("responsable") for f in fichas}
    valid_by_ref = {}
    restricted = set()
    for f in fichas:
        before = len(rep.errors)
        if check_ficha(f, rep, patterns):
            restricted.add((f.id, f.file))
        valid_by_ref[f.id, f.file] = f.fences_closed and len(rep.errors) == before
    duplicate_ids = set()
    for fid, locations in locations_by_id.items():
        if len(locations) > 1:
            duplicate_ids.add(fid)
            rep.err(fid, "ID repetido en " + ", ".join(locations))
    ids = {f.id for f in fichas}
    for f in fichas:
        for u in f.meta.get("fuentes_extra", "").split():
            other = id_from_url(u)
            if other and other in ids and other != f.id:
                rep.warn(f"{f.file}:{f.line} {f.id}", f"fuente extra {other} también es una ficha: ¿duplicado?")
    repo_owners = defaultdict(set)
    for f in fichas:
        for r in f.meta.get("repos", "").split():
            repo_owners[r.lower()].add(f.id)
    run_rows = []
    if runs_dir.is_dir():
        for path in sorted(runs_dir.rglob("*.md")):
            rel = path.relative_to(root).as_posix()
            if path.parent not in (runs_dir / "grok", runs_dir / "muse") or path.name == "LEEME.md":
                continue
            if path.resolve() != path or not valid_date(path.stem[:10]):
                rep.err(rel, "el nombre de una corrida debe empezar por una fecha válida AAAA-MM-DD")
                continue
            for n, fid, decision, archivo, state in parse_run(path, rel, rep):
                where = f"{rel}:{n}"
                before = len(rep.errors)
                valid_ficha = True
                if decision not in DECISIONES:
                    rep.err(where, "decisión no permitida")
                if fid and not ID_RE.match(fid):
                    rep.err(where, "ID con formato inválido")
                if decision in ("nueva", "fusion"):
                    ref = (fid, archivo)
                    if ref not in valid_by_ref:
                        rep.err(where, "el archivo no existe o no contiene la ficha indicada")
                    else:
                        valid_ficha = valid_by_ref[ref] and fid not in duplicate_ids
                        if owners[ref] != path.parent.name:
                            rep.err(where, "el emisor de la corrida no corresponde a la ficha")
                run_rows.append({"run": rel, "id": fid, "decision": decision, "archivo": archivo,
                                 "estado": state, "valida": valid_ficha and len(rep.errors) == before})
    if since:
        for row in run_rows:
            if (Path(row["run"]).name[:10] >= since and row["decision"] in ("nueva", "fusion")
                    and row["estado"] == "estado: terminada" and row["valida"]):
                sanitized = {key: safe(value) for key, value in row.items()}
                if (row["id"], row["archivo"]) in restricted or sanitized != row:
                    rep.private_review.append(sanitized)
                else:
                    rep.to_review.append(row)
    rep.errors = [safe(error) for error in rep.errors]
    rep.warnings = [safe(warning) for warning in rep.warnings]
    rep.fichas = fichas
    rep.stats = build_stats(fichas, per_cat, repo_owners, run_rows)
    if redact:
        for category, counts in rep.stats.items():
            if isinstance(counts, dict):
                sanitized_counts = Counter()
                for key, count in counts.items():
                    sanitized_counts[safe(key)] += count
                rep.stats[category] = dict(sanitized_counts)
    return rep


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("root", type=Path)
    ap.add_argument("--corridas-desde", dest="since")
    ap.add_argument("--terminos-privados", type=Path)
    ap.add_argument("--json", type=Path)
    args = ap.parse_args(argv)
    if args.since is not None and not valid_date(args.since):
        ap.error("--corridas-desde exige una fecha válida AAAA-MM-DD")
    terms_path = args.terminos_privados
    try:
        lines = ()
        if terms_path:
            with terms_path.open("rb") as stream:
                raw = stream.read(MAX_ERR + 1)
            if len(raw) > MAX_ERR or not raw.strip():
                raise OSError
            lines = raw.decode("utf-8-sig").splitlines()
            if not any(line.strip() for line in lines):
                raise OSError
    except (OSError, UnicodeError):
        rep = Report(stats=build_stats((), {}, {}, ()))
        rep.err("--terminos-privados", "el archivo falta o no se puede leer como UTF-8, está vacío o supera el límite")
    else:
        terms = [line.strip() for line in lines if line.strip()]
        try:
            rep = validate(args.root, args.since, terms)
        except (OSError, UnicodeError):
            rep = Report(stats=build_stats((), {}, {}, ()))
            rep.err("biblioteca", "no se puede leer la copia en UTF-8")
    print(json.dumps(rep.stats, ensure_ascii=False, indent=1))
    print(f"\nErrores: {len(rep.errors)} · Avisos: {len(rep.warnings)}")
    for e in rep.errors[:50]:
        print("  ERROR", e)
    for w in rep.warnings[:30]:
        print("  aviso", w)
    if args.since:
        print(f"\nFichas a revisar: {len(rep.to_review)} · Revisión privada: {len(rep.private_review)}")
    if args.json:
        report = {"stats": rep.stats, "errors": rep.errors, "warnings": rep.warnings,
                  "to_review": rep.to_review, "private_review": rep.private_review}
        try:
            args.json.write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
        except OSError:
            print("ERROR: no se pudo escribir el informe")
            return 1
    return 1 if rep.errors else 0


if __name__ == "__main__":
    sys.exit(main())
