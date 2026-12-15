"""Fixtures compartidas por varias pruebas."""
from __future__ import annotations

import hashlib
import os
import shutil
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def _enlazar_o_copiar(origen: str, destino: str) -> str:
    try:
        os.link(origen, destino)
    except OSError:  # otro sistema de archivos o sin soporte de enlaces duros
        shutil.copy2(origen, destino)
    return destino


@pytest.fixture(scope="session")
def enlazar_carpeta(tmp_path_factory):
    """Devuelve ``enlazar(rel, destino)``, que pone en ``destino`` la carpeta ``rel`` del repo.

    En Windows, el antivirus analiza cada archivo nuevo la primera vez que alguien lo lee, y
    con cientos de archivos por prueba ese análisis domina el tiempo. La carpeta se copia y se
    lee una sola vez por sesión; cada prueba recibe enlaces duros a esa copia ya analizada.

    Solo vale para carpetas que nadie modifica en el sitio. El código las reescribe con
    reemplazo atómico (``os.replace``, ``write_catalog_batch``), que sustituye el enlace y deja
    intacta la copia compartida. Al cerrar la sesión se comprueba que ningún archivo compartido
    cambió de contenido.
    """
    base = tmp_path_factory.mktemp("carpetas-compartidas")
    plantillas: dict[str, Path] = {}
    huellas: dict[Path, bytes] = {}

    def enlazar(rel: str, destino: Path) -> Path:
        if rel not in plantillas:
            plantilla = base / rel
            shutil.copytree(ROOT / rel, plantilla)
            for archivo in plantilla.rglob("*"):
                if archivo.is_file():
                    # Leerlo aquí hace que el antivirus lo analice una sola vez.
                    huellas[archivo] = hashlib.sha256(archivo.read_bytes()).digest()
            plantillas[rel] = plantilla
        destino.parent.mkdir(parents=True, exist_ok=True)
        shutil.copytree(plantillas[rel], destino, copy_function=_enlazar_o_copiar)
        return destino

    yield enlazar
    cambiados = [str(ruta.relative_to(base)) for ruta, huella in huellas.items()
                 if hashlib.sha256(ruta.read_bytes()).digest() != huella]
    assert not cambiados, (
        "Un archivo enlazado se escribió en el sitio y alteró la copia compartida; "
        f"reescríbelo con os.replace o write_catalog_batch: {cambiados[:5]}")
