[🏠 Inicio](../README.md) › [🕸️ Construir agentes y coordinar equipos de IA](../categorias/03-frameworks-orquestaci-n-de-agentes.md) › Frameworks de agentes en Python

# 👥 crewAI

> Framework para orquestar "crews" de agentes con roles y tareas.

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 60.9k | MIT | Python | 2026-06-23 |

**Ejecución** ☁️ cloud/API · **Rol** 📚 librería/SDK · **Setup** 🟢 fácil

**Nivel:** 2 Intermedio — preparación sencilla; requiere programar con él

**Puntuación de calidad** 71/100 · métricas del 2026-12-15 · [cómo se calcula](../calidad.md)

## ¿Qué es?

Framework Python de código abierto (MIT) de CrewAI Inc. para flujos multiagente en producción, con abstracciones de alto nivel y API de bajo nivel. Es open core: CrewAI AMP Suite añade un plano de control comercial.

## ¿Qué hace?

Ofrece dos modelos: Crews, agentes con roles que colaboran de forma autónoma, y Flows, automatizaciones dirigidas por eventos con control preciso, llamadas únicas al LLM y Crews integradas. Soporta herramientas, memoria, conocimiento, checkpoints, ejecución asíncrona y MCP/A2A. AMP añade despliegue gestionado, trazas, gobernanza y soporte.

## ¿Cómo lo hace?

Requiere Python >=3.10 y <3.14. Se instala como herramienta (`uv tool install crewai`) y `crewai create crew <proyecto>` genera un proyecto con agentes y tareas en JSONC (o `--classic`), que se ejecuta con `crewai run`.

## ¿Con qué otros repos se combina?

| Repo | Para qué juntarlos | Orden de instalación y cuidados |
|---|---|---|
| [mem0](mem0.md) | Memoria persistente con la integración documentada por Mem0. | Configura Mem0 y pásalo como memoria de la crew. |
| [langfuse](langfuse.md) | Trazas de código abierto como alternativa al plano de control comercial (integración oficial). | Instrumenta antes de pasar a producción. |
| [FastMCP](fastmcp.md) | Exponer herramientas propias como servidor MCP que CrewAI puede consumir (combinación por arquitectura; CrewAI documenta soporte MCP). | Servidor MCP primero; conéctalo a los agentes. |
| [500-AI-Agents-Projects](500-ai-agents-projects.md) | Combinación recíproca: 500-AI-Agents-Projects lo enlaza como «Framework más citado en la colección». | Orden indicado desde 500-AI-Agents-Projects: Instálalo en el entorno del agente que lo use. |
| [ai-engineering-hub](ai-engineering-hub.md) | Combinación recíproca: ai-engineering-hub lo enlaza como «Framework de agentes usado en varios proyectos». | Orden indicado desde ai-engineering-hub: Instálalo en el entorno del proyecto que lo use. |
| [CopilotKit](copilotkit.md) | Combinación recíproca: CopilotKit lo enlaza como «Equipos de agentes CrewAI con integración documentada». | Orden indicado desde CopilotKit: Despliega el crew y conéctalo al runtime. |

## Usado por

Repos que lo citan en sus combinaciones sin que figuren arriba (2). La lista se genera automáticamente; el motivo está en la ficha de cada uno.

[laya](laya.md) · [OpenBot](openbot.md)

**Notas:** Alternativas (elige una): langgraph, agno, metagpt. Se quitó langchain: CrewAI no lo requiere.

