"""Genera y sirve el sitio estático."""

from __future__ import annotations

import base64
import hashlib
import json
import shutil
from collections import Counter
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from tempfile import TemporaryDirectory

from repo_intelligence.core.io import catalog_update
from repo_intelligence.core.publication import install_changes, prepare_publication
from repo_intelligence.llm.export import _CATEGORY_FILE, output_lock, prepare_export, stage_export, web_manifest
from repo_intelligence.web.catalog import build_catalog

_ASSETS = Path(__file__).resolve().parent / "assets"
_TOKEN = "__CATALOG_JSON__"
# Número estable para no dejar partes de builds anteriores en el ZIP ni en Pages.
_DETAIL_PARTS = 6
_INDEX_FIELDS = ("id", "name", "desc")
_MIN_SHARED_CHARS = 8
_ASSET_NAMES = ("app.js", "styles.css", "search.js", "decisions.js", "guided.js", "handbook.js", "techniques.js")
# Binarias Labs brand files, copied as-is (see the brand guide: horizontal logo, isotype, app icon).
_BRAND_FILES = (
    "marca/binarias-labs.png",
    "marca/binarias-labs-dark.png",
    "marca/bl-mark-dark.png",
    "marca/favicon.png",
    "marca/apple-touch-icon.png",
)


_SITE_FILES = {
    ".nojekyll", "index.html", "catalog.json", *_ASSET_NAMES, *_BRAND_FILES,
    *(f"catalog-details-{i}.js" for i in range(_DETAIL_PARTS)),
}


class QuietHandler(SimpleHTTPRequestHandler):
    """Static file handler that stays quiet in tests and in the local server."""

    def send_head(self):
        root = Path(self.directory)
        target = Path(self.translate_path(self.path))
        if target == root:
            self.path = "/index.html"
            target = root / "index.html"
        try:
            name = target.relative_to(root).as_posix()
            public = (name in _SITE_FILES or name == "llm/index.json" or
                      (target.parent == root / "llm" and _CATEGORY_FILE.fullmatch(target.name)))
            if public and target.resolve() == target and target.is_file():
                return super().send_head()
        except (OSError, RuntimeError, ValueError):
            pass
        self.send_error(404)
        return None

    def list_directory(self, path):
        self.send_error(404)
        return None

    def log_message(self, format: str, *args) -> None:  # noqa: A003
        return


def _detail_payload(repos: list[dict]) -> str:
    """Agrupa campos afines para gzip y comparte textos entre las seis partes.

    Los primeros dos valores por ficha ya viajan en Inicio. La tabla adicional
    guarda una vez cada texto largo repetido. "~N" apunta a esa tabla combinada,
    "~~" escapa el prefijo literal y "~" reserva una celda ausente (distinta de
    null). Las claves y los demás tipos JSON se conservan.
    """
    fields = dict.fromkeys(key for row in repos for key in row if key not in ("name", "desc"))
    prefix = [value for row in repos for value in (row["name"], row["desc"])]
    counts: Counter[str] = Counter()

    def count(value):
        if isinstance(value, str) and len(value) >= _MIN_SHARED_CHARS:
            counts[value] += 1
        elif isinstance(value, (list, dict)):
            for child in value.values() if isinstance(value, dict) else value:
                count(child)

    for key in fields:
        for row in repos:
            count(row.get(key))
    refs = {value: f"~{i}" for i, value in enumerate(prefix)
            if isinstance(value, str) and len(value) >= _MIN_SHARED_CHARS}
    strings = [value for value, n in counts.items() if n > 1 and value not in refs]
    refs.update((value, f"~{len(prefix) + i}") for i, value in enumerate(strings))

    def encode(value):
        if isinstance(value, str):
            return refs.get(value, "~" + value if value.startswith("~") else value)
        if isinstance(value, list):
            return [encode(child) for child in value]
        if isinstance(value, dict):
            return {key: encode(child) for key, child in value.items()}
        return value

    columns = {key: [encode(row[key]) if key in row else "~" for row in repos] for key in fields}
    return json.dumps({"strings": strings, "columns": columns}, ensure_ascii=False, separators=(",", ":"))


