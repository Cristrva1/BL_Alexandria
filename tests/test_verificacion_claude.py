"""Pruebas de las entradas Stop y --ci con repositorios y comandos sintéticos."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import time

import pytest


ROOT = Path(__file__).resolve().parents[1]
REGISTRO = json.loads((ROOT / ".claude/settings.json").read_text(encoding="utf8"))["hooks"]["Stop"][0]["hooks"][0]
HOOK = ".claude/hooks/verificar.mjs"
CONTROL = """
const fs = require('node:fs');
const modo = process.argv[2];
function anotar(paso) {
  fs.appendFileSync(process.env.REGISTRO_PRUEBA, JSON.stringify([process.cwd(), modo, paso]) + '\\n');
}
anotar('inicio');
if (modo === 'espera') {
  setTimeout(() => anotar('fin'), 4000);
} else if (modo === 'largo') {
  const duracion = Number(process.argv[3]) * 1000;
  fs.writeFileSync(process.env.REGISTRO_PRUEBA + '.fin', String(Date.now() + duracion));
  setTimeout(() => anotar('fin'), duracion);
} else if (modo === 'editar') {
  fs.writeFileSync('estado.txt', 'cambio durante la prueba');
} else if (fs.readFileSync('estado.txt', 'utf8') !== 'ok') {
  console.error('La muestra sigue fallando');
  process.exitCode = 1;
}
"""


def git(repo, *args):
    env = {**os.environ, "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1"}
    subprocess.run(
        ["git", "-c", "user.name=Prueba", "-c", "user.email=prueba@example.invalid", *args],
        cwd=repo, env=env, check=True, capture_output=True,
    )


def configurar(repo, comandos, segundos=45):
    (repo / ".claude/verificacion.json").write_text(
        json.dumps({"comandos": comandos, "timeoutSegundos": segundos}), encoding="utf8"
    )


@pytest.fixture(scope="module")
def repositorio_base(tmp_path_factory):
    """Crea una vez el repositorio de muestra; cada prueba recibe una copia independiente."""
    repo = tmp_path_factory.mktemp("plantilla") / "origen con espacios"
    (repo / ".claude/hooks").mkdir(parents=True)
    shutil.copy2(ROOT / HOOK, repo / HOOK)
    job = Path(HOOK).with_name("ejecutar_en_job.py")
    shutil.copy2(ROOT / job, repo / job)
    (repo / "control.cjs").write_text(CONTROL, encoding="utf8")
    (repo / "estado.txt").write_text("ok", encoding="utf8")
    configurar(repo, ["node control.cjs origen"])
    git(repo, "init", "-q")
    git(repo, "add", ".")
    git(repo, "commit", "-qm", "Base de prueba")
    return repo


@pytest.fixture
def proyecto(tmp_path, repositorio_base):
    repo = tmp_path / repositorio_base.name
    shutil.copytree(repositorio_base, repo)
    (tmp_path / "cache").mkdir()
    return repo


def invocar(proyecto, *, cwd=None, continuacion=False, sesion="uno", ci=False, limite=None, timeout=75):
    temporal = proyecto.parent / "cache"
    env = {
        **os.environ,
        "LC_ALL": "C", "PYTHONUTF8": "1",
        "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1",
        "CLAUDE_PROJECT_DIR": str(proyecto),
        "REGISTRO_PRUEBA": str(proyecto.parent / "ejecuciones.jsonl"),
        "TMP": str(temporal), "TEMP": str(temporal), "TMPDIR": str(temporal),
    }
    cwd = cwd or proyecto
    args = [arg.replace("${CLAUDE_PROJECT_DIR}", str(proyecto)) for arg in REGISTRO["args"]]
    if ci:
        args = [args[0], "--ci"]
    elif limite is not None:
        args = [args[0], f"--limite-stop={limite}"]
    evento = {"hook_event_name": "Stop", "cwd": str(cwd), "session_id": sesion, "stop_hook_active": continuacion}
    return subprocess.run(
        [REGISTRO["command"], *args], cwd=cwd, env=env, input=json.dumps(evento),
        capture_output=True, text=True, encoding="utf8", timeout=timeout,
    )


def ejecuciones(proyecto):
    ruta = proyecto.parent / "ejecuciones.jsonl"
    return [json.loads(fila) for fila in ruta.read_text(encoding="utf8").splitlines()] if ruta.exists() else []


def bloqueo(resultado):
    assert resultado.returncode == 0, resultado.stderr
    mensaje = json.loads(resultado.stdout)
    assert mensaje["decision"] == "block"
    return mensaje["reason"]


def pendiente(resultado):
    assert resultado.returncode == 0 and not resultado.stderr
    mensaje = json.loads(resultado.stdout)
    assert mensaje["continue"] is False
    assert "Verificación pendiente" in mensaje["stopReason"]
    return mensaje["stopReason"]


def aprobado(resultado):
    assert resultado.returncode == 0, resultado.stderr
    assert not resultado.stdout.strip()


def test_stop_usa_checkout_y_configuracion_del_evento(proyecto):
    activo = proyecto.parent / "checkout con espacios"
    git(proyecto, "worktree", "add", "-q", "--detach", str(activo), "HEAD")
    subdir = activo / "subdirectorio"
    subdir.mkdir()
    configurar(activo, ["node control.cjs activo"])
    (activo / "estado.txt").write_text("falla", encoding="utf8")

    aprobado(invocar(proyecto))
    assert "Falló la comprobación 1" in bloqueo(invocar(proyecto, cwd=subdir))
    aprobado(invocar(proyecto))
    assert ejecuciones(proyecto) == [[str(proyecto), "origen", "inicio"], [str(activo), "activo", "inicio"]]
    assert invocar(proyecto, cwd=subdir, ci=True).returncode == 1
    assert ejecuciones(proyecto)[-1] == [str(activo), "activo", "inicio"]


def test_stop_en_un_repositorio_ajeno_no_ejecuta_su_configuracion(proyecto):
    ajeno = proyecto.parent / "repositorio independiente"
    git(proyecto, "clone", "-q", ".", str(ajeno))
    assert "otro repositorio" in pendiente(invocar(proyecto, cwd=ajeno))
    assert not ejecuciones(proyecto)


def test_stop_revisa_ediciones_despues_de_un_fallo(proyecto):
    estado = proyecto / "estado.txt"
    estado.write_text("mal1", encoding="utf8")
    bloqueo(invocar(proyecto))
    stat = estado.stat()
    estado.write_text("mal2", encoding="utf8")
    os.utime(estado, ns=(stat.st_atime_ns, stat.st_mtime_ns))
    bloqueo(invocar(proyecto, continuacion=True))
    estado.write_text("ok", encoding="utf8")
    aprobado(invocar(proyecto, continuacion=True))
    aprobado(invocar(proyecto))
    assert len(ejecuciones(proyecto)) == 3


def test_fallo_identico_acota_reintentos_y_otra_sesion_puede_revisar(proyecto):
    (proyecto / "estado.txt").write_text("falla", encoding="utf8")
    bloqueo(invocar(proyecto))
    bloqueo(invocar(proyecto, continuacion=True))
    repetido = invocar(proyecto, continuacion=True)
    aviso = json.loads(repetido.stdout)
    assert repetido.returncode == 0 and aviso["continue"] is False and "pendiente" in aviso["stopReason"]
    assert len(ejecuciones(proyecto)) == 2
    bloqueo(invocar(proyecto, sesion="dos"))
    assert len(ejecuciones(proyecto)) == 3


def test_stop_comprueba_un_nuevo_commit_con_arbol_limpio(proyecto):
    aprobado(invocar(proyecto))
    aprobado(invocar(proyecto))
    (proyecto / "estado.txt").write_text("falla", encoding="utf8")
    git(proyecto, "commit", "-qam", "Cambio que falla")
    bloqueo(invocar(proyecto))
    assert invocar(proyecto, ci=True).returncode == 1
    assert len(ejecuciones(proyecto)) == 3


def test_estado_modificado_durante_la_comprobacion_queda_pendiente(proyecto):
    configurar(proyecto, ["node control.cjs editar"])
    assert "cambiaron durante las pruebas" in bloqueo(invocar(proyecto))
    configurar(proyecto, ["node control.cjs normal"])
    assert "Falló la comprobación 1" in bloqueo(invocar(proyecto, continuacion=True))


def test_ci_repite_la_verificacion_aunque_stop_haya_aprobado(proyecto):
    aprobado(invocar(proyecto))
    for _ in range(2):
        assert invocar(proyecto, ci=True).returncode == 0
    assert len(ejecuciones(proyecto)) == 3


@pytest.mark.parametrize("contenido", [
    None, "{", '{"comandoss":["node control.cjs"]}', '{"comandos":[]}',
    '{"comandos":["node control.cjs",42]}', '{"comandos":[" "]}',
    '{"comandos":["node control.cjs"],"timeoutSegundos":0}',
    '{"comandos":["node control.cjs"],"timeoutSegundos":null}',
], ids=["ausente", "json-invalido", "clave-incorrecta", "lista-vacia", "tipo", "comando-en-blanco", "plazo-cero", "plazo-nulo"])
def test_configuracion_invalida_falla_antes_de_ejecutar(proyecto, contenido):
    config = proyecto / ".claude/verificacion.json"
    if contenido is None:
        config.unlink()
    else:
        config.write_text(contenido, encoding="utf8")
    assert pendiente(invocar(proyecto))
    assert pendiente(invocar(proyecto, continuacion=True))
    ci = invocar(proyecto, ci=True)
    assert ci.returncode == 1 and ci.stderr.strip()
    assert not ejecuciones(proyecto)


def test_stop_bloquea_sin_reenviar_diagnosticos_al_modelo(proyecto):
    (proyecto / "lectura.py").write_text(
        "from pathlib import Path\n"
        "print('contenido-privado-de-prueba', flush=True)\n"
        "Path('muestra-ausente.txt').read_text()\n", encoding="utf8",
    )
    configurar(proyecto, [f'"{sys.executable}" lectura.py'])
    stop = invocar(proyecto)
    assert "Falló la comprobación 1" in bloqueo(stop)
    assert not stop.stderr and "contenido-privado-de-prueba" not in stop.stdout
    assert "muestra-ausente.txt" not in stop.stdout
    manual = invocar(proyecto, ci=True)
    assert manual.returncode == 1 and "contenido-privado-de-prueba" in manual.stdout
    assert "FileNotFoundError" in manual.stderr and "muestra-ausente.txt" in manual.stderr


def test_git_ignora_la_configuracion_local_y_los_worktrees_de_claude(proyecto):
    # Se aplica el .gitignore real y se crean datos ficticios después de la primera ejecución.
    (proyecto / ".gitignore").write_bytes((ROOT / ".gitignore").read_bytes())
    aprobado(invocar(proyecto))
    for ruta in ("secrets/ficticio", ".claude/settings.local.json", "CLAUDE.local.md",
                 ".claude/worktrees/privado/muestra.txt"):
        archivo = proyecto / ruta
        archivo.parent.mkdir(parents=True, exist_ok=True)
        archivo.write_text("dato de prueba", encoding="utf8")
    aprobado(invocar(proyecto))
    assert len(ejecuciones(proyecto)) == 1


@pytest.mark.serie  # mide un plazo real; la carga en paralelo lo alteraría (ADR-0001)
def test_plazo_total_interrumpe_el_comando_antes_del_limite_del_host(proyecto):
    limite = int(next(arg.split("=")[1] for arg in REGISTRO["args"] if arg.startswith("--limite-stop=")))
    assert 0 < limite < REGISTRO["timeout"]
    # Ambos comandos caben por separado en el plazo, pero no juntos. En Windows
    # el fixture también da margen para iniciar Git, Python y el shell.
    plazo = 40 if os.name == "nt" else 12
    duracion = plazo - 1
    configurar(proyecto, ["node control.cjs espera", f"node control.cjs largo {duracion}"], segundos=90)
    motivo = bloqueo(invocar(proyecto, limite=plazo, timeout=plazo + 25))
    assert "tiempo total" in motivo and "comprobación 2" in motivo
    # Espera hasta que el nieto habría dejado su marca si hubiese sobrevivido.
    marca = proyecto.parent / "ejecuciones.jsonl.fin"
    fin_esperado = int(marca.read_text(encoding="utf8")) / 1000
    time.sleep(max(0, fin_esperado - time.time()) + 1)
    pasos = [fila[1:] for fila in ejecuciones(proyecto)]
    assert pasos == [["espera", "inicio"], ["espera", "fin"], ["largo", "inicio"]]