Estado en GitHub: activo · último push 2026-11-15 · última versión publicada 1.15.41 (2026-11-12) · licencia declarada MIT (consultado el 2026-11-15).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-11-15); no se instaló ni ejecutó. Fuentes: [1](https://github.com/crewAIInc/crewAI/blob/main/README.md) · [2](https://docs.mem0.ai/integrations/crewai) · [3](https://langfuse.com/integrations/frameworks/crewai) · [4](https://docs.crewai.com/en/mcp/overview)</sub>

## Ver similares

Grupo **Frameworks de agentes en Python**: crewAI ocupa la posición 2 de 8 (alternativa). Orden por puntuación de calidad; revisa «Cuándo elegirlo» antes de decidir: no todos cubren lo mismo.

| # | Repo | Puntuación | Cuándo elegirlo |
|---:|---|---:|---|
| 1 | [LangGraph](langgraph.md) ⭐ recomendado | 72 | Si necesitas flujos con estado, ciclos, checkpoints y control fino del grafo en producción. |
| 2 | **crewAI** (esta ficha) | 71 | Si piensas en equipos de agentes con roles y tareas y quieres arrancar rápido. |
| 3 | [Deep Agents](deepagents.md) | 70 | Si quieres agentes de largo recorrido con planificación, subagentes y sistema de archivos sobre LangGraph. |
| 4 | [OpenAI Agents SDK](openai-agents-python.md) | 68 | Si usas la API de OpenAI y quieres handoffs, guardrails y trazas oficiales. |
| 5 | [Agent Development Kit (ADK)](adk-python.md) | 67 | Si despliegas en Google Cloud/Vertex o usas Gemini y quieres el kit oficial de Google. |
| 6 | [Pydantic AI](pydantic-ai.md) | 66 | Si quieres salidas tipadas y validadas con Pydantic y un estilo cercano a FastAPI. |
| 7 | [Agno](agno.md) | 59 | Si quieres un runtime de agentes con memoria, conocimiento y equipos listo para servir por API. |
| 8 | [smolagents](smolagents.md) | 57 | Si quieres agentes mínimos que escriben código Python como acciones, de Hugging Face. |

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | Depende de la ruta elegida. Las skills consumen tu agente; la crew utiliza su propio proveedor; AMP y servicios externos pueden costar aparte |
| Claude Code | Dentro del agente: skills o instrucciones |
| Codex | Dentro del agente: skills o instrucciones |
| Antigravity | Dentro del agente: skills o instrucciones |
| Modelos locales | Modelos locales documentados. Algunas configuraciones de CrewAI admiten un modelo local. La conexión del agente de programación es independiente del modelo de ejecución. |
| Coste | El coste depende del proveedor o la ruta. Las skills consumen tu agente; la crew utiliza su propio proveedor; AMP y servicios externos pueden costar aparte |
| Equipo | Preparación según la ruta elegida. Python >=3.10 y <3.14; uv; proveedor o Ollama/LM Studio |

La guía explica cómo dar contexto de CrewAI a Google Antigravity mediante instrucciones. La ejecución de los agentes de CrewAI depende de la configuración y los proveedores del proyecto.

## Cómo empezar

Pieza para un proyecto de código. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- Python >=3.10 y <3.14
- uv
- proveedor o Ollama/LM Studio

1. Abre las instrucciones originales enlazadas y elige tu sistema operativo y una sola ruta de instalación.
2. Prepara los requisitos de la lista en una carpeta o entorno de prueba. Descargar código y tener el programa funcionando son pasos diferentes.
3. Sigue la entrada documentada de abajo y los pasos restantes de la guía; sustituye rutas y valores de ejemplo por los de tu entorno. Si es un comando del agente,úsalo dentro de ese agente.
4. Configura la cuenta,el proveedor o los modelos de la ruta elegida según Acceso y costes. Comprueba qué servicio recibirá tus datos y qué consumo puede generar.

**Entrada documentada (shell):**

```
uv tool install crewai
```

Instalación revisada en documentos; no ejecutada por Alexandría. Los comandos conservan la sintaxis del autor: adapta la activación del entorno y las variables a tu sistema.

[Instrucciones originales de instalación](https://github.com/crewAIInc/crewAI/blob/main/README.md)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar crewAI para mi objetivo y necesito pasos guiados. Lee https://github.com/crewAIInc/crewAI/blob/main/README.md. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Crea una crew que investiga y luego redacta una comparación de dos productos.

**Qué comprobar:** Puedes revisar la salida y las fuentes de cada tarea.

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Preparar investigación de mercado
- Separar investigación y redacción de producto

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| Tu objetivo encaja con estos ejemplos: Preparar investigación de mercado; Separar investigación y redacción de producto | Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo |

**Limitaciones:** La guía explica cómo dar contexto de CrewAI a Google Antigravity mediante instrucciones. La ejecución de los agentes de CrewAI depende de la configuración y los proveedores del proyecto.

## Stack y modelos

- **Stack:** Python >=3.10 y <3.14; uv; proveedor o Ollama/LM Studio
- **Etiquetas:** `automation` `agents` `python`
- **Modo de instalación sugerido:** 📖 **Referencia** — léelo o clónalo; no lo instales de entrada

## Alternativas (elige una)

| Repo | ⭐ | Qué hace |
|---|---:|---|
| [LangGraph](langgraph.md) | 45k | Framework de LangChain para agentes con estado como grafos, con persistencia, human-in-the-loop y streaming. |
| [Agno](agno.md) | 43.2k | Framework y runtime de agentes en Python con memoria, conocimiento y equipos multiagente. |
| [MetaGPT](metagpt.md) | 71.3k | Framework de agentes que representa roles de un equipo de software para coordinar tareas de desarrollo. |

## Enlaces

- 🐙 GitHub: [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI)
- 🌐 Web: <https://crewai.com>

## Fuentes y alcance de revisión

Acceso revisado el 2026-12-14. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/crewAIInc/crewAI/blob/main/README.md)
- [Fuente 2](https://github.com/crewAIInc/crewAI/blob/main/docs/v1.15.1/en/guides/coding-tools/agents-md.mdx)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
