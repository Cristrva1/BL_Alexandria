[🏠 Inicio](../README.md) › [🎨 Animación, gráficos y creación 3D](../categorias/26-animacion-graficos-3d.md) › Física y simulación

# 🖥️ vinyl

> Simula un tocadiscos en el navegador con gráficos 3D y controles que muestran cómo la aguja y los surcos cambian el sonido.

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 170 | MIT | JavaScript | 2026-12-18 |

**Ejecución** 🏠 local · **Rol** 🖥️ app · **Setup** 🟢 fácil

**Nivel:** 1 Básico — preparación sencilla; app o instalador listo para usar

**Puntuación de calidad** 42/100 · métricas del 2026-12-18 · [cómo se calcula](../calidad.md)

## ¿Qué es?

Un demostrador de física interactiva con un tocadiscos que se puede explorar en el navegador.

## ¿Qué hace?

Permite ver el surco, ajustar parámetros del tocadiscos y experimentar con pistas incluidas en la demostración.

## ¿Cómo lo hace?

El modelo simula la aguja, el brazo y las imperfecciones de un disco. Un hilo de audio calcula la señal y el navegador dibuja los surcos en 3D.

## ¿Con qué otros repos se combina?

| Repo | Para qué juntarlos | Orden de instalación y cuidados |
|---|---|---|
| [three.js](three-js.md) | Sirve para llevar las ideas de gráficos interactivos a otra escena tridimensional propia. | — |
| [Audacity](audacity.md) | Permite preparar un fragmento de audio propio antes de probarlo en el simulador. | — |
| [FFmpeg](ffmpeg.md) | El repositorio lo requiere al reconstruir los discos incluidos a partir de archivos de audio. | — |

Estado en GitHub: activo · último push 2026-11-08 · licencia declarada MIT (consultado el 2026-12-18).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-12-18); no se instaló ni ejecutó. Fuentes: [1](https://github.com/rauchg/vinyl/blob/main/README.md) · [2](https://vinyl-gl.vercel.app/) · [3](https://github.com/rauchg/vinyl/blob/main/package.json) · [4](https://github.com/rauchg/vinyl/blob/main/LICENSE) · [5](https://github.com/rauchg/vinyl/security/advisories)</sub>

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | Sin clave propia de API de IA en la ruta básica. La demostración funciona sin clave de API ni cuenta. |
| Claude Code | Integración no documentada |
| Codex | Integración no documentada |
| Antigravity | Integración no documentada |
| Modelos locales | La función básica no necesita un modelo. El navegador ejecuta la simulación sin modelo de IA. |
| Coste | Sin pago a un modelo en la ruta básica. Demostración pública gratuita y código MIT. Las grabaciones conservan licencias propias. |
| Equipo | Equipo normal; revisar dependencias. Navegador con WebGL2 y Web Audio. Node.js 22 o posterior para compilar y probar el código. |

El repositorio no documenta integración con Claude Code, Codex o Antigravity.

## Cómo empezar

Aplicación con interfaz. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- Un sistema compatible y una copia de datos o archivos para la primera prueba.

1. Abre la demostración pública en un navegador con WebGL2 y Web Audio.
2. Pulsa Controls para desplegar los ajustes y la vista del surco.
3. Cambia un solo ajuste y observa el valor del control. Si quieres oír el resultado, inicia la reproducción desde la demostración.
4. Si quieres modificar el código, abre la sección Running it del README. La compilación usa Node.js 22 o posterior y la demo pública se consulta directamente.

Comando de entrada seleccionado y presente en la fuente revisada; consulta la instalación completa y sus requisitos. No se ha ejecutado este proyecto.

[Instrucciones originales de instalación](https://github.com/rauchg/vinyl/blob/main/README.md)

[Abrir la web o descarga indicada por el autor](https://vinyl-gl.vercel.app/)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar vinyl para mi objetivo y necesito pasos guiados. Lee https://github.com/rauchg/vinyl/blob/main/README.md. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Abre la demostración y pulsa Controls..

**Qué comprobar:** Aparecen los deslizadores de ajuste y la vista gráfica del surco..

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Mostrar cómo un tocadiscos convierte el movimiento de la aguja en sonido en una clase de física.
- Estudiar un ejemplo de WebGL2 que dibuja una simulación sincronizada con audio.

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| Quieres observar la física de un tocadiscos o estudiar una demostración que combina gráficos y audio en tiempo real. | necesitas una instalación sin cuentas ni dependencias adicionales |

**Limitaciones:** Revisar la versión, la licencia y los requisitos del README. La revisión es documental y no acredita una instalación ejecutada. Si reutilizas una grabación incluida, revisa los créditos y la licencia de esa grabación antes de compartirla.

## Stack y modelos

- **Stack:** JavaScript, package.json
- **Etiquetas:** `simulación` `audio` `webgl` `física`
- **Modo de instalación sugerido:** 📖 **Referencia** — léelo o clónalo; no lo instales de entrada

## Enlaces

- 🐙 GitHub: [rauchg/vinyl](https://github.com/rauchg/vinyl)
- 🌐 Web: <https://vinyl-gl.vercel.app>

## Fuentes y alcance de revisión

Acceso revisado el 2026-12-18. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/rauchg/vinyl/blob/main/README.md)
- [Fuente 2](https://vinyl-gl.vercel.app/)
- [Fuente 3](https://github.com/rauchg/vinyl/blob/main/package.json)
- [Fuente 4](https://github.com/rauchg/vinyl/blob/main/LICENSE)
- [Fuente 5](https://github.com/rauchg/vinyl/security/advisories)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
