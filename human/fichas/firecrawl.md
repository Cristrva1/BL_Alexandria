[🏠 Inicio](../README.md) › [🕷️ Buscar, extraer y monitorear información web](../categorias/04-scraping-b-squeda-research-web.md) › Crawlers y extracción para IA

# 🔥 firecrawl

> Convierte páginas autorizadas en Markdown y mapas de enlaces mediante un programa local, un servidor autoalojado o el servicio de Firecrawl.

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 202k | AGPL-3.0 | TypeScript | 2026-06-23 |

**Ejecución** 🔀 híbrido · **Rol** ⚙️ plataforma · **Setup** 🟡 medio · **MCP** 🔌 sí

**Nivel:** 2 Intermedio — preparación media

**Puntuación de calidad** 71/100 · métricas del 2026-11-16 · [cómo se calcula](../calidad.md)

## ¿Qué es?

Herramienta para leer páginas y preparar Markdown para un buscador documental o un asistente. Ofrece Firecrawl Local, un servidor autoalojado y un servicio alojado.

## ¿Qué hace?

Extrae el contenido de una página o genera un mapa de enlaces. La primera prueba procesa una sola página estática con el programa local y conserva el texto en Markdown.

## ¿Cómo lo hace?

Firecrawl Local se instala con Cargo y procesa la primera página sin cuenta ni modelo. Las páginas dinámicas pueden requerir Chrome o Chromium. La API alojada añade servicios de búsqueda y datos. Si instalas el servidor Docker, revisa el aviso de seguridad y usa una versión que incorpore su corrección.

## ¿Con qué otros repos se combina?

| Repo | Para qué juntarlos | Orden de instalación y cuidados |
|---|---|---|
| [activepieces](activepieces.md) | Activepieces tiene una pieza oficial `firecrawl` para usar firecrawl en flujos. | firecrawl en marcha con sus credenciales; después añade la pieza `firecrawl` en un flujo de Activepieces. |
| [Claude Code](claude-code.md) | Dar al agente scraping y búsqueda con el servidor MCP oficial firecrawl-mcp. | Añade `firecrawl-mcp` a la configuración MCP con tu clave. |
| [gpt-researcher](gpt-researcher.md) | Usar Firecrawl como scraper de GPT Researcher, documentado en su guía de scraping. | Define el scraper Firecrawl y su clave en la configuración de GPT Researcher. |

## Usado por

Repos que lo citan en sus combinaciones sin que figuren arriba (13). La lista se genera automáticamente; el motivo está en la ficha de cada uno.

[ai-engineering-hub](ai-engineering-hub.md) · [Awesome LLM Apps](awesome-llm-apps.md) · [awesome-web-scraping](awesome-web-scraping.md) · [CAMEL](camel.md) · [chatwoot](chatwoot.md) · [deer-flow](deer-flow.md) · [Meilisearch](meilisearch.md) · [onyx](onyx.md) · [OpenBot](openbot.md) · [PDF Inspector](pdf-inspector.md) · [public-apis](public-apis.md) · [social-media-agent](social-media-agent.md) · [Stagehand](stagehand.md)

**Notas:** Alternativas (elige una): jina-reader. Se quita la combinación con crawl4ai por solaparse como crawler. Coincidencia de nombre: el producto «Alexandria» de Firecrawl no tiene relación con esta biblioteca. Respeta los términos de uso y robots.txt de cada sitio y la normativa de datos personales.

