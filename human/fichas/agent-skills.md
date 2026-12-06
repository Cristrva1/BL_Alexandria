[🏠 Inicio](../README.md) › [🧠 Skills, plugins y métodos para agentes](../categorias/02-skills-prompts-gu-as-de-agente.md) › Metodologías y harness para agentes de código

# 🧭 Agent Skills (Addy Osmani)

> Colección de Addy Osmani con skills de ingeniería para especificar, planificar, construir, verificar y revisar software con agentes.

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 118k | MIT | JavaScript | 2026-11-10 |

**Ejecución** 🏠 local · **Rol** 🎨 skill/prompt · **Setup** 🟢 fácil

**Nivel:** 1 Básico — preparación sencilla; se instala dentro de un agente (skill, plugin o MCP)

**Puntuación de calidad** 61/100 · métricas del 2026-11-16 · [cómo se calcula](../calidad.md)

## ¿Qué es?

Skills de ingeniería de Addy Osmani (MIT) para agentes de código, centradas en procesos de nivel producción. Activas (0.6.19).

## ¿Qué hace?

26 skills (25 del ciclo de desarrollo y la meta-skill `using-agent-skills`) y 10 comandos: `/spec`, `/plan`, `/build`, `/test`, `/constraints`, `/review`, `/webperf`, `/a11y`, `/code-simplify` y `/ship`. `/build auto` pide aprobar el plan una sola vez, implementa cada tarea con pruebas y commit propio, y se detiene ante fallos o pasos arriesgados. Incluye `interview-me`, que pregunta de una en una hasta entender lo que quieres, y `constraint-driven-development`, que acuerda un nivel de calidad y lo deja en CONSTRAINTS.md.

## ¿Cómo lo hace?

Se instalan con `npx skills add addyosmani/agent-skills` (todas o `--skill` por separado); como plugin de Claude Code (`/plugin marketplace add addyosmani/agent-skills` y `/plugin install agent-skills@addy-agent-skills`), donde `/review` se usa como `/agent-skills:review`; en Codex con `codex plugin marketplace add addyosmani/agent-skills` y `codex plugin add agent-skills@agent-skills`; en Antigravity con `agy plugin install https://github.com/addyosmani/agent-skills.git`, y en Gemini CLI con `gemini skills install` y `--path skills`.

## ¿Con qué otros repos se combina?

| Repo | Para qué juntarlos | Orden de instalación y cuidados |
|---|---|---|
| [Claude Code](claude-code.md) | Plugin oficial; los comandos se instalan con su espacio de nombres. | Usa la forma con espacio de nombres si choca con `/review`. |
| [Codex CLI](codex.md) | Plugin documentado para Codex, además de la instalación con skills CLI. | `codex plugin marketplace add addyosmani/agent-skills` y `codex plugin add agent-skills@agent-skills`. |
| [Gemini CLI](gemini-cli.md) | Guía de instalación documentada. | Sigue la sección de Gemini CLI. |
| [plugins](plugins.md) | Combinación recíproca: plugins lo enlaza como «Skills de ingeniería con guía de instalación para Cursor». | Orden indicado desde plugins: Sigue la sección de Cursor. |

**Notas:** Alternativa (elige una): superpowers.

Estado en GitHub: activo · último push 2026-11-14 · última versión publicada 0.6.16 (2026-11-14) · licencia declarada MIT (consultado el 2026-11-15).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-12-05); no se instaló ni ejecutó. Fuentes: [1](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/README.md)</sub>

## Ver similares

Grupo **Metodologías y harness para agentes de código**: Agent Skills (Addy Osmani) ocupa la posición 3 de 4 (alternativa). Orden por puntuación de calidad; revisa «Cuándo elegirlo» antes de decidir: no todos cubren lo mismo.

