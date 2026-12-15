"""Pruebas de Preview con árboles de documentos y puertos sintéticos."""
from contextlib import ExitStack, contextmanager
import http.client
import json
import os
from pathlib import Path
import runpy
import shutil
import socket
import subprocess
import time
from unittest.mock import patch

import pytest


ROOT = Path(__file__).resolve().parents[1]
CONFIG = json.loads((ROOT / ".claude/launch.json").read_text(encoding="utf8"))["configurations"][0]
SCRIPT = CONFIG["runtimeArgs"][0]


def preparar_checkout(raiz, contenido):
    (raiz / "scripts").mkdir(parents=True)
    shutil.copy2(ROOT / SCRIPT, raiz / SCRIPT)
    docs = raiz / "docs"
    docs.mkdir()
    (docs / "index.html").write_bytes(contenido)
    return docs


def consultar(puerto, ruta, metodo="GET"):
    conexion = http.client.HTTPConnection("127.0.0.1", puerto, timeout=1)
    try:
        conexion.request(metodo, ruta)
        respuesta = conexion.getresponse()
        return respuesta.status, respuesta.read()
    finally:
        conexion.close()


@contextmanager
def vista(raiz, puerto):
    proceso = subprocess.Popen(
        [CONFIG["runtimeExecutable"], *CONFIG["runtimeArgs"]], cwd=raiz,
        env={**os.environ, "PORT": str(puerto)}, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE,
    )
    try:
        limite = time.monotonic() + 25
        while time.monotonic() < limite:
            if proceso.poll() is not None:
                raise AssertionError(proceso.stderr.read().decode(errors="replace"))
            try:
                consultar(puerto, "/")
            except OSError:
                time.sleep(0.05)
            else:
                break
        else:
            raise AssertionError("El servidor no respondió en el puerto asignado")
        yield
    finally:
        proceso.terminate()
        proceso.wait(timeout=15)
        proceso.stderr.close()


def puertos_disponibles(cantidad):
    with ExitStack() as recursos:
        sockets = [recursos.enter_context(socket.socket()) for _ in range(cantidad)]
        for puerto in sockets:
            puerto.bind(("127.0.0.1", 0))
        return [puerto.getsockname()[1] for puerto in sockets]


@pytest.mark.serie  # reserva puertos libres y los reabre (ADR-0001)
def test_vistas_aisladas_sirven_sus_docs_en_dos_puertos(tmp_path):
    primero, segundo = tmp_path / "checkout uno", tmp_path / "checkout dos"
    preparar_checkout(primero, b"vista uno")
    preparar_checkout(segundo, b"vista dos")
    assert CONFIG["autoPort"] is True
    puerto_a, puerto_b = puertos_disponibles(2)

    with vista(primero, puerto_a), vista(segundo, puerto_b):
        assert consultar(puerto_a, "/") == (200, b"vista uno")
        assert consultar(puerto_b, "/") == (200, b"vista dos")


def enlazar_directorio(origen, destino):
    if os.name == "nt":
        subprocess.run(
            ["cmd.exe", "/d", "/c", "mklink", "/J", str(origen), str(destino)],
            check=True, capture_output=True,
        )
    else:
        origen.symlink_to(destino, target_is_directory=True)


@pytest.mark.serie  # reserva un puerto libre y lo reabre (ADR-0001)
def test_vista_no_expone_archivos_privados_listados_o_enlaces_afuera(tmp_path):
    docs = preparar_checkout(tmp_path, b"indice publico")
    fuera = tmp_path / "fuera"
    fuera.mkdir()
    (fuera / "ficticio.txt").write_bytes(b"contenido privado ficticio")
    (docs / ".env.local").write_bytes(b"contenido privado ficticio")
    (docs / "secrets").mkdir()
    (docs / "secrets/ficticio.txt").write_bytes(b"contenido privado ficticio")
    (docs / "sin-indice").mkdir()
    enlazar_directorio(docs / "enlace", fuera)
    puerto, = puertos_disponibles(1)

    with vista(tmp_path, puerto):
        assert consultar(puerto, "/") == (200, b"indice publico")
        for ruta in ("/.env.local", "/secrets/ficticio.txt", "/enlace/ficticio.txt",
                     "/sin-indice/", "/%2e%2e/fuera/ficticio.txt"):
            codigo, cuerpo = consultar(puerto, ruta)
            assert codigo == 404 and b"contenido privado ficticio" not in cuerpo, ruta
            assert consultar(puerto, ruta, metodo="HEAD") == (404, b"")


def test_vista_previa_conserva_el_puerto_predeterminado(tmp_path, monkeypatch):
    preparar_checkout(tmp_path, b"vista")
    monkeypatch.delenv("PORT", raising=False)
    with patch("http.server.ThreadingHTTPServer") as servidor:
        runpy.run_path(str(tmp_path / SCRIPT), run_name="__main__")
    assert servidor.call_args.args[0] == ("127.0.0.1", CONFIG["port"])


def test_vista_previa_rechaza_un_puerto_invalido(tmp_path):
    preparar_checkout(tmp_path, b"vista")
    proceso = subprocess.run(
        [CONFIG["runtimeExecutable"], *CONFIG["runtimeArgs"]], cwd=tmp_path,
        env={**os.environ, "PORT": "65536"}, capture_output=True, text=True, timeout=20,
    )
    assert proceso.returncode != 0 and "PORT" in proceso.stderr