Estado en GitHub: activo · último push 2026-11-16 · última versión publicada v2.11.0 (2026-06-19) · licencia declarada AGPL-3.0 (consultado el 2026-11-15).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-11-15); no se instaló ni ejecutó. Fuentes: [1](https://github.com/firecrawl/firecrawl/blob/7c16513e6ada9df5d9a6cfa6a1a1cfda3c841f9d/apps/local/README.md) · [2](https://github.com/firecrawl/firecrawl/blob/6b13b35fe49c5b25349af8772bd63c2882d5f41b/README.md) · [3](https://github.com/firecrawl/firecrawl/security/advisories/GHSA-3p54-jg6f-68r8) · [4](https://github.com/firecrawl/firecrawl/blob/main/README.md) · [5](https://docs.firecrawl.dev/mcp-server) · [6](https://n8n.io/integrations/firecrawl/) · [7](https://docs.gptr.dev/docs/gpt-researcher/gptr/scraping) · [8](https://github.com/activepieces/activepieces/tree/main/packages/pieces/community/firecrawl)</sub>

## Ver similares

Grupo **Crawlers que entregan contenido listo para LLM**: firecrawl ocupa la posición 2 de 3 (alternativa). Orden por puntuación de calidad; revisa «Cuándo elegirlo» antes de decidir: no todos cubren lo mismo.

| # | Repo | Puntuación | Cuándo elegirlo |
|---:|---|---:|---|
| 1 | [crawl4ai](crawl4ai.md) ⭐ recomendado | 72 | Si buscas esto: librería open-source de crawling y extracción web a gran escala con foco en fiabilidad, velocidad y costo, pensada explícitamente para generar datos listos para IA. |
| 2 | **firecrawl** (esta ficha) | 71 | Si buscas esto: plataforma y API para buscar, scrapear, mapear e interactuar con la web a escala, devolviendo contenido limpio y apto para agentes desde sitios complejos con JavaScript. |
| 3 | [Jina Reader](jina-reader.md) | 52 | Si buscas esto: servicio que convierte cualquier URL en Markdown listo para LLM con solo anteponer r.jina.ai. |

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | API de IA opcional. La extracción y el mapa básicos funcionan localmente sin clave de Firecrawl. La búsqueda y los proveedores de datos alojados tienen acceso y límites propios. |
| Claude Code | Herramienta MCP para el agente |
| Codex | Herramienta MCP para el agente |
| Antigravity | Herramienta MCP para el agente |
| Modelos locales | La función básica no necesita un modelo. El ejecutable local procesa páginas sin modelo de IA para la prueba básica. Si necesitas renderizar JavaScript, usa Chrome o Chromium. |
| Coste | El coste depende del proveedor o la ruta. El programa local tiene licencia AGPL-3.0 y la prueba de una página pública no consume créditos de Firecrawl. La nube y el alojamiento propio tienen otros costos. |
| Equipo | Preparación según la ruta elegida. Rust, Cargo y compilador de C para instalar. Chrome o Chromium para páginas dinámicas. Node.js 22 o posterior para el conector MCP local. |

El MCP local se documenta para Claude Code y Codex. El acceso de cada asistente y el servicio alojado de Firecrawl tienen condiciones independientes. La configuración en Antigravity usa su soporte MCP genérico. La instalación automática de Firecrawl Local no lo incluye entre los clientes documentados.

## Cómo empezar

Requiere preparación técnica. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- Rust y Cargo
- Compilador de C
- Carpeta de prueba

1. En macOS o Linux, prepara Rust, Cargo y un compilador de C. Usa una carpeta de prueba.
2. Instala Firecrawl Local con el comando de la documentación y comprueba la versión con firecrawl-local --version.
3. Ejecuta firecrawl-local scrape https://example.com --markdown para la primera prueba con una sola página estática.
4. Antes de usarlo con un agente, revisa los permisos del conector. El parámetro --public-only limita el acceso a direcciones públicas en las operaciones que lo admiten.

**Entrada documentada (bash):**

```
cargo install firecrawl-local
```

Evidencia documental y pruebas del mantenedor para la versión 0.1.1. Alexandría no ejecutó la instalación ni probó los clientes.

[Instrucciones originales de instalación](https://github.com/firecrawl/firecrawl/blob/7c16513e6ada9df5d9a6cfa6a1a1cfda3c841f9d/apps/local/README.md)

[Abrir la web o descarga indicada por el autor](https://github.com/firecrawl/firecrawl/blob/7c16513e6ada9df5d9a6cfa6a1a1cfda3c841f9d/apps/local/README.md)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar firecrawl para mi objetivo y necesito pasos guiados. Lee https://github.com/firecrawl/firecrawl/blob/7c16513e6ada9df5d9a6cfa6a1a1cfda3c841f9d/apps/local/README.md. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Extrae en Markdown el contenido de example.com con Firecrawl Local.

**Qué comprobar:** Aparecen el título Example Domain y el texto principal de la página en la terminal.

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Preparar páginas para un buscador documental
- Crear un mapa de URLs de una web propia

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| Tu objetivo encaja con estos ejemplos: Preparar páginas para un buscador documental; Crear un mapa de URLs de una web propia | Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo |

**Limitaciones:** La extracción local trabaja sin modelo y requiere Chromium para páginas dinámicas. Los límites de acceso al servicio alojado son independientes. El servidor en Docker tiene su propio historial de seguridad.

## Stack y modelos

- **Stack:** Rust, Cargo y compilador de C para instalar. Chrome o Chromium para páginas dinámicas. Node.js 22 o posterior para el conector MCP local.
- **Etiquetas:** `scraping` `typescript` `docker`
- **Modo de instalación sugerido:** 📖 **Referencia** — léelo o clónalo; no lo instales de entrada

## Alternativas (elige una)

| Repo | ⭐ | Qué hace |
|---|---:|---|
| [Jina Reader](jina-reader.md) | 12.3k | Servicio que convierte cualquier URL en Markdown listo para LLM con solo anteponer r.jina.ai. |

## Enlaces

- 🐙 GitHub: [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl)
- 🌐 Web: <https://firecrawl.dev>

## Fuentes y alcance de revisión

Acceso revisado el 2026-12-04. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/firecrawl/firecrawl/blob/7c16513e6ada9df5d9a6cfa6a1a1cfda3c841f9d/apps/local/README.md)
- [Fuente 2](https://github.com/firecrawl/firecrawl/blob/6b13b35fe49c5b25349af8772bd63c2882d5f41b/README.md)
- [Fuente 3](https://github.com/firecrawl/firecrawl/security/advisories/GHSA-3p54-jg6f-68r8)
- [Fuente 4](https://github.com/firecrawl/firecrawl/actions/runs/44389465560)
- [Fuente 5](https://antigravity.google/docs/ide/mcp)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
