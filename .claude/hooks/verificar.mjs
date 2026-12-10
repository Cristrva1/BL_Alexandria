#!/usr/bin/env node
// Stop recibe el evento por stdin. --ci ejecuta los comandos sin usar la caché.
import { createHash, randomUUID } from "node:crypto";
import { createReadStream, lstatSync, mkdirSync, readFileSync, readlinkSync, realpathSync, renameSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { dirname, join, relative, resolve } from "node:path";
import { spawn, spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";
import { parseArgs } from "node:util";

const modoCi = process.argv.includes("--ci");
const raizDelScript = resolve(dirname(fileURLToPath(import.meta.url)), "..", "..");
const inicio = performance.now();
const maxFallosIguales = 2;
const rutaVerificacion = ".claude/verificacion.json";
const ejecutarManual = "El usuario puede consultar el diagnóstico en su terminal con node .claude/hooks/verificar.mjs --ci.";
const esperaGit = 15_000;
const windows = process.platform === "win32";
const ejecutarEnJob = fileURLToPath(new URL("./ejecutar_en_job.py", import.meta.url));

class ErrorVerificacion extends Error {}

function tiempoRestante(plazo) {
  return Math.floor(plazo - performance.now());
}

function pendiente(reason) {
  decision({ continue: false, stopReason: `Verificación pendiente. ${reason}` });
}

function git(raiz, args, plazo, admiteHeadSinCommit = false) {
  const restante = tiempoRestante(plazo);
  const vencido = "Se agotó el tiempo total al consultar Git.";
  if (restante <= 0) throw new ErrorVerificacion(vencido);
  const r = spawnSync("git", args, {
    cwd: raiz, encoding: "utf8", maxBuffer: 256 * 1024 * 1024, timeout: Math.min(restante, esperaGit),
    windowsHide: true,
  });
  if (tiempoRestante(plazo) <= 0) throw new ErrorVerificacion(vencido);
  if (admiteHeadSinCommit && r.status === 1) return "sin-head";
  if (r.status !== 0) {
    const detalle = modoCi ? r.error?.message || r.stderr?.trim() : "";
    throw new ErrorVerificacion(detalle || "No se pudo consultar Git. Comprueba que esté disponible y que la carpeta sea un repositorio.");
  }
  return r.stdout;
}

function raizDeTrabajo(origen, cwd, plazo) {
  const raiz = realpathSync(git(cwd, ["rev-parse", "--show-toplevel"], plazo).trimEnd());
  if (!relative(origen, raiz)) return raiz;
  const comun = directorio => realpathSync(git(directorio, ["rev-parse", "--path-format=absolute", "--git-common-dir"], plazo).trimEnd());
  if (relative(comun(raiz), comun(origen))) {
    throw new ErrorVerificacion("La carpeta activa pertenece a otro repositorio. Comprueba los cambios desde un worktree del proyecto.");
  }
  return raiz;
}

function raizParaCi(origen, plazo) {
  try {
    return raizDeTrabajo(origen, process.cwd(), plazo);
  } catch {
    // También se admite invocar el script por ruta absoluta o desde un archivo
    // exportado sin .git. En esos casos se conserva el proyecto indicado.
    return resolve(origen);
  }
}

function leerConfiguracion(raiz) {
  const ruta = join(raiz, rutaVerificacion);
  let config;
  try {
    config = JSON.parse(readFileSync(ruta, "utf8"));
  } catch (error) {
    const detalle = modoCi ? ` ${error.message}` : "";
    throw new ErrorVerificacion(`No se pudo leer ${rutaVerificacion}.${detalle}`);
  }
  if (!Array.isArray(config?.comandos) || config.comandos.length === 0 ||
      !config.comandos.every(c => typeof c === "string" && c.trim())) {
    throw new ErrorVerificacion(`${rutaVerificacion} requiere una lista no vacía de comandos de texto.`);
  }
  const segundos = config.timeoutSegundos === undefined ? 900 : config.timeoutSegundos;
  if (!Number.isSafeInteger(segundos) || segundos <= 0 || segundos * 1000 > 2_147_483_647) {
    throw new ErrorVerificacion("timeoutSegundos debe ser un entero entre 1 y 2147483.");
  }
  return { comandos: config.comandos, segundos };
}

// El estado incluye HEAD incluso con el árbol limpio. El contenido distingue dos
// ediciones de igual tamaño y fecha. Los enlaces se identifican sin seguirlos.
async function huellaCambios(raiz, plazo) {
  const head = git(raiz, ["rev-parse", "--verify", "--quiet", "HEAD"], plazo, true).trim();
  const estado = git(raiz, ["status", "--porcelain=v1", "-uall", "-z"], plazo);
  const hash = createHash("sha256").update(head).update("\0").update(estado);
  const entradas = estado.split("\0").filter(Boolean);
  for (let i = 0; i < entradas.length; i++) {
    if (performance.now() >= plazo) throw new ErrorVerificacion("Se agotó el tiempo total al identificar los cambios.");
    const ruta = join(raiz, entradas[i].slice(3));
    if (/[RC]/.test(entradas[i].slice(0, 2))) i++; // el registro siguiente es la ruta de origen
    const stat = lstatSync(ruta, { throwIfNoEntry: false });
    if (!stat) continue;
    hash.update(`${stat.mode}\0`);
    if (stat.isFile()) {
      const archivo = createHash("sha256");
      for await (const parte of createReadStream(ruta)) {
        if (performance.now() >= plazo) throw new ErrorVerificacion("Se agotó el tiempo total al leer los archivos cambiados.");
        archivo.update(parte);
      }
      hash.update(archivo.digest());
    } else if (stat.isSymbolicLink()) {
      hash.update(readlinkSync(ruta)).update("\0");
    } else {
      hash.update(`${stat.mtimeMs}\0`);
    }
  }
  return hash.digest("hex");
}

function rutaCache(raiz) {
  const clave = process.platform === "win32" ? raiz.toLowerCase() : raiz;
  const id = createHash("sha256").update(clave).digest("hex");
  const uid = process.getuid?.();
  const subdir = uid === undefined ? "claude-lab-verificacion" : `claude-lab-verificacion-${uid}`;
  const dir = join(tmpdir(), subdir);
  mkdirSync(dir, { recursive: true, mode: 0o700 });
  const stat = lstatSync(dir);
  if (!stat.isDirectory() || (uid !== undefined && (stat.uid !== uid || (stat.mode & 0o077)))) {
    throw new ErrorVerificacion("La caché temporal de Stop requiere un directorio privado.");
  }
  return join(dir, `${id}.json`);
}

function leerCache(ruta) {
  try {
    return JSON.parse(readFileSync(ruta, "utf8")) ?? {};
  } catch {
    return {};
  }
}

function guardarCache(ruta, registro) {
  const temporal = `${ruta}.${randomUUID()}.tmp`;
  try {
    writeFileSync(temporal, JSON.stringify(registro), { mode: 0o600, flag: "wx" });
    renameSync(temporal, ruta);
  } finally {
    rmSync(temporal, { force: true });
  }
}

// En Windows, cerrar el proceso auxiliar cierra el Job Object del shell.
function terminarComando(hijo) {
  if (!hijo.pid) return;
  if (windows) {
    hijo.kill("SIGKILL");
    return;
  }
  try {
    process.kill(-hijo.pid, "SIGKILL");
  } catch (error) {
    if (error.code !== "ESRCH") throw error;
  }
}

function ejecutar(comando, numero, raiz, plazo) {
  const restante = tiempoRestante(plazo);
  const nombre = modoCi ? comando : `la comprobación ${numero}`;
  const vencido = () => new ErrorVerificacion(`Se agotó el tiempo total de verificación al ejecutar ${nombre}.`);
  if (restante <= 0) throw vencido();
  if (modoCi) process.stdout.write(`\n$ ${comando}\n`);
  return new Promise((cumplir, rechazar) => {
    const opciones = {
      cwd: raiz, shell: !windows, windowsHide: true, detached: !windows,
      stdio: modoCi ? ["ignore", "inherit", "inherit"] : "ignore",
    };
    const hijo = windows
      ? spawn("python", ["-I", ejecutarEnJob, comando], opciones)
      : spawn(comando, opciones);
    const reloj = setTimeout(() => {
      try {
        terminarComando(hijo);
        rechazar(vencido());
      } catch (error) {
        rechazar(error);
      } finally {
        hijo.unref();
      }
    }, restante);
    hijo.once("error", error => {
      clearTimeout(reloj);
      rechazar(modoCi ? error : new ErrorVerificacion(`No se pudo iniciar ${nombre}.`));
    });
    hijo.once("close", (codigo, señal) => {
      clearTimeout(reloj);
      if (codigo === 0) cumplir();
      else rechazar(new ErrorVerificacion(`Falló ${nombre} (${señal ?? codigo}).`));
    });
  });
}

function decision(datos) {
  process.stdout.write(`${JSON.stringify(datos)}\n`);
}

async function main() {
  const { values } = parseArgs({ options: { ci: { type: "boolean" }, "limite-stop": { type: "string" } } });
  const entrada = modoCi ? {} : JSON.parse(readFileSync(0, "utf8") || "{}");
  const limite = values["limite-stop"] === undefined ? 2_147_483 : Number(values["limite-stop"]);
  if (!Number.isSafeInteger(limite) || limite <= 0 || limite > 2_147_483) {
    throw new ErrorVerificacion("--limite-stop debe ser un entero entre 1 y 2147483.");
  }
  const plazoStop = inicio + limite * 1000;
  const origen = process.env.CLAUDE_PROJECT_DIR || raizDelScript;
  // Solo un worktree del proyecto puede proporcionar comandos para Stop.
  const raiz = modoCi ? raizParaCi(origen, plazoStop) : raizDeTrabajo(origen, entrada.cwd ?? origen, plazoStop);
  const { comandos, segundos } = leerConfiguracion(raiz);
  const plazo = Math.min(inicio + segundos * 1000, plazoStop);

  let cache, huella, fallos = 0;
  const sesion = typeof entrada.session_id === "string"
    ? createHash("sha256").update(entrada.session_id).digest("hex")
    : null;
  if (!modoCi) {
    cache = rutaCache(raiz);
    huella = await huellaCambios(raiz, plazo);
    const previo = leerCache(cache);
    if (previo.huella === huella) {
      if (previo.fallos === 0) return;
      if (entrada.stop_hook_active && sesion && previo.sesion === sesion) {
        fallos = previo.fallos;
        if (fallos >= maxFallosIguales) {
          pendiente("Las comprobaciones fallaron dos veces con los mismos archivos.");
          return;
        }
      }
    }
  }

  try {
    for (const [i, comando] of comandos.entries()) await ejecutar(comando, i + 1, raiz, plazo);
    if (!modoCi && huella !== await huellaCambios(raiz, plazo)) {
      throw new ErrorVerificacion("Los archivos o el commit cambiaron durante las pruebas. Vuelve a verificar el estado actual.");
    }
  } catch (error) {
    if (modoCi) throw error;
    guardarCache(cache, { huella, fallos: fallos + 1, sesion });
    const motivo = error instanceof ErrorVerificacion ? error.message : "Falló la verificación.";
    decision({ decision: "block", reason: `${motivo} ${ejecutarManual}` });
    return;
  }
  if (!modoCi) guardarCache(cache, { huella, fallos: 0 });
}

main().catch(error => {
  if (modoCi) {
    process.stderr.write(`${error.message}\n`);
    process.exitCode = 1;
    return;
  }
  const motivo = error instanceof ErrorVerificacion ? error.message : "El hook no pudo iniciar o registrar la verificación.";
  pendiente(`${motivo} ${ejecutarManual}`);
});
