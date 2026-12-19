from __future__ import annotations

import json
import tempfile
from contextlib import contextmanager
from pathlib import Path
from typing import Any

import yaml
from filelock import FileLock


def ensure_parent(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)


def read_json(path: Path, default: Any) -> Any:
    if not path.exists():
        return default
    return json.loads(path.read_text(encoding="utf-8"))


def replace_bytes(path: Path, data: bytes) -> None:
    """Instala un artefacto completo sin truncar la última copia si falla."""
    ensure_parent(path)
    with tempfile.TemporaryDirectory(prefix=".staged-", dir=path.parent) as tmp:
        staged = Path(tmp) / "data"
        staged.write_bytes(data)
        staged.replace(path)


def write_json(path: Path, data: Any) -> None:
    ensure_parent(path)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")


def read_yaml(path: Path, default: Any) -> Any:
    if not path.exists():
        return default
    return yaml.safe_load(path.read_text(encoding="utf-8")) or default


def write_yaml(path: Path, data: Any) -> None:
    ensure_parent(path)
    path.write_text(yaml.safe_dump(data, sort_keys=False, allow_unicode=True), encoding="utf-8", newline="\n")


class RecoveryRequired(ValueError):
    """Una consulta debe dejar el lote intacto hasta la siguiente escritura."""


@contextmanager
def catalog_update(root: Path, *, recover: bool = True):
    """Serialize catalog writers and finish any previously prepared batch."""
    root = root.resolve()
    # El lote es común a todos los escritores, incluso si usan TEMP distintos.
    # En Unix el inode puede persistir. .gitignore ya reserva data/.alta-*.
    lock_path = root / "data" / ".alta-catalogo.lock"
    if lock_path.parent.resolve() != lock_path.parent or lock_path.is_symlink():
        raise ValueError("Bloqueo de catálogo redirigido")
    lock = FileLock(lock_path, is_singleton=True)
    with lock:
        pending = root / "data" / ".alta-pendiente"
        if pending.exists():
            if not recover:
                raise RecoveryRequired("Lote pendiente de recuperación. Abre el catálogo antes de consultar.")
            _finish_batch(root, pending)
        yield


def _finish_batch(root: Path, pending: Path) -> None:
    # A missing staged file has already been replaced. Retry the remaining files.
    manifest = pending / "archivos.json"
    if manifest.exists():
        for i, name in enumerate(json.loads(manifest.read_text(encoding="utf8"))):
            target = (root / name).resolve()
            target.relative_to(root)
            staged = pending / str(i)
            if staged.exists():
                target.parent.mkdir(parents=True, exist_ok=True)
                staged.replace(target)
        manifest.unlink()
    pending.rmdir()


def write_catalog_batch(root: Path, documents: dict[Path, dict]) -> None:
    """Stage a validated batch together on the same filesystem before replacing files."""
    root = root.resolve()
    directory = root / "data"
    directory.mkdir(exist_ok=True)
    pending = directory / ".alta-pendiente"
    with tempfile.TemporaryDirectory(prefix=".alta-", dir=directory) as temporary:
        stage = Path(temporary)
        names = []
        for i, (path, document) in enumerate(documents.items()):
            target = path.resolve()
            names.append(target.relative_to(root).as_posix())
            if target.exists() and not target.is_file():
                raise ValueError(f"El destino del lote debe ser un archivo: {target}")
            indent = 2 if names[-1].startswith("reports/") else 1
            (stage / str(i)).write_text(json.dumps(document, ensure_ascii=False, indent=indent) + "\n", encoding="utf8", newline="\n")
        (stage / "archivos.json").write_text(json.dumps(names), encoding="utf8", newline="\n")
        stage.rename(pending)
    _finish_batch(root, pending)
