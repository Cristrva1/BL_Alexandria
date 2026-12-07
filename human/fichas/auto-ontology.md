[🏠 Inicio](../README.md) › [📊 Dashboards, analítica y mapas](../categorias/10-anal-tica-visualizaci-n.md) › BI, dashboards y chat con datos

# ⚙️ NVIDIA Auto Ontology

> Redacta una ontología de negocio a partir de tus bases de datos y la ofrece a agentes por MCP, CLI y API para responder preguntas con su SQL.

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 19.3k | Apache-2.0 | Python | 2026-12-05 |

**Ejecución** 🔀 híbrido · **Rol** ⚙️ plataforma · **Setup** 🔴 pesado · **MCP** 🔌 sí

**Nivel:** 3 Avanzado — preparación pesada; varios servicios con Docker Compose

**Puntuación de calidad** 69/100 · métricas del 2026-12-05 · [cómo se calcula](../calidad.md)

## ¿Qué es?

Biblioteca abierta de NVIDIA (Apache-2.0) que redacta una ontología a partir del contexto que ya existe en tus sistemas y la sirve a agentes. Su primer caso de uso es responder preguntas sobre datos estructurados con SQL (text-to-SQL).

## ¿Qué hace?

Lee esquemas, metadatos e historial de consultas, propone términos de negocio con sus relaciones y concilia definiciones distintas entre sistemas. Las personas revisan el borrador y lo certifican con preguntas reales. En Chat, cada respuesta muestra su SQL y las filas, y el agente comprueba antes si la pregunta se puede responder con esos datos.

## ¿Cómo lo hace?

Se despliega con Docker Compose: web en Next.js, backend e ingesta en FastAPI, Postgres con pgvector y un servidor MCP de solo lectura (FastMCP) con herramientas como `check_answerable` y `ask_question`. Usa cuatro roles de modelo configurables con modelos NVIDIA NIM o endpoints compatibles con OpenAI, y es compatible con Apache Ossie para intercambiar modelos semánticos.

## ¿Con qué otros repos se combina?

| Repo | Para qué juntarlos | Orden de instalación y cuidados |
|---|---|---|
| [Claude Code](claude-code.md) | Cliente MCP para consultar la ontología con `ask_question` y `check_answerable` desde el agente. | Arranca Auto Ontology y después registra su servidor MCP en el agente. |
| [Codex CLI](codex.md) | Cliente MCP que puede usar las mismas herramientas de solo lectura. | Arranca Auto Ontology y después registra su servidor MCP en Codex. |
| [MCP Inspector](mcp-inspector.md) | Permite comprobar qué herramientas expone el servidor MCP antes de dárselas a un agente. | Arranca el servidor MCP y ábrelo con el inspector. |
| [vLLM](vllm.md) | Sirve modelos propios con una API compatible con OpenAI y salida estructurada para los roles de Auto Ontology. | Levanta vLLM y apunta las variables <ROLE>_ENDPOINT a su URL. |
| [litellm](litellm.md) | Pasarela compatible con OpenAI para repartir los cuatro roles de modelo entre proveedores. | Configura LiteLLM y usa su URL como endpoint de cada rol. |

**Notas:** Alternativa (elige una): wrenai, otra capa semántica para preguntas sobre datos.

