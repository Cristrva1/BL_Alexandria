[🏠 Inicio](../README.md) › [🎬 Editar, grabar y generar video](../categorias/12-audio-voz-video.md) › Edición, grabación y subtítulos

# 🖥️ Auto-Editor

> Corta de forma automática los silencios o tramos sin movimiento de un video y exporta el resultado o una línea de tiempo para tu editor.

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 6.3k | Unlicense | Nim | 2026-12-05 |

**Ejecución** 🏠 local · **Rol** 🖥️ app · **Setup** 🟢 fácil

**Nivel:** 1 Básico — preparación sencilla

**Puntuación de calidad** 60/100 · métricas del 2026-12-05 · [cómo se calcula](../calidad.md)

## ¿Qué es?

Aplicación de línea de comandos de dominio público (Unlicense) que hace la primera pasada de edición de un video o audio: quita el «espacio muerto», normalmente los silencios.

## ¿Qué hace?

Detecta tramos silenciosos o sin movimiento y los corta, deja un margen ajustable para que los cortes no sean bruscos, permite acelerar tramos en lugar de cortarlos y exporta el resultado como video, como clips sueltos o como proyecto para Premiere, DaVinci Resolve, Final Cut Pro, Shotcut o Kdenlive.

## ¿Cómo lo hace?

Es un ejecutable escrito en Nim que se distribuye como binario y por Homebrew; la página de instalación desaconseja pip. El método de corte se elige con `--edit` (por ejemplo `audio:-19dB` o `motion:threshold=0.02`) y se combinan varios con `or`. También transcribe con modelos locales de Whisper o Parakeet (`auto-editor whisper`). Sin clave de licencia limita la resolución de render y algunas funciones de varias fuentes.

## ¿Con qué otros repos se combina?

| Repo | Para qué juntarlos | Orden de instalación y cuidados |
|---|---|---|
| [Kdenlive](kdenlive.md) | Abre la línea de tiempo que genera `--export kdenlive` para revisar los cortes. | Corta primero con auto-editor y abre el proyecto en Kdenlive. |
| [Shotcut](shotcut.md) | Abre la línea de tiempo que genera `--export shotcut`. | Corta primero con auto-editor y abre el proyecto en Shotcut. |
| [Claude Code](claude-code.md) | El repositorio publica una skill para que el agente ejecute la CLI con las opciones adecuadas. | Instala auto-editor y después la skill con npx skills add WyattBlue/auto-editor. |
| [whisperX](whisperx.md) | Añade marcas de tiempo por palabra y separación de hablantes cuando la transcripción integrada no basta. | Corta con auto-editor y transcribe el archivo _ALTERED. |

