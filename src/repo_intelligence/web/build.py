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

from repo_intelligence.llm.export import export_llm, web_manifest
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


class QuietHandler(SimpleHTTPRequestHandler):
    """Static file handler that stays quiet in tests and in the local server."""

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
    """Write the same static interface for Pages and file://."""
    catalog = build_catalog(project_root)
    output = Path(output_dir)
    output.mkdir(parents=True, exist_ok=True)
    # Markdown para agentes por categoría y subcategoría; el explorador enlaza su descarga.
    llm = export_llm(project_root, output / "llm")
    catalog["llm"] = web_manifest(llm["manifest"])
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
    return {
        "output_dir": str(output),
        "repos": catalog["counts"]["repos"],
        "categories": catalog["counts"]["categories"],
        "recipes": catalog["counts"]["recipes"],
        "llm_files": llm["files"],
    }


def make_server(directory: Path, port: int = 8765) -> tuple[ThreadingHTTPServer, str]:
    """Bind a local static server. A port of 0 asks the OS for a free port."""
    handler = partial(QuietHandler, directory=str(directory))
    last_error: OSError | None = None
    if port == 0:
        candidates = [0]
    else:
        candidates = list(range(port, port + 20))
    for candidate in candidates:
        try:
            httpd = ThreadingHTTPServer(("127.0.0.1", candidate), handler)
        except OSError as exc:
            last_error = exc
            continue
        actual = httpd.server_address[1]
        return httpd, f"http://127.0.0.1:{actual}/"
    raise RuntimeError(f"No se pudo abrir un puerto desde {port}.") from last_error
