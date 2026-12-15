[🏠 Inicio](../README.md) › [🕸️ Asistentes e investigación con agentes](../categorias/21-asistentes-investigacion.md) › Asistentes autónomos y equipos de agentes

# 🕸️ paperclip

> Servidor y panel para organizar equipos de agentes con objetivos, tareas, presupuestos e historial de trabajo.

## Cuándo elegir esta ficha

Paperclip lidera su grupo por coordinación de equipos y presupuestos. Multica organiza agentes de código sobre un tablero compartido. El aviso de Paperclip identifica la versión 2026.403.0 y no declara corrección. La versión de la captura es posterior, lo que por sí solo no demuestra que el riesgo haya desaparecido.

Referencia de consulta del catálogo.

Revisión documental del 2026-12-14. [Fuente 1](https://github.com/paperclipai/paperclip) · [Fuente 2](https://github.com/paperclipai/paperclip/security/advisories/GHSA-gqqj-85qm-8qhf) · [Fuente 3](https://github.com/multica-ai/multica)

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 114k | MIT | TypeScript | 2026-11-14 |

**Ejecución** 🔀 híbrido · **Rol** ⚙️ plataforma · **Setup** 🔴 pesado

**Nivel:** 3 Avanzado — preparación pesada

**Puntuación de calidad** 68/100 · métricas del 2026-12-15 · [cómo se calcula](../calidad.md)

## ¿Qué es?

Paperclip, servidor Node.js con interfaz React para orquestar equipos de agentes de IA como si fueran una empresa. Licencia MIT. Creado en marzo de 2026; hay lista de espera para un servicio cloud.

## ¿Qué hace?

Defines objetivos de negocio, «contratas» agentes con roles (CEO, CTO…), apruebas la estrategia y fijas presupuestos. Incluye organigramas, gobernanza, seguimiento de tokens y costes por agente o proyecto, y conectores (GitHub, Notion, Railway, MCP).

## ¿Cómo lo hace?

Se inicia con `npx paperclipai@latest onboard --yes` o se prueba con `npx paperclipai test-drive` y una clave de proveedor. Funciona con OpenClaw, Claude Code, Codex, Cursor, Gemini CLI, OpenCode, Hermes y otros.

## ¿Con qué otros repos se combina?

| Repo | Para qué juntarlos | Orden de instalación y cuidados |
|---|---|---|
| [OpenClaw](openclaw.md) | Harness soportado. | Registra OpenClaw como agente. |
| [Claude Code](claude-code.md) | Harness soportado. | Instala Claude Code y asígnalo. |
| [Codex CLI](codex.md) | Harness soportado (`--harness codex`). | Instala Codex y asígnalo. |
| [hermes-agent](hermes-agent.md) | Harness soportado. | Registra Hermes vía su gateway. |

**Notas:** Alternativa (elige una): multica. Conviene vigilar el gasto con presupuestos.

Estado en GitHub: activo · último push 2026-11-16 · última versión publicada v2026.1106.0 (2026-11-06) · licencia declarada MIT (consultado el 2026-11-15).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-11-15); no se instaló ni ejecutó. Fuentes: [1](https://github.com/paperclipai/paperclip/blob/master/README.md) · [2](https://docs.paperclip.ing/connectors/)</sub>

## Ver similares

Grupo **Paneles para coordinar equipos de agentes**: paperclip ocupa la posición 1 de 2 (recomendado). Orden por puntuación de calidad; revisa «Cuándo elegirlo» antes de decidir: no todos cubren lo mismo.

| # | Repo | Puntuación | Cuándo elegirlo |
|---:|---|---:|---|
| 1 | **paperclip** (esta ficha) ⭐ recomendado | 68 | Si quieres organizar un equipo de agentes con objetivos, presupuestos e historial de trabajo desde un panel propio. |
| 2 | [multica](multica.md) | 55 | Si quieres asignar y revisar tareas de agentes de código que usan sus propias CLI y cuentas, y su licencia con condiciones encaja con tu uso. |

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | API de IA opcional. Usa modelos y agentes propios; servidor, proveedores y servicios conectados tienen costes independientes |
| Claude Code | Integración documentada por el proyecto |
| Codex | Integración documentada por el proyecto |
| Antigravity | Integración no documentada |
| Modelos locales | Modelo local no documentado. El panel organiza trabajo y no constituye por sí solo una empresa autónoma; las integraciones Claude y Codex dependen de sus adaptadores y cuentas. En el código revisado el 5 de diciembre de 2026, el adaptador de Codex omite por defecto las aprobaciones y el sandbox de Codex si no se configura otra cosa; revisa esa opción antes de conectar cuentas con acceso a correo u otros servicios (aviso GHSA-gqqj-85qm-8qhf) |
| Coste | El coste depende del proveedor o la ruta. Usa modelos y agentes propios; servidor, proveedores y servicios conectados tienen costes independientes |
| Equipo | Preparación según la ruta elegida. Node 24.11+; pnpm 9.15+ para desarrollo; agentes configurados; proyecto de prueba |

El panel organiza trabajo y no constituye por sí solo una empresa autónoma; las integraciones Claude y Codex dependen de sus adaptadores y cuentas. En el código revisado el 5 de diciembre de 2026, el adaptador de Codex omite por defecto las aprobaciones y el sandbox de Codex si no se configura otra cosa; revisa esa opción antes de conectar cuentas con acceso a correo u otros servicios (aviso GHSA-gqqj-85qm-8qhf)

## Cómo empezar

Requiere preparación técnica. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- Node 24.11+
- pnpm 9.15+ para desarrollo
- agentes configurados
- proyecto de prueba

1. Abre las instrucciones originales enlazadas y elige tu sistema operativo y una sola ruta de instalación.
2. Prepara los requisitos de la lista en una carpeta o entorno de prueba. Descargar código y tener el programa funcionando son pasos diferentes.
3. Sigue la entrada documentada de abajo y los pasos restantes de la guía; sustituye rutas y valores de ejemplo por los de tu entorno. Si es un comando del agente, úsalo dentro de ese agente.
4. Configura la cuenta, el proveedor o los modelos de la ruta elegida según Acceso y costes. Comprueba qué servicio recibirá tus datos y qué consumo puede generar.

**Entrada documentada (bash):**

```
git clone https://github.com/paperclipai/paperclip.git
```

Comando copiado literalmente de el README (sección «Or install it yourself»); revisado el 2026-11-16, no ejecutado por Alexandría. Adapta rutas, puertos y variables a tu entorno y sigue el resto de la guía original.

[Instrucciones originales de instalación](https://github.com/paperclipai/paperclip/blob/master/README.md)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar paperclip para mi objetivo y necesito pasos guiados. Lee https://github.com/paperclipai/paperclip/blob/master/README.md. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Crea una tarea de explicación para un agente y revisa historial y presupuesto antes de activar heartbeats.

**Qué comprobar:** Puedes atribuir una ejecución a su tarea, agente y coste registrado.

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Organizar tareas de varios agentes
- Auditar una propuesta antes de aprobarla

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| necesitas comparar presupuestos, responsabilidades e historial de varios agentes en un panel propio | necesitas conectar cuentas reales sin revisar antes qué puede hacer cada agente con ellas |

**Limitaciones:** El panel organiza trabajo y no constituye por sí solo una empresa autónoma; las integraciones Claude y Codex dependen de sus adaptadores y cuentas. En el código revisado el 5 de diciembre de 2026, el adaptador de Codex omite por defecto las aprobaciones y el sandbox de Codex si no se configura otra cosa; revisa esa opción antes de conectar cuentas con acceso a correo u otros servicios (aviso GHSA-gqqj-85qm-8qhf)

## Stack y modelos

- **Stack:** Node 24.11+; pnpm 9.15+ para desarrollo; agentes configurados; proyecto de prueba
- **Etiquetas:** `asistentes` `acpx` `agent-orchestration` `agent-skills` `agentic-ai` `ai-agents` `ai-engineering` `ai-governance`
- **Modo de instalación sugerido:** ⏳ **Diferir** — pesado: solo si llega a finalista

## Alternativas (elige una)

| Repo | ⭐ | Qué hace |
|---|---:|---|
| [multica](multica.md) | 56.1k | Workspace para asignar y revisar trabajo de agentes de código mediante sus CLI y cuentas propias. |

## Enlaces

- 🐙 GitHub: [paperclipai/paperclip](https://github.com/paperclipai/paperclip)
- 🌐 Web: <https://paperclip.ing>

## Fuentes y alcance de revisión

Acceso revisado el 2026-11-15. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/paperclipai/paperclip/blob/master/README.md)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
