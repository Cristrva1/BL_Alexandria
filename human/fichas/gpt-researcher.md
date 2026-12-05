[🏠 Inicio](../README.md) › [🕸️ Asistentes e investigación con agentes](../categorias/21-asistentes-investigacion.md) › Agentes de research autónomo

# 🔍 gpt-researcher

> Agente autónomo que investiga en línea y consolida reportes citados y estructurados.

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 30.7k | Apache-2.0 | Python | 2026-06-23 |

**Ejecución** 🔀 híbrido · **Rol** ⚙️ plataforma · **Setup** 🟡 medio · **MCP** 🔌 sí

**Nivel:** 2 Intermedio — preparación media

**Puntuación de calidad** 61/100 · métricas del 2026-11-16 · [cómo se calcula](../calidad.md)

## ¿Qué es?

GPT Researcher, agente open source de investigación profunda en web y documentos locales, de @assafelovic. Licencia Apache-2.0. Existe desde 2023; última versión: v3.8.0 (9 de noviembre de 2026).

## ¿Qué hace?

Planifica una investigación, consulta múltiples fuentes y genera informes detallados con citas. Admite investigación híbrida web más MCP (GitHub, bases de datos, APIs) y se puede usar como skill de Claude.

## ¿Cómo lo hace?

Requiere Python 3.12+. Se instala con `pip install gpt-researcher` o desde el repo (servidor FastAPI con uvicorn), y como skill con `npx skills add assafelovic/gpt-researcher`. El buscador se elige con `RETRIEVER` (por ejemplo `tavily,mcp`) y necesita claves de LLM y de búsqueda.

## ¿Con qué otros repos se combina?

| Repo | Para qué juntarlos | Orden de instalación y cuidados |
|---|---|---|
| [Claude Code](claude-code.md) | Instalable como skill de Claude. | Añade la skill con `npx skills add`. |
| [firecrawl](firecrawl.md) | Scraping de páginas difíciles. (combinación por arquitectura) | Usa Firecrawl como fuente o vía MCP. |
| [Ollama](ollama.md) | Modelos locales. (combinación por arquitectura) | Configura el LLM a través de un proveedor compatible. |
| [SearXNG](searxng.md) | Combinación recíproca: SearXNG lo enlaza como «Usarlo como motor de búsqueda (retriever Searx) de GPT Researcher». | Orden indicado desde SearXNG: Despliega SearXNG con JSON activado y configura su URL en GPT Researcher. |

**Notas:** Alternativas (elige una): storm, vane, local-deep-research. Se quita browser-use de las combinaciones (no hay integración documentada).

