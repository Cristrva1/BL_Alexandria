"""Certificar localmente un commit limpio antes de publicar main/docs."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def git(*args: str) -> str:
    return subprocess.check_output(
        ["git", *args], cwd=ROOT, text=True, encoding="utf-8", timeout=90,
    ).strip()


def revision() -> tuple[str, str]:
    if git("status", "--porcelain", "--untracked-files=all"):
        raise ValueError("Hay cambios locales. Revisa el estado y valida en un árbol limpio.")
    return git("rev-parse", "HEAD"), git("rev-parse", "HEAD^{tree}")


def run(*args: str) -> None:
    print("›", *args, flush=True)
    env = dict(os.environ, PYTHONUTF8="1", PYTHONIOENCODING="utf-8")
    # La selección de pruebas para publicar no debe depender de filtros del shell.
    env.pop("PYTEST_ADDOPTS", None)
    subprocess.run(args, cwd=ROOT, env=env, check=True, timeout=2700)


def certify(base: str, workers: int = 0) -> dict:
    if not 0 <= workers <= 8:
        raise ValueError("Elige de 0 a 8 procesos.")
    commit, tree = revision()
    base_sha = git("rev-parse", "--verify", "--end-of-options", base + "^{commit}")
    if base_sha == commit:
        raise ValueError("La base ya es el commit actual. Indica el commit anterior a la entrega.")
    run("git", "merge-base", "--is-ancestor", base_sha, commit)
    run("git", "diff", "--check", base_sha, commit)
    run("uv", "sync", "--locked")
    uv = ("uv", "run", "--frozen")
    for area, command in (("guide", "build"), ("menu", "export"), ("web", "build")):
        run(*uv, "repo-intelligence", area, command)
    if revision() != (commit, tree):
        raise ValueError("La revisión cambió durante la generación.")
    pytest = (*uv, "python", "-m", "pytest", "-q")
    if workers:
        run(*pytest, "-n", str(workers), "--dist", "loadfile", "-m", "not serie")
        run(*pytest, "-m", "serie")
    else:
        run(*pytest)
    run(*uv, "python", "scripts/verificar_fichas.py")
    if revision() != (commit, tree):
        raise ValueError("La revisión cambió durante las pruebas.")
    hashes = {}
    for name in ("docs/catalog.json", "docs/index.html"):
        data = (ROOT / name).read_bytes().replace(b"\r\n", b"\n")
        hashes[name] = hashlib.sha256(data).hexdigest()
    return {
        "commit": commit, "tree": tree, "base": base_sha, "sha256_lf": hashes,
        "verified_at": datetime.now(timezone.utc).isoformat(),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", default="origin/main", help="Revisión de main anterior a la entrega.")
    parser.add_argument("--procesos", type=int, default=0, help="0 para la suite completa en serie, 1 a 8 para dividirla.")
    args = parser.parse_args()
    try:
        result = certify(args.base, args.procesos)
    except (ValueError, OSError, subprocess.SubprocessError) as exc:
        raise SystemExit(f"Sin certificado de publicación. {exc}") from exc
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
