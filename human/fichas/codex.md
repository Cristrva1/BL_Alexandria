[🏠 Inicio](../README.md) › [🕸️ Programar con agentes de código](../categorias/20-agentes-de-codigo.md) › Agentes de terminal

# 👨‍💻 Codex CLI

> Agente de código ligero de OpenAI para la terminal, escrito en Rust y open source.

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 135k | Apache-2.0 | Rust | 2026-11-10 |

**Ejecución** ☁️ cloud/API · **Rol** 🧩 motor/runtime · **Setup** 🟢 fácil · **MCP** 🔌 sí

**Nivel:** 1 Básico — preparación sencilla

**Puntuación de calidad** 67/100 · métricas del 2026-12-15 · [cómo se calcula](../calidad.md)

## ¿Qué es?

Codex CLI, agente de programación de OpenAI que se ejecuta en local, escrito en Rust. Licencia Apache-2.0.

## ¿Qué hace?

Lee, edita y ejecuta código en tu máquina con sandbox y niveles de aprobación. Existe también como extensión de IDE, app de escritorio (`codex app`) y agente en la nube (Codex Web). Admite MCP, skills y `AGENTS.md`.

## ¿Cómo lo hace?

Se instala con `curl -fsSL https://chatgpt.com/codex/install.sh | sh`, `npm install -g @openai/codex` o `brew install --cask codex`. Se inicia sesión con un plan de ChatGPT o, con configuración adicional, con una clave de API.

## ¿Con qué otros repos se combina?

| Repo | Para qué juntarlos | Orden de instalación y cuidados |
|---|---|---|
| [Agent Skills (Addy Osmani)](agent-skills.md) | Skills reutilizables para Codex. (combinación por arquitectura) | Copia las skills al directorio de Codex. |
| [Spec Kit](spec-kit.md) | Desarrollo guiado por especificaciones con soporte para Codex. | Inicializa Spec Kit eligiendo Codex. |
| [Context7](context7.md) | Documentación de librerías vía MCP. | Añade el MCP de Context7 a la configuración de Codex. |
| [T3 Code](t3code.md) | Controlar Codex desde web o móvil. | Instala T3 Code con Codex presente. |

## Usado por

Repos que lo citan en sus combinaciones sin que figuren arriba (87). La lista se genera automáticamente; el motivo está en la ficha de cada uno.