Estado en GitHub: activo · último push 2026-12-04 · última versión publicada v1.3.0 (2026-11-24) · licencia declarada Apache-2.0 (consultado el 2026-12-05).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-12-05); no se instaló ni ejecutó. Fuentes: [1](https://github.com/NVIDIA/auto-ontology/blob/d1bc33e456f7fbfee792e6e7d2d7c681fc8a6755/README.md) · [2](https://github.com/NVIDIA/auto-ontology/actions/runs/47274669889)</sub>

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | Depende de la ruta elegida. Necesita cuatro modelos (razonamiento, rápido, embeddings y reordenación). Por defecto usa la clave de build.nvidia.com; también acepta NIM autoalojado o cualquier endpoint compatible con OpenAI que admita salida estructurada. |
| Claude Code | Herramienta MCP para el agente |
| Codex | Herramienta MCP para el agente |
| Antigravity | Integración no documentada |
| Modelos locales | Modelos locales documentados. Puedes apuntar cada rol a modelos propios con <ROLE>_ENDPOINT, <ROLE>_API_KEY y <ROLE>_MODEL. Usa el mismo modelo de embeddings para la ingesta y las consultas. |
| Coste | El coste depende del proveedor o la ruta. El código es Apache-2.0. build.nvidia.com anuncia inferencia gratuita con sus modelos, sujeta a límites de uso; revisa sus condiciones. Los endpoints propios consumen tu hardware o tu proveedor. |
| Equipo | Preparación según la ruta elegida. Docker con Compose v2, uv y una base de datos de prueba. Con modelos remotos funciona sin GPU local. |

El servidor MCP de solo lectura usa HTTP; su documentación muestra Cursor y Claude Desktop, y otros clientes MCP como Claude Code o Codex pueden conectarse del mismo modo. Cada llamada se ejecuta con los permisos del usuario que inició sesión en Auto Ontology; el modelo del agente y los modelos de la ontología se pagan por separado.

## Cómo empezar

Requiere preparación técnica. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- Un entorno de instalación o servidor y las dependencias indicadas por el README.

1. En una máquina de confianza con Docker Compose v2 y uv, clona el repositorio y copia .env.example como .env.
2. Escribe la clave de modelos y sustituye cada contraseña de ejemplo: Compose publica todos los servicios en el equipo.
3. Arranca solo Postgres con docker compose up -d --wait postgres, carga la base de ejemplo con el script de auto-ontology-eval y arranca el resto con docker compose up -d --build.
4. Entra con la cuenta de administrador, activa la compilación semántica en Settings y espera a que termine antes de preguntar en Chat.

**Entrada documentada (consulta la sintaxis original):**

```
docker compose up -d --build
```

Comando de entrada seleccionado y presente en la fuente revisada; consulta la instalación completa y sus requisitos. No se ha ejecutado este proyecto.

[Instrucciones originales de instalación](https://github.com/NVIDIA/auto-ontology/blob/main/README.md)

[Abrir la web o descarga indicada por el autor](https://github.com/NVIDIA/auto-ontology/blob/d1bc33e456f7fbfee792e6e7d2d7c681fc8a6755/README.md#quickstart)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar NVIDIA Auto Ontology para mi objetivo y necesito pasos guiados. Lee https://github.com/NVIDIA/auto-ontology/blob/main/README.md. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Con la base de ejemplo Wide World Importers cargada, pregunta en Chat por los ingresos de USB food flash drive - sushi roll en Pennsylvania en junio de 2015.

**Qué comprobar:** La respuesta indica 588,80 dólares a partir de 3 líneas de factura y muestra la consulta SQL que la produjo.

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Dar a un agente definiciones comunes de ingresos, clientes y pedidos antes de que escriba SQL
- Comprobar si una pregunta de negocio se puede responder con los datos disponibles antes de calcularla

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| Tu objetivo encaja con estos ejemplos: Dar a un agente definiciones comunes de ingresos, clientes y pedidos antes de que escriba SQL; Comprobar si una pregunta de negocio se puede responder con los datos disponibles antes de calcularla | Solo necesitas un panel de gráficos o no puedes mantener una pila Docker con varios servicios y puertos expuestos. |

**Limitaciones:** Revisar la versión, la licencia y los requisitos del README. La revisión es documental y no acredita una instalación ejecutada. Mantén los puertos 3001 y 3002 en una red privada: el servicio de ingesta no tiene autenticación propia y el backend confía en la identidad que le reenvía la web. La versión 1.3.0 solo tiene una ejecución de publicación, que falló; la revisión usa el commit d1bc33e, cuya CI con pruebas pasó.

## Stack y modelos

- **Stack:** Python, Dockerfile, Makefile, docker-compose.yml, pyproject.toml
- **Etiquetas:** `ontología` `text-to-sql` `capa semántica` `mcp` `postgres`
- **Modo de instalación sugerido:** ⏳ **Diferir** — pesado: solo si llega a finalista

## Alternativas (elige una)

| Repo | ⭐ | Qué hace |
|---|---:|---|
| [WrenAI](wrenai.md) | 18.2k | BI generativo: convierte preguntas en SQL fiable a través de una capa semántica gobernada. |

## Enlaces

- 🐙 GitHub: [NVIDIA/auto-ontology](https://github.com/NVIDIA/auto-ontology)

## Fuentes y alcance de revisión

Acceso revisado el 2026-12-05. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/NVIDIA/auto-ontology/blob/main/README.md)
- [Fuente 2](https://github.com/NVIDIA/auto-ontology/blob/d1bc33e456f7fbfee792e6e7d2d7c681fc8a6755/README.md)
- [Fuente 3](https://github.com/NVIDIA/auto-ontology/actions/runs/47274669889)
- [Fuente 4](https://build.nvidia.com)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