| # | Repo | Puntuación | Cuándo elegirlo |
|---:|---|---:|---|
| 1 | [ECC](ecc.md) ⭐ recomendado | 70 | Si quieres un sistema completo de skills, hooks y configuración adaptable a varios agentes. |
| 2 | [gstack](gstack.md) | 64 | Si quieres el flujo de planificar, implementar, revisar y probar que usa Garry Tan con Claude Code. |
| 3 | **Agent Skills (Addy Osmani)** (esta ficha) | 61 | Si quieres skills de ingeniería portables en el formato Agent Skills. |
| 4 | [superpowers](superpowers.md) | 57 | Si quieres que el agente siga TDD, planificación y revisión de forma disciplinada. |

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | Sin clave propia de API de IA en la ruta básica. El repositorio aporta instrucciones; el modelo se factura por el acceso del agente |
| Claude Code | Dentro del agente: skills o instrucciones |
| Codex | Dentro del agente: skills o instrucciones |
| Antigravity | Dentro del agente: skills o instrucciones |
| Modelos locales | La función básica no necesita un modelo. Los comandos de barra solo existen en Claude Code y Gemini CLI. En Codex las skills se invocan con @; en algunas versiones de Antigravity CLI los comandos heredados no aparecen aunque el plugin se instale, y en GitHub Copilot las skills se usan por su nombre. |
| Coste | Consumo del agente que ya utilizas. El repositorio aporta instrucciones; el modelo se factura por el acceso del agente |
| Equipo | Preparación según la ruta elegida. Node.js y un agente compatible;  instalar solo las skills necesarias |

Los comandos de barra solo existen en Claude Code y Gemini CLI. En Codex las skills se invocan con @; en algunas versiones de Antigravity CLI los comandos heredados no aparecen aunque el plugin se instale, y en GitHub Copilot las skills se usan por su nombre.

## Cómo empezar

Se configura en tu agente. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- Node.js y un agente compatible
-  instalar solo las skills necesarias

1. Elige una ruta de instalación: npx skills para copiar skills sueltas, o el plugin de tu agente. Los 10 comandos existen en Claude Code y Gemini CLI; en Codex (CLI v0.122 o superior) las skills se invocan con @, por ejemplo @spec-driven-development, y en Antigravity o Copilot se llaman por su nombre.
2. En un proyecto de prueba, instala primero una sola skill, por ejemplo interview-me.
3. Pide al agente que te entreviste sobre una función pequeña y responde una pregunta cada vez.
4. Cuando el resumen te parezca correcto, pide la especificación y el plan (/spec y /plan en Claude Code, o las skills spec-driven-development y planning-and-task-breakdown en otros agentes) antes de dejar que escriba código.

**Entrada documentada (bash):**

```
npx skills add addyosmani/agent-skills --skill interview-me   # una sola skill
npx skills add addyosmani/agent-skills --list                 # ver las 26 antes de instalar
```

Instalación revisada en documentos; no ejecutada por Alexandría. Los comandos conservan la sintaxis del autor: adapta la activación del entorno y las variables a tu sistema.

[Instrucciones originales de instalación](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/README.md)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar Agent Skills (Addy Osmani) para mi objetivo y necesito pasos guiados. Lee https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/README.md. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Instala solo la skill interview-me y pídele que te entreviste sobre una función pequeña antes de escribir código.

**Qué comprobar:** El agente hace una pregunta cada vez y termina con un resumen de lo que quieres construir.

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Preparar una especificación antes de escribir una funcionalidad
- Revisar un diff con criterios de calidad y pruebas

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| Tu objetivo encaja con estos ejemplos: Preparar una especificación antes de escribir una funcionalidad; Revisar un diff con criterios de calidad y pruebas | Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo |

**Limitaciones:** Los comandos de barra solo existen en Claude Code y Gemini CLI. En Codex las skills se invocan con @; en algunas versiones de Antigravity CLI los comandos heredados no aparecen aunque el plugin se instale, y en GitHub Copilot las skills se usan por su nombre.

## Stack y modelos

- **Stack:** Node.js y un agente compatible;  instalar solo las skills necesarias
- **Etiquetas:** `skills` `coding-agent`
- **Modo de instalación sugerido:** 📖 **Referencia** — léelo o clónalo; no lo instales de entrada

## Alternativas (elige una)

| Repo | ⭐ | Qué hace |
|---|---:|---|
| [superpowers](superpowers.md) | 318k | Metodología completa de desarrollo para agentes construida sobre skills composables más instrucciones que aseguran que el agente realmente las invoque. |

## Enlaces

- 🐙 GitHub: [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills)
- 🌐 Web: <https://skills.addy.ie>

## Fuentes y alcance de revisión

Acceso revisado el 2026-12-05. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/README.md)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