[3dviz-pro-max](3dviz-pro-max.md) · [agent-desktop](agent-desktop.md) · [agent-toolkit](agent-toolkit.md) · [agentes-chat](agentes-chat.md) · [Agentic Awesome Skills (AAS)](antigravity-awesome-skills.md) · [ai-job-search](ai-job-search.md) · [anatomy](anatomy.md) · [andrej-karpathy-skills](andrej-karpathy-skills.md) · [Android Skills](android-skills.md) · [Appwrite](appwrite.md) · [AutoGPT](autogpt.md) · [autoresearch](autoresearch.md) · [autoskills](autoskills.md) · [Awesome Agent Skills](awesome-agent-skills.md) · [BMAD Method](bmad-method.md) · [Browser Harness](browser-harness.md) · [claude-code-router](claude-code-router.md) · [claude-mem](claude-mem.md) · [claude-task-master](claude-task-master.md) · [cleanyourtv](cleanyourtv.md) · [codebase-memory-mcp](codebase-memory-mcp.md) · [codegraph](codegraph.md) · [codex-plugin-cc](codex-plugin-cc.md) · [cognee](cognee.md) · [dream-loop](dream-loop.md) · [dsh-noema](dsh-noema.md) · [e2e](e2e.md) · [ECC](ecc.md) · [elephant-goldfish-model](elephant-goldfish-model.md) · [floorplan](floorplan.md) · [FreeToken](freetoken.md) · [fzf](fzf.md) · [GitHub MCP Server](github-mcp-server.md) · [GitNexus](gitnexus.md) · [grok-plugin-claude-code](grok-plugin-claude-code.md) · [gstack](gstack.md) · [hallmark](hallmark.md) · [HarnessMinusMinus](harnessminusminus.md) · [Humanizer](humanizer.md) · [i-have-adhd](i-have-adhd.md) · [impeccable](impeccable.md) · [last30days](last30days-skill.md) · [lazygit](lazygit.md) · [logo-design-skill](logo-design-skill.md) · [Loop Engineering](loop-engineering.md) · [magnitude](magnitude.md) · [MCP servers for AWS](aws-mcp.md) · [MCP Toolbox for Databases](mcp-toolbox.md) · [mempalace](mempalace.md) · [modern-web-guidance](modern-web-guidance.md) · [multica](multica.md) · [Neo4j MCP (oficial)](neo4j-mcp.md) · [nodeterm](nodeterm.md) · [notebooklm-mcp-cli](notebooklm-mcp-cli.md) · [notebooklm-py](notebooklm-py.md) · [NVIDIA Auto Ontology](auto-ontology.md) · [NVIDIA AutoFA](nvidia-autofa.md) · [obsidian-second-brain](obsidian-second-brain.md) · [obsidian-skills](obsidian-skills.md) · [Onlook](onlook.md) · [OpenClaw Agent Skills](openclaw-agent-skills.md) · [OpenHands](openhands.md) · [OpenMAIC](openmaic.md) · [paperclip](paperclip.md) · [Ponytail](ponytail.md) · [rea](rea.md) · [Revideo](revideo.md) · [rtk](rtk.md) · [ruflo](ruflo.md) · [security-audit-skill](security-audit-skill.md) · [sellbird](sellbird.md) · [Serena](serena.md) · [shepherd](shepherd.md) · [Sim](sim.md) · [Skills CLI (Vercel Labs)](vercel-skills.md) · [skills](skills.md) · [social-media-research-skills](social-media-research-skills.md) · [Spanner Code Graph](spannercg.md) · [Stitch Skills](stitch-skills.md) · [superpowers](superpowers.md) · [SWE-bench](swe-bench.md) · [threejs-game-skills](threejs-game-skills.md) · [ToolJet](tooljet.md) · [unity-mcp](unity-mcp.md) · [video-shotcraft](video-shotcraft.md) · [wshobson/agents](wshobson-agents.md) · [Zed](zed.md)

**Notas:** Alternativas (elige una): claude-code, gemini-cli, opencode, antigravity-cli.

