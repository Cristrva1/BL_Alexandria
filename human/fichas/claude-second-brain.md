[🏠 Inicio](../README.md) › [🏠 Chats, modelos locales y espacios privados](../categorias/08-ia-local-modelos-chats-workspaces.md) › Workspaces privados y segundos cerebros

# 📚 Claude Second Brain

> Organiza una bóveda de Obsidian para que Claude Code consulte y mantenga notas con instrucciones y búsqueda local.

## Cuándo elegir esta ficha

El proyecto prepara una bóveda de Obsidian con búsqueda mediante qmd y control de cambios mediante Git. Permite comparar ese flujo concreto con Claude Obsidian.

Revisión documental del 2026-12-14. [Fuente 1](https://github.com/jessepinkman9900/claude-second-brain) · [Fuente 2](https://github.com/AgriciDaniel/claude-obsidian)

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 178 | MIT | JavaScript | 2026-11-22 |

**Ejecución** 🏠 local · **Rol** 📚 librería/SDK · **Setup** 🟡 medio

**Nivel:** 2 Intermedio — preparación media; se instala dentro de un agente (skill, plugin o MCP); requiere programar con él

**Puntuación de calidad** 40/100 · métricas del 2026-11-26 · [cómo se calcula](../calidad.md)

## ¿Qué es?

Una plantilla de bóveda de Obsidian con búsqueda local e instrucciones para Claude Code.

## ¿Qué hace?

Relaciona una pregunta con las notas de la bóveda y ayuda a mantener sus referencias y contenido.

## ¿Cómo lo hace?

Combina notas versionadas, búsqueda local y skills que dan contexto a Claude Code.

Estado en GitHub: activo · último push 2026-04-20 · última versión publicada v1.1.0 (2026-04-20) · licencia declarada MIT (consultado el 2026-11-22).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-11-22); no se instaló ni ejecutó. Fuentes: [1](https://github.com/jessepinkman9900/claude-second-brain/blob/599f55ad50afceb9eae4f31746aa37274087d239/README.md) · [2](https://github.com/jessepinkman9900/claude-second-brain/blob/main/LICENSE)</sub>

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | Sin clave propia de API de IA en la ruta básica. El componente se usa dentro del agente. El modelo y los conectores externos se contratan por separado. |
| Claude Code | Dentro del agente: skills o instrucciones |
| Codex | Integración no documentada |
| Antigravity | Integración no documentada |
| Modelos locales | Modelo local no documentado. La función básica no depende de un modelo de lenguaje. No se presenta como un asistente de IA autónomo. |
| Coste | Consumo del agente que ya utilizas. El código o las instrucciones no incluyen el consumo del agente ni de los servicios externos. |
| Equipo | Equipo normal; revisar dependencias. Claude Code, Obsidian y una bóveda nueva; consulta la guía para qmd y dependencias. |

Poder usar un agente para instalar código no acredita que su suscripción ejecute esta aplicación.

## Cómo empezar

Pieza para un proyecto de código. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- Claude Code, Obsidian y una bóveda nueva; consulta la guía para qmd y dependencias.

1. Desde la guía prepara una bóveda nueva y revisa el inicializador antes de que instale dependencias o escriba configuración.
2. Prepara una bóveda desechable con tres notas y siembra una consulta a partir del ejemplo.
3. Comprueba el resultado: el asistente encuentra la nota relevante y muestra qué documento utilizó.

La primera prueba se propone; no se ejecutó el proyecto.

[Instrucciones originales de instalación](https://github.com/jessepinkman9900/claude-second-brain/blob/599f55ad50afceb9eae4f31746aa37274087d239/README.md)

[Abrir la web o descarga indicada por el autor](https://github.com/jessepinkman9900/claude-second-brain/blob/599f55ad50afceb9eae4f31746aa37274087d239/README.md)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar Claude Second Brain para mi objetivo y necesito pasos guiados. Lee https://github.com/jessepinkman9900/claude-second-brain/blob/599f55ad50afceb9eae4f31746aa37274087d239/README.md. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Prepara una bóveda desechable con tres notas y siembra una consulta a partir del ejemplo..

**Qué comprobar:** De las tres notas de prueba, el asistente identifica la que contiene el dato y muestra su archivo de origen..

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Probar una wiki personal con notas ficticias.
- Buscar referencias locales a un tema en una bóveda de demostración.

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| quieres preparar una bóveda de notas con búsqueda local y un historial de cambios en Git | necesitas que el contenido consultado nunca salga de tu equipo y aún no has verificado la ruta del modelo |

**Limitaciones:** El inicio instala dependencias y crea archivos. Búsqueda local no significa que el contexto enviado a Claude sea local. La revisión fue documental. No se probaron la instalación ni los binarios.

## Stack y modelos

- **Stack:** JavaScript, package.json
- **Modo de instalación sugerido:** 📖 **Referencia** — léelo o clónalo; no lo instales de entrada

## Enlaces

- 🐙 GitHub: [jessepinkman9900/claude-second-brain](https://github.com/jessepinkman9900/claude-second-brain)
- 🌐 Web: <https://jessepinkman9900.github.io/claude-second-brain/>

## Fuentes y alcance de revisión

Acceso revisado el 2026-11-22. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/jessepinkman9900/claude-second-brain/blob/599f55ad50afceb9eae4f31746aa37274087d239/README.md)
- [Fuente 2](https://github.com/jessepinkman9900/claude-second-brain/blob/main/LICENSE)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