Estado en GitHub: activo · último push 2026-12-05 · última versión publicada 31.11.0 (2026-11-28) · licencia declarada Unlicense (consultado el 2026-12-05).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-12-05); no se instaló ni ejecutó. Fuentes: [1](https://github.com/WyattBlue/auto-editor/blob/5a4a5ee992eb45afaebbdc798ef7cfebd180c33f/README.md) · [2](https://github.com/WyattBlue/auto-editor/blob/5a4a5ee992eb45afaebbdc798ef7cfebd180c33f/src/license.nim) · [3](https://auto-editor.com/installing) · [4](https://github.com/WyattBlue/auto-editor/blob/5a4a5ee992eb45afaebbdc798ef7cfebd180c33f/skills/auto-editor-transcribe/SKILL.md)</sub>

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | Sin clave propia de API de IA en la ruta básica. Cortar por silencio o por movimiento no usa IA. La orden auto-editor whisper transcribe en tu equipo con un modelo de Whisper o Parakeet que descargas aparte, y con eso puedes cortar según lo que se dice. |
| Claude Code | Dentro del agente: skills o instrucciones |
| Codex | Dentro del agente: skills o instrucciones |
| Antigravity | Integración no documentada |
| Modelos locales | Modelos locales documentados. El corte básico y el render ocurren en tu equipo sin modelo. Para transcribir, descarga un modelo ggml de Whisper o Parakeet; en macOS 26 también puede usar el transcriptor de Apple. |
| Coste | Sin pago a un modelo en la ruta básica. El código es de dominio público (Unlicense). Sin clave de pago, el ejecutable reduce el render a 3200×1800 como máximo (720×576 con varias fuentes); exportar líneas de tiempo con varias fuentes y la acción add exigen clave. La app en línea y la de escritorio tienen recursos propietarios. |
| Equipo | Equipo normal; revisar dependencias. Equipo con Windows, macOS o Linux y espacio para el video de salida. |

El repositorio publica una skill que se instala con npx skills add WyattBlue/auto-editor para que un agente use la CLI; el agente consume su propio plan.

## Cómo empezar

Requiere preparación técnica. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- Un entorno de instalación o servidor y las dependencias indicadas por el README.

1. Descarga el ejecutable de tu sistema desde la página de versiones o instálalo con brew install auto-editor; la página de instalación explica el aviso de desarrollador no identificado.
2. Copia un video corto de prueba en una carpeta nueva y ejecuta auto-editor seguido del nombre del archivo.
3. Revisa el archivo _ALTERED y ajusta el margen con --margin si los cortes quedan bruscos.
4. Si prefieres revisar los cortes en tu editor, repite con --export kdenlive, --export shotcut u otra opción de exportación.

**Entrada documentada (consulta la sintaxis original):**

```
auto-editor path/to/your/video.mp4
```

Comando de entrada seleccionado y presente en la fuente revisada; consulta la instalación completa y sus requisitos. No se ha ejecutado este proyecto.

[Instrucciones originales de instalación](https://github.com/WyattBlue/auto-editor/blob/master/README.md)

[Abrir la web o descarga indicada por el autor](https://auto-editor.com/installing)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar Auto-Editor para mi objetivo y necesito pasos guiados. Lee https://github.com/WyattBlue/auto-editor/blob/master/README.md. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Ejecuta auto-editor con una grabación propia de un solo archivo que tenga pausas.

**Qué comprobar:** Aparece un archivo nuevo con _ALTERED en el nombre, más corto que el original y sin las pausas.

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Quitar los silencios de una clase grabada antes de editarla a mano
- Llevar a Kdenlive o Shotcut una línea de tiempo con los cortes ya marcados para revisarlos

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| Tu objetivo encaja con estos ejemplos: Quitar los silencios de una clase grabada antes de editarla a mano; Llevar a Kdenlive o Shotcut una línea de tiempo con los cortes ya marcados para revisarlos | Necesitas editar con varias fuentes o renderizar por encima de 3200×1800 sin pagar una licencia. |

**Limitaciones:** Revisar la versión, la licencia y los requisitos del README. La revisión es documental y no acredita una instalación ejecutada. Sin clave de licencia, el render se limita a 3200×1800 (y a 720×576 con varias fuentes) y se reduce la escala con un aviso. Exportar líneas de tiempo con varias fuentes y la acción add requieren una clave de pago. Los binarios no están firmados y el sistema puede avisar de un desarrollador no identificado.

## Stack y modelos

- **Stack:** Nim
- **Etiquetas:** `video` `silencios` `edición automática` `cli` `nim`
- **Modo de instalación sugerido:** 📖 **Referencia** — léelo o clónalo; no lo instales de entrada

## Enlaces

- 🐙 GitHub: [WyattBlue/auto-editor](https://github.com/WyattBlue/auto-editor)
- 🌐 Web: <https://auto-editor.com>

## Fuentes y alcance de revisión

Acceso revisado el 2026-12-05. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/WyattBlue/auto-editor/blob/master/README.md)
- [Fuente 2](https://github.com/WyattBlue/auto-editor/blob/5a4a5ee992eb45afaebbdc798ef7cfebd180c33f/src/license.nim)
- [Fuente 3](https://github.com/WyattBlue/auto-editor/blob/5a4a5ee992eb45afaebbdc798ef7cfebd180c33f/src/render/format.nim)
- [Fuente 4](https://github.com/WyattBlue/auto-editor/actions/runs/46186873243)
- [Fuente 5](https://auto-editor.com/installing)
- [Fuente 6](https://github.com/WyattBlue/auto-editor/blob/5a4a5ee992eb45afaebbdc798ef7cfebd180c33f/skills/auto-editor-transcribe/SKILL.md)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