Estado en GitHub: activo · último push 2026-11-12 · última versión publicada v3.8.0 (2026-11-09) · licencia declarada Apache-2.0 (consultado el 2026-11-15).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-11-15); no se instaló ni ejecutó. Fuentes: [1](https://github.com/assafelovic/gpt-researcher/blob/main/README.md)</sub>

## Ver similares

Grupo **Agentes de investigación autónoma**: gpt-researcher ocupa la posición 1 de 3 (recomendado). Orden por puntuación de calidad; revisa «Cuándo elegirlo» antes de decidir: no todos cubren lo mismo.

| # | Repo | Puntuación | Cuándo elegirlo |
|---:|---|---:|---|
| 1 | **gpt-researcher** (esta ficha) ⭐ recomendado | 61 | Si buscas esto: agente autónomo que investiga en línea y consolida reportes citados y estructurados. |
| 2 | [STORM](storm.md) | 60 | Si buscas esto: sistema de Stanford que investiga un tema en la web y escribe un informe largo con citas, al estilo Wikipedia. |
| 3 | [local-deep-research](local-deep-research.md) | 55 | Si buscas esto: agente de investigación que combina buscadores, documentos y modelos locales o remotos para elaborar informes con fuentes. |

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | API de IA opcional. Admite endpoints locales compatibles o API; búsqueda y otras herramientas pueden cobrar aparte |
| Claude Code | Dentro del agente: skills o instrucciones |
| Codex | Herramienta MCP para el agente |
| Antigravity | Herramienta MCP para el agente |
| Modelos locales | Modelos locales documentados. El MCP está ahora en gptr-mcp, proyecto compañero con stdio y transportes de red; el skill y el servidor de investigación requieren configuración propia |
| Coste | El coste depende del proveedor o la ruta. Admite endpoints locales compatibles o API; búsqueda y otras herramientas pueden cobrar aparte |
| Equipo | Preparación según la ruta elegida. Python 3.11+; proveedor y buscador; cliente MCP solo si eliges esa ruta |

El MCP está ahora en gptr-mcp, proyecto compañero con stdio y transportes de red; el skill y el servidor de investigación requieren configuración propia

## Cómo empezar

Requiere preparación técnica. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- Python 3.11+
- proveedor y buscador
- cliente MCP solo si eliges esa ruta

1. Abre las instrucciones originales enlazadas y elige tu sistema operativo y una sola ruta de instalación.
2. Prepara los requisitos de la lista en una carpeta o entorno de prueba. Descargar código y tener el programa funcionando son pasos diferentes.
3. Sigue la entrada documentada de abajo y los pasos restantes de la guía; sustituye rutas y valores de ejemplo por los de tu entorno. Si es un comando del agente, úsalo dentro de ese agente.
4. Configura la cuenta, el proveedor o los modelos de la ruta elegida según Acceso y costes. Comprueba qué servicio recibirá tus datos y qué consumo puede generar.

**Entrada documentada (bash):**

```
pip install gpt-researcher
```

Comando copiado literalmente de el README (sección «Run as PIP package»); revisado el 2026-11-16, no ejecutado por Alexandría. Adapta rutas, puertos y variables a tu entorno y sigue el resto de la guía original.

[Instrucciones originales de instalación](https://github.com/assafelovic/gpt-researcher/blob/main/README.md)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar gpt-researcher para mi objetivo y necesito pasos guiados. Lee https://github.com/assafelovic/gpt-researcher/blob/main/README.md. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Haz una pregunta acotada y verifica dos fuentes antes de reutilizar el informe.

**Qué comprobar:** Puedes recuperar contexto y enlaces que respaldan conclusiones.

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Preparar un informe de mercado con fuentes
- Investigar documentación técnica

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| Tu objetivo encaja con estos ejemplos: Preparar un informe de mercado con fuentes; Investigar documentación técnica | Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo |

**Limitaciones:** El MCP está ahora en gptr-mcp, proyecto compañero con stdio y transportes de red; el skill y el servidor de investigación requieren configuración propia

## Stack y modelos

- **Stack:** Python 3.11+; proveedor y buscador; cliente MCP solo si eliges esa ruta
- **Etiquetas:** `automation` `research` `python` `docker`
- **Modo de instalación sugerido:** 📖 **Referencia** — léelo o clónalo; no lo instales de entrada

## Alternativas (elige una)

| Repo | ⭐ | Qué hace |
|---|---:|---|
| [STORM](storm.md) | 31.9k | Sistema de Stanford que investiga un tema en la web y escribe un informe largo con citas, al estilo Wikipedia. |
| [Vane](vane.md) | 38.2k | Motor de respuestas con IA auto-hospedado, alternativa abierta a Perplexity (antes Perplexica). |
| [local-deep-research](local-deep-research.md) | 9.6k | Agente de investigación que combina buscadores, documentos y modelos locales o remotos para elaborar informes con fuentes. |

## Enlaces

- 🐙 GitHub: [assafelovic/gpt-researcher](https://github.com/assafelovic/gpt-researcher)
- 🌐 Web: <https://gptr.dev>
- 🧪 Receta: [Agente de research profundo](../playbooks/agente-de-research-profundo.md)

## Fuentes y alcance de revisión

Acceso revisado el 2026-11-15. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/assafelovic/gpt-researcher/blob/main/README.md)
- [Fuente 2](https://github.com/assafelovic/gptr-mcp/blob/master/README.md)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
