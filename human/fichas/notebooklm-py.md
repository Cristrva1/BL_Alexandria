[🏠 Inicio](../README.md) › [🏠 Chats, modelos locales y espacios privados](../categorias/08-ia-local-modelos-chats-workspaces.md) › NotebookLM: alternativas y clientes

# 🎙️ notebooklm-py

> API Python no oficial para interactuar programáticamente con NotebookLM de Google, controlando notebooks, fuentes y generación de notas desde código.

## Cuándo elegir esta ficha

Biblioteca Python y CLI no oficiales para NotebookLM. Depende del servicio remoto y de una sesión compatible.

Revisión documental del 2026-11-27. [Fuente 1](https://raw.githubusercontent.com/teng-lin/notebooklm-py/159414513d6ce2bfcc22401b3f7c3ab9e7d9ccc1/README.md) · [Fuente 2](https://api.github.com/repos/teng-lin/notebooklm-py) · [Fuente 3](https://github.com/teng-lin/notebooklm-py/commit/159414513d6ce2bfcc22401b3f7c3ab9e7d9ccc1)

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 20.2k | MIT | Python | 2026-06-23 |

**Ejecución** ☁️ cloud/API · **Rol** 📚 librería/SDK · **Setup** 🟢 fácil · **MCP** 🔌 sí

**Nivel:** 2 Intermedio — preparación sencilla; requiere programar con él

**Puntuación de calidad** 59/100 · métricas del 2026-11-16 · [cómo se calcula](../calidad.md)

## ¿Qué es?

API de Python no oficial y skill para agentes para Google NotebookLM, rebautizado como Gemini Notebook en julio de 2026, creada por teng-lin. MIT y muy activa (v0.8.6); usa APIs no documentadas de Google que pueden cambiar sin aviso y no tiene afiliación con Google.

## ¿Qué hace?

Da acceso programático a NotebookLM, incluidas funciones que la web no expone: importación masiva de fuentes (URL, PDF, YouTube, Google Drive), consultas de investigación con importación automática, y generación de resúmenes en audio (podcasts), videos, presentaciones, cuestionarios, tarjetas, infografías, tablas, mapas mentales y guías de estudio. Descarga los artefactos (MP3, MP4, PDF, PNG, CSV, JSON, Markdown) en lote y exporta a Docs/Sheets.

## ¿Cómo lo hace?

Biblioteca Python asíncrona con CLI, un servidor REST local con rutas protegidas y una skill para Claude Code, Codex y otros agentes (instalable con `npx skills add` o `notebooklm skill install`). Se autentica con tu sesión de Google y está sujeta a límites de uso; recomendada para prototipos, investigación y proyectos personales.

## ¿Con qué otros repos se combina?

| Repo | Para qué juntarlos | Orden de instalación y cuidados |
|---|---|---|
| [Claude Code](claude-code.md) | Skill oficial para que el agente orqueste NotebookLM mientras Gemini hace la lectura con citas. | Instala la biblioteca, inicia sesión con Google y después la skill. |
| [Codex CLI](codex.md) | También soportado como agente para la skill. | Igual que con Claude Code; usa un solo agente por flujo. |
| [obsidian-second-brain](obsidian-second-brain.md) | El README propone ejecutar la CLI desde la raíz de una bóveda de Obsidian para que informes y mapas queden como archivos (combinación por arquitectura con esta plantilla). | Configura la bóveda primero; ejecuta la CLI desde su carpeta raíz. |

**Notas:** Se retiró la combinación con notebooklm-mcp-cli: ambos son clientes no oficiales de la misma API y se solapan; elige uno. Ruta oficial (revisada el 2026-12-05): proyecto de Google Cloud con notebook.googleapis.com activada, OAuth sin claves de API, haber entrado una vez en notebook.google.com y el servidor MCP remoto https://notebook.googleapis.com/mcp con siete herramientas para cuadernos y fuentes. Google indica que es gratuita durante la vista previa, con límites de solicitudes por minuto y de capacidad (en el plan gratuito, 100 cuadernos con 50 fuentes cada uno).

Estado en GitHub: activo · último push 2026-11-15 · última versión publicada v0.8.6 (2026-10-29) · licencia declarada MIT (consultado el 2026-11-15).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-12-05); no se instaló ni ejecutó. Fuentes: [1](https://github.com/teng-lin/notebooklm-py/blob/main/README.md) · [2](https://developers.google.com/notebook/docs) · [3](https://developers.google.com/notebook/docs/mcp) · [4](https://developers.google.com/notebook/docs/rate-limits)</sub>

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | Sin clave propia de API de IA en la ruta básica. Usa tu cuenta y cupos de NotebookLM, no una API local de modelo; el agente y los planes Google tienen límites separados |
| Claude Code | Herramienta MCP para el agente |
| Codex | Herramienta MCP para el agente |
| Antigravity | Herramienta MCP para el agente |
| Modelos locales | Modelo local no documentado. API no oficial con endpoints que pueden cambiar; los archivos descargados quedan locales pero la generación ocurre en Google |
| Coste | El coste depende del proveedor o la ruta. Usa tu cuenta y cupos de NotebookLM, no una API local de modelo; el agente y los planes Google tienen límites separados |
| Equipo | Preparación según la ruta elegida. Python y uv o pipx; sesión Google; Chromium para login; notebook de prueba |

API no oficial con endpoints que pueden cambiar; los archivos descargados quedan locales pero la generación ocurre en Google. Google ofrece además la API oficial de Gemini Notebook y un servidor MCP remoto en vista previa pública, solo para cuentas personales: crean y gestionan cuadernos y fuentes con OAuth, sin generar audio ni video. Si eso te basta, empieza por la ruta oficial.

## Cómo empezar

Pieza para un proyecto de código. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- Python y uv o pipx
- sesión Google
- Chromium para login
- notebook de prueba

1. Abre las instrucciones originales enlazadas y elige tu sistema operativo y una sola ruta de instalación.
2. Prepara los requisitos de la lista en una carpeta o entorno de prueba. Descargar código y tener el programa funcionando son pasos diferentes.
3. Sigue la entrada documentada de abajo y los pasos restantes de la guía; sustituye rutas y valores de ejemplo por los de tu entorno. Si es un comando del agente, úsalo dentro de ese agente.

**Entrada documentada (bash):**

```
uv tool install "notebooklm-py[browser]"
```

Comando copiado literalmente de el README (sección «Installation»); revisado el 2026-11-16, no ejecutado por Alexandría. Adapta rutas, puertos y variables a tu entorno y sigue el resto de la guía original.

[Instrucciones originales de instalación](https://github.com/teng-lin/notebooklm-py/blob/main/README.md)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar notebooklm-py para mi objetivo y necesito pasos guiados. Lee https://github.com/teng-lin/notebooklm-py/blob/main/README.md. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Crea un notebook con una fuente propia breve y pregunta por un dato verificable.

**Qué comprobar:** La consulta y las referencias aparecen en el mismo notebook de Google.

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Automatizar consultas documentales
- Exportar mapas o resúmenes propios

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| Tu objetivo encaja con estos ejemplos: Automatizar consultas documentales; Exportar mapas o resúmenes propios | Necesitas una integración estable o con soporte de Google: este cliente no oficial depende de tu sesión y puede dejar de funcionar sin aviso. Si te basta con crear cuadernos y añadir fuentes desde una cuenta personal, usa la API oficial de Gemini Notebook. |

**Limitaciones:** API no oficial con endpoints que pueden cambiar; los archivos descargados quedan locales pero la generación ocurre en Google. Google ofrece además la API oficial de Gemini Notebook y un servidor MCP remoto en vista previa pública, solo para cuentas personales: crean y gestionan cuadernos y fuentes con OAuth, sin generar audio ni video. Si eso te basta, empieza por la ruta oficial.

## Stack y modelos

- **Stack:** Python y uv o pipx; sesión Google; Chromium para login; notebook de prueba
- **Etiquetas:** `notebooks` `research` `python`
- **Modo de instalación sugerido:** 📖 **Referencia** — léelo o clónalo; no lo instales de entrada

## Enlaces

- 🐙 GitHub: [teng-lin/notebooklm-py](https://github.com/teng-lin/notebooklm-py)
- 🌐 Web: <https://github.com/teng-lin/notebooklm-py>

## Fuentes y alcance de revisión

Acceso revisado el 2026-12-05. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/teng-lin/notebooklm-py/blob/main/README.md)
- [Fuente 2](https://antigravity.google/docs/ide-mcp)
- [Fuente 3](https://developers.google.com/notebook/docs)
- [Fuente 4](https://developers.google.com/notebook/docs/mcp)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
