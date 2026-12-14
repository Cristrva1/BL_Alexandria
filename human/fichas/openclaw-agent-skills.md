[🏠 Inicio](../README.md) › [🧠 Skills, plugins y métodos para agentes](../categorias/02-skills-prompts-gu-as-de-agente.md) › Metodologías y harness para agentes de código

# 🎨 OpenClaw Agent Skills

> Colección de habilidades de OpenClaw para revisar lo que hace una aplicación, documentar entregas y preparar un traspaso de trabajo entre agentes.

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 1.1k | MIT | Python | 2026-12-14 |

**Ejecución** 🏠 local · **Rol** 🎨 skill/prompt · **Setup** 🟢 fácil

**Nivel:** 1 Básico — preparación sencilla; se instala dentro de un agente (skill, plugin o MCP)

**Puntuación de calidad** 52/100 · métricas del 2026-12-14 · [cómo se calcula](../calidad.md)

## ¿Qué es?

Un repositorio de habilidades que el equipo de OpenClaw comparte entre sus proyectos.

## ¿Qué hace?

Ofrece instrucciones para verificar resultados visibles, preparar entregas y revisar cambios con un procedimiento repetible.

## ¿Cómo lo hace?

Cada habilidad documenta su alcance en un archivo. El instalador permite listar lo disponible y elegir qué archivos incorporar.

## ¿Con qué otros repos se combina?

| Repo | Para qué juntarlos | Orden de instalación y cuidados |
|---|---|---|
| [OpenClaw](openclaw.md) | Consulta las habilidades de mantenimiento compartidas por los proyectos de OpenClaw. | — |
| [Codex CLI](codex.md) | Usa el formato de habilidades que el repositorio documenta para su CLI. | — |
| [Claude Code](claude-code.md) | Usa la instalación selectiva que documenta el mantenedor para Claude Code. | — |

Estado en GitHub: activo · último push 2026-12-13 · última versión publicada v0.9.1 (2026-12-12) · licencia declarada MIT (consultado el 2026-12-14).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-12-14); no se instaló ni ejecutó. Fuentes: [1](https://github.com/openclaw/agent-skills/blob/main/README.md) · [2](https://github.com/openclaw/agent-skills/blob/v0.9.1/README.md#quick-start) · [3](https://github.com/openclaw/agent-skills/blob/v0.9.1/scripts/install-skills) · [4](https://github.com/openclaw/agent-skills/blob/v0.9.1/skills/behavior-validator/SKILL.md) · [5](https://github.com/openclaw/agent-skills/blob/v0.9.1/package.json) · [6](https://github.com/openclaw/agent-skills/releases/tag/v0.9.1) · [7](https://github.com/openclaw/agent-skills/actions/runs/49147883210) · [8](https://github.com/openclaw/agent-skills/security/advisories)</sub>

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | Sin clave propia de API de IA en la ruta básica. Consultar el inventario o escribir una prueba a mano no requiere una clave de API. |
| Claude Code | Dentro del agente: skills o instrucciones |
| Codex | Dentro del agente: skills o instrucciones |
| Antigravity | Integración no documentada |
| Modelos locales | La función básica no necesita un modelo. La lectura del material y el inventario se hacen sin modelo. La ejecución posterior depende del agente y la habilidad. |
| Coste | El coste depende del proveedor o la ruta. Código MIT. La primera prueba documental puede hacerse sin compra. Los servicios conectados por cada habilidad tienen condiciones propias. |
| Equipo | Equipo normal; revisar dependencias. Navegador para la lectura. Para el comando, una terminal compatible con Git y Python 3. |

El repositorio documenta instalación selectiva en Codex y Claude Code. El uso de un agente depende del acceso de esa cuenta.

## Cómo empezar

Se configura en tu agente. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- El agente compatible indicado por el proyecto y acceso activo al modelo de ese agente.

1. Abre la publicación oficial y lee el listado. Empieza por behavior-validator, que describe cómo comprobar el resultado que ve una persona.
2. Si prefieres la terminal, descarga el código de esa versión. Desde su carpeta, usa el comando de inventario en macOS o Linux con Python 3 disponible.
3. Comprueba que el listado incluye behavior-validator. Abre su plantilla y anota una acción sobre una aplicación ficticia y el resultado que esperas observar.
4. Si decides usar una habilidad, selecciona únicamente la que revisaste. Verifica por separado los permisos de las habilidades que conectan servicios, consultan sesiones o publican evidencia.

**Entrada documentada (consulta la sintaxis original):**

```
scripts/install-skills --list
```

Comando de entrada seleccionado y presente en la fuente revisada; consulta la instalación completa y sus requisitos. No se ha ejecutado este proyecto.

[Instrucciones originales de instalación](https://github.com/openclaw/agent-skills/blob/v0.9.1/README.md#quick-start)

[Abrir la web o descarga indicada por el autor](https://github.com/openclaw/agent-skills/blob/v0.9.1/README.md#quick-start)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar OpenClaw Agent Skills para mi objetivo y necesito pasos guiados. Lee https://github.com/openclaw/agent-skills/blob/v0.9.1/README.md#quick-start. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Abre el inventario y localiza behavior-validator. Escribe una acción y un resultado visible usando su plantilla..

**Qué comprobar:** Tienes una prueba breve que otra persona puede reproducir sobre el mismo ejemplo..

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Redactar un criterio que compruebe si un formulario ficticio muestra un mensaje de confirmación.
- Preparar una revisión de una aplicación que se pueda ejecutar siguiendo solo los pasos del usuario.

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| Tu objetivo encaja con estos ejemplos: Redactar un criterio que compruebe si un formulario ficticio muestra un mensaje de confirmación.; Preparar una revisión de una aplicación que se pueda ejecutar siguiendo solo los pasos del usuario. | no usas un agente compatible con skills |

**Limitaciones:** Revisar la versión, la licencia y los requisitos del README. La revisión es documental y no acredita una instalación ejecutada. Cada habilidad tiene permisos distintos. Usa materiales ficticios al probar y revisa qué puede leer, editar o publicar antes de activarla.

## Stack y modelos

- **Stack:** Python, package.json
- **Etiquetas:** `habilidades` `pruebas de comportamiento` `revisión de cambios`
- **Modo de instalación sugerido:** 📖 **Referencia** — léelo o clónalo; no lo instales de entrada

## Enlaces

- 🐙 GitHub: [openclaw/agent-skills](https://github.com/openclaw/agent-skills)

## Fuentes y alcance de revisión

Acceso revisado el 2026-12-14. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/openclaw/agent-skills/blob/main/README.md)
- [Fuente 2](https://github.com/openclaw/agent-skills/blob/v0.9.1/README.md#quick-start)
- [Fuente 3](https://github.com/openclaw/agent-skills/blob/v0.9.1/scripts/install-skills)
- [Fuente 4](https://github.com/openclaw/agent-skills/blob/v0.9.1/skills/behavior-validator/SKILL.md)
- [Fuente 5](https://github.com/openclaw/agent-skills/blob/v0.9.1/package.json)
- [Fuente 6](https://github.com/openclaw/agent-skills/releases/tag/v0.9.1)
- [Fuente 7](https://github.com/openclaw/agent-skills/actions/runs/49147883210)
- [Fuente 8](https://github.com/openclaw/agent-skills/security/advisories)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
