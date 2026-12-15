"""Ejecución acotada de herramientas locales. Nunca registra stderr ni reintenta."""
from __future__ import annotations

import os
import signal
import shutil
import subprocess
import tempfile
import threading
import time
from dataclasses import dataclass
from enum import IntEnum
from pathlib import Path
from typing import Callable


class Outcome(IntEnum):
    OK = 0
    FAILED = 1
    TIMEOUT = 124
    TOO_LARGE = 125
    INCOMPLETE = 126
    MISSING = 127


@dataclass(frozen=True)
class Limits:
    seconds: int
    max_bytes: int

    @classmethod
    def load(cls) -> "Limits":
        def number(name: str, default: int) -> int:
            raw = os.getenv(name, str(default))
            if not raw.isascii() or not raw.isdigit() or len(raw) > 10 or not 0 < int(raw) <= 2**31 - 1:
                raise ValueError(f"{name} debe ser un entero positivo de 32 bits")
            return int(raw)

        return cls(number("REPO_TOOL_TIMEOUT_SECONDS", 300), number("REPO_TOOL_MAX_BYTES", 64 * 1024**2))


def _stop(proc: subprocess.Popen) -> None:
    # Las herramientas Node pueden ejecutar procesos hijos desde un wrapper.
    try:
        if os.name == "nt":
            subprocess.run([os.path.join(os.environ["SystemRoot"], "System32", "taskkill.exe"), "/PID", str(proc.pid), "/T", "/F"], timeout=5,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        else:
            os.killpg(proc.pid, signal.SIGKILL)
    except (OSError, subprocess.TimeoutExpired):
        pass
    if proc.poll() is None:
        proc.kill()
    proc.wait(timeout=5)


def run_tool(args: list[str], cwd: Path, *, artifact: Path | None = None,
             limits: Limits | None = None) -> tuple[Outcome, bytes]:
    """Limita stdout y cada artefacto por separado. Descarta la salida de error."""
    limits = limits or Limits.load()
    try:
        command = [shutil.which(args[0]) or args[0], *args[1:]] if os.name == "nt" else args
        proc = subprocess.Popen(command, cwd=cwd, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                                stderr=subprocess.DEVNULL, start_new_session=os.name != "nt",
                                env={**os.environ, "GIT_TERMINAL_PROMPT": "0"})
    except FileNotFoundError:
        return Outcome.MISSING, b""
    except OSError:
        return Outcome.FAILED, b""

    output = bytearray()
    done = threading.Event()

    def drain():
        with proc.stdout as stream:
            while len(output) <= limits.max_bytes:
                chunk = stream.read1(min(65536, limits.max_bytes + 1 - len(output)))
                if not chunk:
                    break
                output.extend(chunk)
        done.set()

    threading.Thread(target=drain, daemon=True).start()
    deadline = time.monotonic() + limits.seconds
    try:
        while True:
            if len(output) > limits.max_bytes or (
                artifact and artifact.exists() and artifact.stat().st_size > limits.max_bytes
            ):
                return Outcome.TOO_LARGE, b""
            if done.is_set() and proc.poll() is not None:
                break
            left = deadline - time.monotonic()
            if left <= 0:
                return Outcome.TIMEOUT, b""
            try:
                proc.wait(timeout=min(left, 0.05))
            except subprocess.TimeoutExpired:
                continue
            done.wait(timeout=min(left, 0.05))
        if len(output) > limits.max_bytes or (artifact and artifact.exists() and artifact.stat().st_size > limits.max_bytes):
            return Outcome.TOO_LARGE, b""
        if proc.returncode:
            return Outcome.FAILED, b""
        if artifact and (artifact.is_symlink() or not artifact.is_file() or not artifact.stat().st_size):
            return Outcome.INCOMPLETE, b""
        return Outcome.OK, bytes(output)
    except OSError:
        return Outcome.FAILED, b""
    finally:
        if proc.poll() is None or not done.is_set():
            _stop(proc)


def produce_artifact(output: Path, command: Callable[[Path], list[str]], cwd: Path) -> Outcome:
    """Conserva la última versión válida si la nueva falla o excede el límite."""
    limits = Limits.load()
    output = output.absolute()
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.parent) as temporary:
        staged = Path(temporary) / output.name
        status, _ = run_tool(command(staged), cwd, artifact=staged, limits=limits)
        if status == Outcome.OK:
            staged.replace(output)
        return status