def _inline_catalog(catalog: dict, output: Path) -> dict:
    """Inicio contiene el índice. Las fichas viajan como datos de scripts locales.

    file:// no admite fetch de JSON local en los navegadores objetivo. La única
    instrucción de cada parte asigna un literal de cadena al propio script.
    No se interpolan claves, IDs ni texto editorial como código.
    """
    repos = catalog["repos"]
    summaries = [{key: item[key] for key in _INDEX_FIELDS} for item in repos]
    payload = _detail_payload(repos)
    if _TOKEN in payload:
        raise ValueError("El catálogo contiene el marcador reservado del HTML.")
    integrity = []
    for index in range(_DETAIL_PARTS):
        start = len(payload) * index // _DETAIL_PARTS
        stop = len(payload) * (index + 1) // _DETAIL_PARTS
        literal = (json.dumps(payload[start:stop], ensure_ascii=False).replace("<", "\\u003c")
                   .replace("\u2028", "\\u2028").replace("\u2029", "\\u2029"))
        # file:// no permite exigir SRI. Identificar también la revisión del bloque
        # para detectar una extracción incompleta que conserva archivos antiguos.
        version = hashlib.sha256(literal.encode()).hexdigest()[:20]
        script = (f'document.currentScript.alexandriaVersion="{version}";\n'
                  f"document.currentScript.alexandriaData={literal};\n").encode()
        (output / f"catalog-details-{index}.js").write_bytes(script)
        integrity.append({"version": version,
                          "integrity": "sha256-" + base64.b64encode(hashlib.sha256(script).digest()).decode()})
    return {**catalog, "repos": summaries, "detail_integrity": integrity}


def build_site(project_root: Path, output_dir: Path) -> dict:
    """Prepara web y Markdown juntos y revierte el lote si falla un reemplazo."""
    output = Path(output_dir).absolute()
    if output.resolve() != output:
        raise ValueError("La publicación web no admite enlaces")
    with catalog_update(project_root, recover=False):
        catalog = build_catalog(project_root)
        output.parent.mkdir(parents=True, exist_ok=True)
        with TemporaryDirectory(prefix=".site-", dir=output.parent) as temporary:
            stage = Path(temporary)
            llm = stage_export(project_root, stage / "llm")
            catalog["llm"] = web_manifest(llm)
            _render_site(catalog, stage)
            with output_lock(output), output_lock(output / "llm"):
                docs = prepare_export(output / "llm", llm)
                web = prepare_publication(output, stage, ".alexandria-web.json", assets=_SITE_FILES)
                changes = [f"llm/{name}" for name in docs] + web
                install_changes(output, stage, changes)
    return {
        "output_dir": str(output_dir),
        "repos": catalog["counts"]["repos"],
        "categories": catalog["counts"]["categories"],
        "recipes": catalog["counts"]["recipes"],
        "llm_files": len(llm["archivos"]),
    }


def _render_site(catalog: dict, output: Path) -> None:
    # Pages serves these prebuilt files directly, without a Jekyll transform.
    (output / ".nojekyll").write_text("", encoding="utf-8", newline="\n")
    payload = json.dumps(_inline_catalog(catalog, output), ensure_ascii=False, separators=(",", ":"))
    payload = (
        payload.replace("<", "\\u003c")
        .replace(">", "\\u003e")
        .replace("\u2028", "\\u2028")
        .replace("\u2029", "\\u2029")
    )
    if _TOKEN in payload:
        raise ValueError("El catálogo contiene el marcador reservado del HTML.")
    version = hashlib.sha256(b''.join((_ASSETS/name).read_bytes().replace(b'\r\n',b'\n') for name in _ASSET_NAMES)).hexdigest()[:12]
    html = (_ASSETS / "index.html").read_text(encoding="utf-8").replace('__ASSET_VERSION__',version).replace(_TOKEN, payload)
    (output / "index.html").write_text(html, encoding="utf-8", newline="\n")
    for name in _ASSET_NAMES:
        (output / name).write_bytes((_ASSETS / name).read_bytes().replace(b"\r\n", b"\n"))
    for name in _BRAND_FILES:
        (output / name).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(_ASSETS / name, output / name)
    (output / "catalog.json").write_text(
        json.dumps(catalog, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8", newline="\n",
    )


def make_server(directory: Path, port: int = 8765) -> tuple[ThreadingHTTPServer, str]:
    """Bind a local static server. A port of 0 asks the OS for a free port."""
    directory = directory.absolute()
    if directory.resolve() != directory or not directory.is_dir():
        raise ValueError("La vista previa requiere un directorio real")
    if type(port) is not int or not 0 <= port <= 65535:
        raise ValueError("Puerto fuera de rango (0 a 65535)")
    handler = partial(QuietHandler, directory=str(directory))
    last_error: OSError | None = None
    if port == 0:
        candidates = [0]
    else:
        candidates = range(port, min(65536, port + 20))
    for candidate in candidates:
        try:
            httpd = ThreadingHTTPServer(("127.0.0.1", candidate), handler)
        except OSError as exc:
            last_error = exc
            continue
        actual = httpd.server_address[1]
        return httpd, f"http://127.0.0.1:{actual}/"
    raise RuntimeError(f"No se pudo abrir un puerto desde {port}.") from last_error
