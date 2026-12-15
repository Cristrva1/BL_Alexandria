[🏠 Inicio](../README.md) › [🤖 Automatizar procesos y crear herramientas internas](../categorias/01-automatizaci-n-mensajer-a-crm.md) › Motores de workflow y automatización

# 🧩 activepieces

> Plataforma open-source de automatización con IA, alternativa extensible a Zapier que conecta apps mediante flujos low-code y "pieces" reutilizables.

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 25.5k | MIT + licencia Enterprise (packages/ee/) | TypeScript | 2026-06-23 |

**Ejecución** 🔀 híbrido · **Rol** ⚙️ plataforma · **Setup** 🟡 medio · **MCP** 🔌 sí

**Nivel:** 2 Intermedio — preparación media; varios servicios con Docker Compose

**Puntuación de calidad** 65/100 · métricas del 2026-12-15 · [cómo se calcula](../calidad.md)

> ⚠️ **Licencia revisada el 2026-11-16:** MIT + licencia Enterprise (packages/ee/). El código fuera de packages/ee/ es MIT; lo de ee/ requiere licencia comercial. Fuente: [LICENSE](https://github.com/activepieces/activepieces/blob/main/LICENSE). GitHub la marca como NOASSERTION.

## ¿Qué es?

Plataforma de automatización con IA de código abierto, presentada como reemplazo libre de Zapier. La edición comunitaria tiene licencia MIT y las funciones Enterprise una licencia comercial; el proyecto es activo, con versiones mensuales.

## ¿Qué hace?

Permite que personas sin perfil técnico construyan flujos en un editor sin código, mientras los desarrolladores crean las integraciones. Conecta Google Sheets, OpenAI, Discord, RSS y más de 200 servicios, incluye piezas nativas de IA para probar proveedores o crear agentes, y pasos de intervención humana como esperas y aprobaciones. Todas sus piezas (más de 280) se exponen también como servidores MCP para usarlas desde Claude Desktop, Cursor o Windsurf.

## ¿Cómo lo hace?

Cada integración es una «pieza»: un paquete npm escrito en TypeScript con tipado estricto, publicado en npmjs.com y con recarga en caliente para desarrollo local; según su README, la comunidad aporta el 60 % de las piezas. El constructor visual ejecuta los flujos sobre esas piezas y un SDK de IA ayuda a crear flujos dentro del editor. Se autoaloja (incluso en redes aisladas) o se usa en la nube del proveedor; la guía de despliegue está en su documentación.

## ¿Con qué otros repos se combina?

| Repo | Para qué juntarlos | Orden de instalación y cuidados |
|---|---|---|
| [NocoDB](nocodb.md) | Activepieces tiene una pieza de NocoDB para crear o actualizar registros desde un flujo, útil como base de datos tipo hoja de cálculo para los resultados. | NocoDB primero y un token de API; después la conexión en la pieza. |
| [Claude Code](claude-code.md) | Las piezas se exponen como servidores MCP, así que un agente de código puede usar las integraciones de Activepieces como herramientas. | Activepieces en marcha; luego registra el servidor MCP de las piezas en el cliente. |
| [litellm](litellm.md) | Centraliza las llamadas de IA de los flujos en un gateway compatible con OpenAI con presupuestos y registro de gasto (combinación por arquitectura). | LiteLLM primero; usa su URL y una clave virtual en las piezas que acepten un endpoint compatible con OpenAI. |

## Usado por

Repos que lo citan en sus combinaciones sin que figuren arriba (61). La lista se genera automáticamente; el motivo está en la ficha de cada uno.

[AdGuardHome](adguardhome.md) · [Anytype Desktop](anytype-ts.md) · [Appsmith](appsmith.md) · [audiobookshelf](audiobookshelf.md) · [Baileys](baileys.md) · [Baserow](baserow.md) · [Bitwarden Clients](bitwarden-clients.md) · [Botpress](botpress.md) · [Budibase](budibase.md) · [cal.diy](cal-diy.md) · [CasaOS](casaos.md) · [changedetection.io](changedetection.md) · [chatwoot](chatwoot.md) · [cloud-mail](cloud-mail.md) · [coolify](coolify.md) · [crm](compai-crm.md) · [daily_stock_analysis](daily-stock-analysis.md) · [Documenso](documenso.md) · [docuseal](docuseal.md) · [Easy!Appointments](easyappointments.md) · [ERPNext](erpnext.md) · [EspoCRM](espocrm.md) · [firecrawl](firecrawl.md) · [Firefly III](firefly-iii.md) · [fluxer](fluxer.md) · [FreeScout](freescout.md) · [GitHub CLI](cli.md) · [Grist](grist-core.md) · [Jina Reader](jina-reader.md) · [listmonk](listmonk.md) · [Matomo](matomo.md) · [Mattermost](mattermost.md) · [mautic](mautic.md) · [Maxun](maxun.md) · [Memos](memos.md) · [Odoo](odoo.md) · [open-notebook](open-notebook.md) · [open-sol-bot](open-sol-bot.md) · [Plausible Analytics](plausible.md) · [posthog](posthog.md) · [postiz-app](postiz-app.md) · [public-apis](public-apis.md) · [py-sdk](py-sdk.md) · [Qdrant](qdrant.md) · [RAGFlow](ragflow.md) · [Redash](redash.md) · [Rocket.Chat](rocket-chat.md) · [RSSHub](rsshub.md) · [Selenium](selenium.md) · [signal-cli](signal-cli.md) · [Skyvern](skyvern.md) · [Stirling-PDF](stirling-pdf.md) · [supabase](supabase.md) · [Teable](teable.md) · [ToolJet](tooljet.md) · [twenty-main](twenty-main.md) · [Umami](umami.md) · [WAHA](waha.md) · [whatsapp-web.js](whatsapp-web-js.md) · [whatsmeow](whatsmeow.md) · [Zammad](zammad.md)

**Notas:** Sin alternativas declaradas. Antes de usarlo comercialmente, revisa qué funciones caen en la licencia Enterprise.

Estado en GitHub: activo · último push 2026-11-15 · última versión publicada 0.93.0 (2026-11-08) · licencia declarada no estándar (NOASSERTION) (consultado el 2026-11-15).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-11-15); no se instaló ni ejecutó. Fuentes: [1](https://github.com/activepieces/activepieces/blob/main/README.md) · [2](https://www.activepieces.com/pieces/nocodb)</sub>

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | API de IA opcional. La edición, licencia y alojamiento elegidos determinan el coste; las piezas de IA usan sus proveedores |
| Claude Code | Herramienta MCP para el agente |
| Codex | Herramienta MCP para el agente |
| Antigravity | Herramienta MCP para el agente |
| Modelos locales | Modelo local no documentado. El MCP documentado usa un endpoint de la instancia y autenticación; hay que conceder acceso al cliente y las piezas y servicios conservan sus propios requisitos |
| Coste | El coste depende del proveedor o la ruta. La edición, licencia y alojamiento elegidos determinan el coste; las piezas de IA usan sus proveedores |
| Equipo | Preparación según la ruta elegida. Docker Compose con PostgreSQL y Redis, o una cuenta alojada |

El MCP documentado usa un endpoint de la instancia y autenticación; hay que conceder acceso al cliente y las piezas y servicios conservan sus propios requisitos

## Cómo empezar

Requiere preparación técnica. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- Docker Compose con PostgreSQL y Redis, o una cuenta alojada

1. Abre las instrucciones originales enlazadas y elige tu sistema operativo y una sola ruta de instalación.
2. Prepara los requisitos de la lista en una carpeta o entorno de prueba. Descargar código y tener el programa funcionando son pasos diferentes.
3. Sigue la entrada documentada de abajo y los pasos restantes de la guía; sustituye rutas y valores de ejemplo por los de tu entorno. Si es un comando del agente, úsalo dentro de ese agente.
4. Configura la cuenta, el proveedor o los modelos de la ruta elegida según Acceso y costes. Comprueba qué servicio recibirá tus datos y qué consumo puede generar.

**Entrada documentada (bash):**

```
docker run -d --name activepieces -p 8080:80 -v ~/.activepieces:/root/.activepieces -e AP_DB_TYPE=PGLITE -e AP_REDIS_TYPE=MEMORY -e AP_FRONTEND_URL="http://localhost:8080" activepieces/activepieces:latest
```

Comando copiado literalmente de la documentación del repositorio (sección «Install»); revisado el 2026-11-16, no ejecutado por Alexandría. Adapta rutas, puertos y variables a tu entorno y sigue el resto de la guía original.

[Instrucciones originales de instalación](https://github.com/activepieces/activepieces/blob/main/docs/install/options/docker.mdx)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar activepieces para mi objetivo y necesito pasos guiados. Lee https://github.com/activepieces/activepieces/blob/main/docs/install/options/docker.mdx. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Crea un flujo con un disparador de prueba y una acción de texto.

**Qué comprobar:** El historial del flujo muestra la entrada y la salida de la acción.

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Pasar respuestas de un formulario a una aplicación de negocio
- Solicitar aprobación humana antes de continuar una automatización

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| Tu objetivo encaja con estos ejemplos: Pasar respuestas de un formulario a una aplicación de negocio; Solicitar aprobación humana antes de continuar una automatización | Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo |

**Limitaciones:** El MCP documentado usa un endpoint de la instancia y autenticación; hay que conceder acceso al cliente y las piezas y servicios conservan sus propios requisitos

## Stack y modelos

- **Stack:** Docker Compose con PostgreSQL y Redis, o una cuenta alojada
- **Etiquetas:** `automation` `typescript` `docker`
- **Modo de instalación sugerido:** 🐳 **Servicio Docker** — levántalo con Docker cuando el proyecto lo necesite

## Enlaces

- 🐙 GitHub: [activepieces/activepieces](https://github.com/activepieces/activepieces)
- 🌐 Web: <https://www.activepieces.com>

## Fuentes y alcance de revisión

Acceso revisado el 2026-11-15. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/activepieces/activepieces/blob/main/README.md)
- [Fuente 2](https://www.activepieces.com/docs/mcp/overview)
- [Fuente 3](https://www.activepieces.com/blog/activepieces-tutorial-for-building-your-first-workflow)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
