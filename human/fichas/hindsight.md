[🏠 Inicio](../README.md) › [🧬 Memoria, RAG y búsqueda de conocimiento](../categorias/06-memoria-rag-llm-ops.md) › Memoria persistente para agentes

# ⚙️ Hindsight

> Guarda recuerdos de un agente entre sesiones y permite recuperarlos o elaborar una respuesta con la información disponible.

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 70.4k | MIT | Python | 2026-12-11 |

**Ejecución** 🔀 híbrido · **Rol** ⚙️ plataforma · **Setup** 🔴 pesado · **MCP** 🔌 sí

**Nivel:** 3 Avanzado — preparación pesada

**Puntuación de calidad** 76/100 · métricas del 2026-12-11 · [cómo se calcula](../calidad.md)

## ¿Qué es?

Un motor de memoria autogestionable para aplicaciones con agentes de IA.

## ¿Qué hace?

Guarda relaciones y hechos que una aplicación aporta, recupera recuerdos y puede sintetizarlos con un modelo.

## ¿Cómo lo hace?

Combina recuperación por texto, vectores y relaciones. Usa PostgreSQL y separa la extracción de hechos, su recuperación y la síntesis.

## ¿Con qué otros repos se combina?

| Repo | Para qué juntarlos | Orden de instalación y cuidados |
|---|---|---|
| [Ollama](ollama.md) | Ejecuta el modelo que extrae hechos sin una API externa. | — |
| [hermes-agent](hermes-agent.md) | Consulta una integración de agente personal documentada en Hindsight. | — |
| [LlamaIndex](llama-index.md) | Usa un índice separado para los documentos que consulta la aplicación. | — |