Estado en GitHub: activo · último push 2026-11-16 · última versión publicada rust-v0.169.0 (2026-11-13) · licencia declarada Apache-2.0 (consultado el 2026-11-15).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-11-15); no se instaló ni ejecutó. Fuentes: [1](https://github.com/openai/codex/blob/main/README.md) · [2](https://developers.openai.com/codex/)</sub>

## Ver similares

Grupo **Agentes de programación en terminal**: Codex CLI ocupa la posición 2 de 9 (alternativa). Orden por puntuación de calidad; revisa «Cuándo elegirlo» antes de decidir: no todos cubren lo mismo.

| # | Repo | Puntuación | Cuándo elegirlo |
|---:|---|---:|---|
| 1 | [OpenCode](opencode.md) ⭐ recomendado | 77 | Si quieres un agente de terminal independiente del proveedor, con TUI cuidada y muchos modelos. |
| 2 | **Codex CLI** (esta ficha) | 67 | Si tienes ChatGPT Plus/Pro o API de OpenAI y quieres un agente de terminal abierto en Rust con sandbox. |
| 3 | [Gemini CLI](gemini-cli.md) | 66 | Si trabajas con Google Code Assist empresarial; para uso individual Google remite a Antigravity CLI. |
| 4 | [Qwen Code](qwen-code.md) | 64 | Si quieres un agente de terminal que hable con varios protocolos (OpenAI, Anthropic, Gemini) o con modelos locales. |
| 5 | [goose](goose.md) | 60 | Si quieres un agente local extensible por MCP, con app de escritorio además de la CLI. |
| 6 | [Claude Code](claude-code.md) | 59 | Si usas Claude (Pro/Max o API) y quieres el agente de terminal más maduro con skills, hooks y subagentes. |
| 7 | [Aider](aider.md) | 49 | Si prefieres pair programming por git: cambios pequeños, commits automáticos y cualquier modelo. |
| 8 | [MiMo-Code](mimo-code.md) | 48 | Si quieres probar el agente de Xiaomi MiMo con memoria persistente. |
| 9 | [Antigravity CLI](antigravity-cli.md) | 30 | Si usas Antigravity de Google y quieres su agente desde la terminal. |

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | API de IA opcional. Acceso oficial con plan de ChatGPT elegible o API con facturación separada; Ollama documenta la ruta --oss local |
| Claude Code | Integración no documentada |
| Codex | Acceso oficial con sesión del plan |
| Antigravity | Integración no documentada |
| Modelos locales | Modelos locales documentados. El CLI corre en tu equipo pero el modelo puede ser remoto; --oss distingue la inferencia local y los servicios de búsqueda pueden seguir siendo externos |
| Coste | El coste depende del proveedor o la ruta. Acceso oficial con plan de ChatGPT elegible o API con facturación separada; Ollama documenta la ruta --oss local |
| Equipo | Preparación según la ruta elegida. Node o binario adecuado; terminal; proyecto de prueba; cuenta o backend local |

El CLI corre en tu equipo pero el modelo puede ser remoto; --oss distingue la inferencia local y los servicios de búsqueda pueden seguir siendo externos

## Cómo empezar

Requiere preparación técnica. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- Node o binario adecuado
- terminal
- proyecto de prueba
- cuenta o backend local

1. Abre las instrucciones originales enlazadas y elige tu sistema operativo y una sola ruta de instalación.
2. Prepara los requisitos de la lista en una carpeta o entorno de prueba. Descargar código y tener el programa funcionando son pasos diferentes.
3. Sigue la entrada documentada de abajo y los pasos restantes de la guía; sustituye rutas y valores de ejemplo por los de tu entorno. Si es un comando del agente,úsalo dentro de ese agente.
4. Configura la cuenta,el proveedor o los modelos de la ruta elegida según Acceso y costes. Comprueba qué servicio recibirá tus datos y qué consumo puede generar.

**Entrada documentada (shell):**

```
# Install using npm
npm install -g @openai/codex
```

Instalación revisada en documentos; no ejecutada por Alexandría. Los comandos conservan la sintaxis del autor: adapta la activación del entorno y las variables a tu sistema.

[Instrucciones originales de instalación](https://github.com/openai/codex/blob/main/README.md)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar Codex CLI para mi objetivo y necesito pasos guiados. Lee https://github.com/openai/codex/blob/main/README.md. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Instala el CLI, inicia sesión por la ruta elegida y solicita una explicación sin cambios.

**Qué comprobar:** Puedes comprobar los archivos usados y el alcance de la propuesta.

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Explorar un proyecto
- Preparar un cambio y revisar su diff

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| Tu objetivo encaja con estos ejemplos: Explorar un proyecto; Preparar un cambio y revisar su diff | Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo |

**Limitaciones:** El CLI corre en tu equipo pero el modelo puede ser remoto; --oss distingue la inferencia local y los servicios de búsqueda pueden seguir siendo externos

## Stack y modelos

- **Stack:** Node o binario adecuado; terminal; proyecto de prueba; cuenta o backend local
- **Etiquetas:** `coding-agent` `agents` `rust`
- **Modo de instalación sugerido:** 📖 **Referencia** — léelo o clónalo; no lo instales de entrada

## Alternativas (elige una)

| Repo | ⭐ | Qué hace |
|---|---:|---|
| [Claude Code](claude-code.md) | 156k | Agente de código de Anthropic que trabaja en tu terminal, IDE o la web y entiende todo tu repositorio. |
| [Gemini CLI](gemini-cli.md) | 109k | CLI de Google orientado desde junio de 2026 a Code Assist empresarial; el README remite el acceso individual a Antigravity CLI. |
| [OpenCode](opencode.md) | 227k | Agente de código open source para la terminal, compatible con más de 75 proveedores y modelos locales. |
| [Antigravity CLI](antigravity-cli.md) | 2.8k | Agente de programación de Google para la terminal (agy), con subagentes, MCP y skills; se distribuye en binarios, sin código fuente. |

## Enlaces

- 🐙 GitHub: [openai/codex](https://github.com/openai/codex)

## Fuentes y alcance de revisión

Acceso revisado el 2026-11-15. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/openai/codex/blob/main/README.md)
- [Fuente 2](https://docs.ollama.com/integrations/codex)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
