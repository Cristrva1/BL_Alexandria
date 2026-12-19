"""Propiedad de salidas regenerables, relativa a la carpeta de cada publicación.

Las fuentes editables son los dos índices. Las notas manuales pueden convivir
con las salidas, siempre que no usen un nombre reservado por el generador.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import tempfile
from contextlib import contextmanager
from pathlib import Path

from repo_intelligence.tools.process import Outcome, run_tool

GUIDES = ".alexandria-guides.json"
MENU = ".alexandria-menu.json"
_PATTERNS = {
    GUIDES: re.compile(r"(?:comparativas|categorias|fichas|playbooks)/[\w.-]+\.md"),
    MENU: re.compile(r"REPO_MENU_cats/[\w.-]+\.md|REPO_MENU\.md|REPO_MENU_DATA\.json|REPO_AREAS\.md"),
}


def _target(root: Path, name: str, manifest: str) -> Path:
    if not _PATTERNS[manifest].fullmatch(name):
        raise ValueError(f"Ruta de publicación no permitida: {name}")
    path = root / name
    if path.is_symlink() or path.parent.resolve() != path.parent:
        raise ValueError(f"Enlace no permitido en publicación: {name}")
    return path


_TEXT_SUFFIXES = {".md", ".html", ".css", ".js", ".json", ".txt", ".svg"}
_WEB_VERSION = 2


def _digest(data: bytes) -> str:
    """SHA-256 de los bytes íntegros, agrupado igual que los manifiestos históricos."""
    return hashlib.sha256(data).digest().hex(":", 4)


def text_digest(data: bytes) -> str:
    return _digest(data.replace(b"\r\n", b"\n"))


def _is_text(name: str) -> bool:
    # Los formatos nuevos o desconocidos se comparan byte a byte.
    return name == ".nojekyll" or Path(name).suffix.lower() in _TEXT_SUFFIXES


def _file_digest(path: Path) -> str:
    return (text_digest if _is_text(path.name) else _digest)(path.read_bytes())


def _known_png_damage(source: Path, target: Path, recorded: str | None, version: int) -> bool:
    """Solo reponer una conversión CRLF→LF inequívoca de la imagen registrada."""
    if not recorded or source.suffix.lower() != ".png" or not source.is_file():
        return False
    original = source.read_bytes()
    if not original.startswith(b"\x89PNG\r\n\x1a\n"):
        return False
    expected = text_digest(original) if version == 1 else _digest(original)
    return recorded == expected and target.read_bytes() == original.replace(b"\r\n", b"\n")


def _encode(files: dict[str, str], version: int = 1) -> bytes:
    return (json.dumps({"version": version, "files": files}, sort_keys=True, indent=2) + "\n").encode()


def prepare_publication(root: Path, stage: Path, manifest: str, *, assets: set[str] | None = None) -> list[str]:
    """Valida propiedad y prepara el manifiesto sin tocar la versión activa."""
    index = root / manifest
    if index.is_symlink():
        raise ValueError("El manifiesto no puede ser un enlace")
    previous = {}
    version = _WEB_VERSION if assets is not None else 1
    prior_version = version
    if index.exists():
        doc = json.loads(index.read_bytes())
        if (not isinstance(doc, dict) or doc.get("version") not in (1, version)
                or not isinstance(doc.get("files"), dict)):
            raise ValueError(f"Manifiesto inválido: {manifest}")
        previous = doc["files"]
        prior_version = doc["version"]

    if assets is not None:
        # En la web los nombres están fijados por el generador, nunca por el manifiesto.
        if previous.keys() - assets:
            raise ValueError("Recurso ajeno al explorador en el manifiesto")
        current = {name: _file_digest(stage / name) for name in assets}
    else:
        current = {p.relative_to(stage).as_posix(): _file_digest(p)
                   for p in stage.rglob("*") if p.is_file()}
    if len({name.casefold() for name in current}) != len(current):
        raise ValueError("Nombres de publicación duplicados")
    changes = []
    for name in sorted(current.keys() | previous.keys()):
        target = _target(root, name, manifest) if assets is None else root / name
        if target.is_symlink() or target.parent.resolve() != target.parent:
            raise ValueError(f"Enlace no permitido en publicación: {name}")
        if target.exists():
            actual = _file_digest(target)
            if actual == current.get(name):
                continue
            # Una huella v1 de binario no acredita sus bytes. Si no coincide con
            # la nueva fuente, conservarlo salvo daño de firma demostrado.
            ambiguous = prior_version == 1 and not _is_text(name)
            if (ambiguous or actual != previous.get(name)) and not _known_png_damage(
                    stage / name, target, previous.get(name), prior_version):
                raise FileExistsError(f"Se conserva el archivo manual o modificado: {name}")
        elif name not in current:
            continue
        changes.append(name)
    data = _encode(current, version)
    if not index.exists() or index.read_bytes() != data:
        (stage / manifest).write_bytes(data)
        changes.append(manifest)

    return changes


def install_changes(root: Path, stage: Path, changes: list[str]) -> None:
    # Primero validar el lote entero. Conservar los originales hasta publicar
    # el manifiesto y restaurar en orden inverso ante un fallo de reemplazo.
    backup = stage / ".previous"
    applied = []
    try:
        for name in changes:
            target = root / name
            target.parent.mkdir(parents=True, exist_ok=True)
            saved = backup / name
            if target.exists():
                saved.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(target, saved)
            if (stage / name).exists():
                (stage / name).replace(target)
            else:
                target.unlink()
            applied.append(name)
    except BaseException:
        try:
            for name in reversed(applied):
                target = root / name
                if (backup / name).exists():
                    os.replace(backup / name, target)
                else:
                    target.unlink(missing_ok=True)
        except OSError as error:
            if backup.exists():
                restore = root / (stage.name + "-recovery")
                backup.rename(restore)
                raise RuntimeError(f"Restauración incompleta. Originales en {restore.name}") from error
            raise
        raise


@contextmanager
def staged_publication(destination: Path, manifest: str):
    if destination.is_symlink():
        raise ValueError("La carpeta de publicación no puede ser un enlace")
    destination.mkdir(parents=True, exist_ok=True)
    root = destination.resolve()
    with tempfile.TemporaryDirectory(prefix=".publish-", dir=root) as temporary:
        stage = Path(temporary)
        yield stage
        install_changes(root, stage, prepare_publication(root, stage, manifest))


def adopt_baseline(project: Path) -> None:
    """Migración inicial explícita para un checkout antiguo, antes del primer build.

    Reconoce solo salidas de HEAD con firma del formato anterior y bytes
    intactos. Nunca adopta archivos sin seguimiento ni modifica publicaciones.
    """
    project = project.resolve()
    for folder, manifest in (("human", GUIDES), ("menu_portable", MENU)):
        root = project / folder
        index = root / manifest
        if index.exists() or not root.exists():
            continue
        if root.resolve() != root:
            raise ValueError("Carpeta de publicación redirigida")
        status, listing = run_tool(["git", "ls-tree", "-rz", "HEAD", "--", folder], project)
        if status != Outcome.OK:
            raise RuntimeError(f"No se pudo leer la publicación de HEAD: {status.name}")
        owned = {}
        for record in listing.split(b"\0"):
            if not record:
                continue
            metadata, filename = record.split(b"\t", 1)
            name = filename.decode("utf8").removeprefix(folder + "/")
            if not _PATTERNS[manifest].fullmatch(name):
                continue
            path = _target(root, name, manifest)
            if not path.is_file():
                continue
            raw = path.read_bytes()
            data = raw.replace(b"\r\n", b"\n")
            # Un checkout anterior puede haber registrado el blob CRLF sin normalización.
            expected = metadata.split()[-1].decode()
            if not any(hashlib.sha1(f"blob {len(b)}\0".encode() + b).hexdigest() == expected
                       for b in (raw, data)):
                raise ValueError(f"Salida local modificada antes de la migración: {name}")
            text = data.decode("utf8")
            if manifest == GUIDES:
                generated = ("<sub>Generado por " in text and "No edites este archivo a mano." in text) or (
                    name.startswith("fichas/") and text.startswith("[🏠 Inicio](../README.md)")
                    and "Referencia descriptiva de seguridad.\n\n[Consultar la ficha original](" in text
                )
            elif name.startswith("REPO_MENU_cats/"):
                generated = " — detalle de repos\n\n> Abre este archivo SOLO" in text
            else:
                generated = text.startswith({
                    "REPO_MENU.md": "# REPO_MENU — Menú portable",
                    "REPO_AREAS.md": "# Categorías y subcategorías prácticas",
                    "REPO_MENU_DATA.json": '{\n  "purpose": "Menú portable de repos',
                }[name])
            if generated:
                owned[name] = text_digest(data)
        with index.open("xb") as output:
            output.write(_encode(owned))