Estado en GitHub: activo · último push 2026-12-11 · última versión publicada v1.3.2 (2026-12-10) · licencia declarada MIT (consultado el 2026-12-11).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-12-11); no se instaló ni ejecutó. Fuentes: [1](https://hindsight.ai/oss/blog/2026/03/10/run-hindsight-with-ollama) · [2](https://hindsight.ai/oss/developer/installation) · [3](https://hindsight.ai/oss/sdks/integrations/local-mcp) · [4](https://github.com/hindsightai/hindsight/releases/tag/v1.3.2) · [5](https://github.com/hindsightai/hindsight/blob/v1.3.2/pyproject.toml) · [6](https://github.com/hindsightai/hindsight/security/advisories)</sub>

## Ver similares

Grupo **Capas de memoria para apps y agentes de IA**: Hindsight ocupa la posición 1 de 6 (recomendado). Orden por puntuación de calidad; revisa «Cuándo elegirlo» antes de decidir: no todos cubren lo mismo.

| # | Repo | Puntuación | Cuándo elegirlo |
|---:|---|---:|---|
| 1 | **Hindsight** (esta ficha) ⭐ recomendado | 76 | Si necesitas bancos separados de recuerdos y una ruta local con PostgreSQL y Ollama. |
| 2 | [mem0](mem0.md) | 72 | Si tu app necesita memoria de usuario a largo plazo con una API sencilla. |
| 3 | [cognee](cognee.md) | 70 | Si quieres convertir documentos en un grafo de conocimiento consultable por agentes. |
| 4 | [Graphiti](graphiti.md) | 62 | Si necesitas un grafo temporal que registre cómo cambian los hechos en el tiempo. |
| 5 | [supermemory](supermemory.md) | 61 | Si buscas una API de memoria y contexto rápida orientada a productos. |
| 6 | [Letta](letta.md) | 59 | Si quieres agentes con estado gestionados por un servidor (antes MemGPT). |

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | API de IA opcional. La ruta con Ollama usa su servicio local y no requiere una clave de API externa. El proveedor remoto se configura y factura por separado. |
| Claude Code | Herramienta MCP para el agente |
| Codex | Integración documentada por el proyecto |
| Antigravity | Integración documentada por el proyecto |
| Modelos locales | Modelos locales documentados. La documentación ofrece Ollama y rutas con servidores locales compatibles. Para reflect necesitas un modelo que admita herramientas. |
| Coste | El coste depende del proveedor o la ruta. MIT con una ruta autogestionada que usa Ollama sin pago por tokens. Las APIs externas y la infraestructura son rutas opcionales con condiciones propias. |
| Equipo | Memoria y GPU según el modelo. Instancia local y PostgreSQL integrado para la prueba según la guía. La RAM, VRAM y disco del modelo de Ollama se suman a los del servicio. |

El proyecto documenta una conexión MCP para Claude. Esa sesión abre herramientas de memoria y el modelo que procesa los recuerdos se configura en Hindsight. Compatibilidad por confirmar con Codex y Antigravity. El complemento de memoria de proyecto enumera Codex CLI y Antigravity CLI. El acceso a la memoria y las llamadas a modelos dependen de la configuración de Hindsight.

## Cómo empezar

Requiere preparación técnica. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- Un entorno de instalación o servidor y las dependencias indicadas por el README.

1. Abre la guía local de Hindsight y prepara Ollama con un modelo adecuado a la memoria disponible de tu equipo.
2. Instala Hindsight con la ruta local documentada. Conserva su servicio en el equipo y selecciona Ollama como proveedor antes de iniciarlo.
3. Crea un banco de memoria de prueba, guarda una preferencia inventada y recupera recuerdos con una pregunta relacionada.
4. Compara la respuesta con la frase original. Prueba la síntesis solo si tu modelo admite herramientas y conserva en el banco datos exclusivamente ficticios durante esta prueba.

Comando de entrada seleccionado y presente en la fuente revisada; consulta la instalación completa y sus requisitos. No se ha ejecutado este proyecto.

[Instrucciones originales de instalación](https://hindsight.ai/oss/blog/2026/03/10/run-hindsight-with-ollama)

[Abrir la web o descarga indicada por el autor](https://hindsight.ai/oss/blog/2026/03/10/run-hindsight-with-ollama)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar Hindsight para mi objetivo y necesito pasos guiados. Lee https://hindsight.ai/oss/blog/2026/03/10/run-hindsight-with-ollama. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Guarda la frase «La aplicación de muestra usa el tema oscuro» y consulta sus preferencias visuales..

**Qué comprobar:** La recuperación incluye el recuerdo sobre el tema oscuro..

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Recordar el tema visual de un proyecto ficticio entre dos sesiones de prueba.
- Comprobar si una aplicación recupera la preferencia correcta cuando tiene dos bancos separados.

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| Tu objetivo encaja con estos ejemplos: Recordar el tema visual de un proyecto ficticio entre dos sesiones de prueba.; Comprobar si una aplicación recupera la preferencia correcta cuando tiene dos bancos separados. | no quieres mantener un servidor, sus copias de seguridad y sus actualizaciones |

**Limitaciones:** Revisar la versión, la licencia y los requisitos del README. La revisión es documental y no acredita una instalación ejecutada. Las memorias persisten. Define quién puede leerlas o borrarlas y separa los bancos antes de incorporar datos de clientes.

## Stack y modelos

- **Stack:** Python, package.json, pyproject.toml
- **Etiquetas:** `memoria persistente` `postgresql` `ollama`
- **Modo de instalación sugerido:** ⏳ **Diferir** — pesado: solo si llega a finalista

## Alternativas (elige una)

| Repo | ⭐ | Qué hace |
|---|---:|---|
| [mem0](mem0.md) | 69k | Capa de memoria persistente para agentes y apps de IA que guarda, recupera y actualiza recuerdos del usuario y de la sesión de forma incremental. |
| [Graphiti](graphiti.md) | 32.8k | Librería de Zep para construir grafos de conocimiento temporales en tiempo real para agentes. |

## Enlaces

- 🐙 GitHub: [hindsightai/hindsight](https://github.com/hindsightai/hindsight)
- 🌐 Web: <https://hindsight.ai/oss>

## Fuentes y alcance de revisión

Acceso revisado el 2026-12-14. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/hindsightai/hindsight/blob/main/README.md)
- [Fuente 2](https://hindsight.ai/oss/blog/2026/03/10/run-hindsight-with-ollama)
- [Fuente 3](https://hindsight.ai/oss/developer/installation)
- [Fuente 4](https://hindsight.ai/oss/sdks/integrations/local-mcp)
- [Fuente 5](https://github.com/hindsightai/hindsight/releases/tag/v1.3.2)
- [Fuente 6](https://github.com/hindsightai/hindsight/blob/v1.3.2/pyproject.toml)
- [Fuente 7](https://github.com/hindsightai/hindsight/security/advisories)
- [Fuente 8](https://github.com/hindsightai/hindsight/blob/main/README.md#L251-L261)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
