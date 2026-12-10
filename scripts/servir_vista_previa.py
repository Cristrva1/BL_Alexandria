"""Sirve docs/ en el puerto asignado por Claude Desktop."""

import os
from functools import partial
from http import HTTPStatus
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


class VistaPrevia(SimpleHTTPRequestHandler):
    def ruta_publica(self, ruta: Path) -> bool:
        raiz = Path(self.directory)
        try:
            relativas = (ruta.relative_to(raiz), ruta.resolve().relative_to(raiz))
        except (OSError, RuntimeError, ValueError):
            return False
        return all(
            nombre.casefold() != "secrets"
            and (not nombre.startswith(".") or nombre == ".nojekyll")
            and not nombre.casefold().endswith((".env", ".pem", ".key"))
            for relativa in relativas for nombre in relativa.parts
        )

    def send_head(self):
        ruta = Path(self.translate_path(self.path))
        if self.ruta_publica(ruta):
            # La clase base abre el índice de un directorio sin traducir otra URL.
            indices = (ruta / "index.html", ruta / "index.htm")
            if not ruta.is_dir() or all(self.ruta_publica(indice) for indice in indices):
                return super().send_head()
        self.send_error(HTTPStatus.NOT_FOUND)
        return None

    def list_directory(self, path):
        self.send_error(HTTPStatus.NOT_FOUND)
        return None

    def log_message(self, format, *args):
        # El proceso se ejecuta dentro de Preview. Evita volcar URLs a su salida.
        pass


def main() -> None:
    valor = os.environ.get("PORT", "8765")
    if not (valor.isascii() and valor.isdecimal() and len(valor) <= 5 and 1 <= int(valor) <= 65535):
        raise SystemExit("PORT debe ser un entero entre 1 y 65535.")
    directorio = Path(__file__).resolve().parents[1] / "docs"
    if not directorio.is_dir() or directorio.resolve() != directorio:
        raise SystemExit("La vista previa requiere un directorio docs real en el proyecto.")
    handler = partial(VistaPrevia, directory=str(directorio))
    with ThreadingHTTPServer(("127.0.0.1", int(valor)), handler) as servidor:
        servidor.serve_forever()


if __name__ == "__main__":
    main()
