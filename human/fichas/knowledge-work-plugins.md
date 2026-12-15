[🏠 Inicio](../README.md) › [🎨 Skills de diseño, contenido y especialidades](../categorias/27-skills-especializadas.md) › Skills de dominio: marketing, SEO y negocio

# 🎨 Knowledge Work Plugins

> Añade a Claude flujos de trabajo por especialidad, como preparar reuniones de ventas, revisar datos y organizar soporte.

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 36.7k | Apache-2.0 | Python | 2026-11-22 |

**Ejecución** 🏠 local · **Rol** 🎨 skill/prompt · **Setup** 🟡 medio

**Nivel:** 2 Intermedio — preparación media; se instala dentro de un agente (skill, plugin o MCP)

**Puntuación de calidad** 62/100 · métricas del 2026-11-26 · [cómo se calcula](../calidad.md)

## ¿Qué es?

Una colección de complementos para Claude organizada por funciones de trabajo, como ventas y soporte.

## ¿Qué hace?

Ayuda a preparar preguntas para una reunión, clasificar solicitudes de ayuda o revisar una tabla con las instrucciones del área elegida.

## ¿Cómo lo hace?

Cada plugin agrupa instrucciones, comandos y conectores relacionados con el trabajo.

Estado en GitHub: activo · último push 2026-11-21 · licencia declarada Apache-2.0 (consultado el 2026-11-22).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-11-22); no se instaló ni ejecutó. Fuentes: [1](https://github.com/anthropics/knowledge-work-plugins/blob/0e0fcacddcc892eb92a1b7873ff9d68159c47571/README.md) · [2](https://claude.com/plugins) · [3](https://github.com/anthropics/knowledge-work-plugins/blob/main/LICENSE)</sub>

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | Sin clave propia de API de IA en la ruta básica. El componente se usa dentro del agente. El modelo y los conectores externos se contratan por separado. |
| Claude Code | Dentro del agente: skills o instrucciones |
| Codex | Integración no documentada |
| Antigravity | Integración no documentada |
| Modelos locales | Modelo local no documentado. Estas instrucciones no incluyen un modelo. El modelo y su ubicación dependen del agente anfitrión. |
| Coste | Consumo del agente que ya utilizas. El código o las instrucciones no incluyen el consumo del agente ni de los servicios externos. |
| Equipo | Equipo normal; revisar dependencias. Claude Cowork o Claude Code y, solo para conectores, cuentas de prueba y permisos limitados. |

Consume el acceso y los límites del agente donde lo configures. No incluye servicios externos de generación, datos o alojamiento.

## Cómo empezar

Se configura en tu agente. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- Claude Cowork o Claude Code y, solo para conectores, cuentas de prueba y permisos limitados.

1. En Cowork abre el catálogo oficial; en Claude Code añade el marketplace del repositorio e instala solo el plugin de ventas.
2. Elige un plugin de ventas desde el marketplace y prepara un brief sobre una empresa ficticia.
3. Comprueba el resultado: claude devuelve objetivos y preguntas sin conectarse a sistemas reales.

La primera prueba se propone; no se ejecutó el proyecto.

[Instrucciones originales de instalación](https://claude.com/plugins)

[Abrir la web o descarga indicada por el autor](https://claude.com/plugins)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar Knowledge Work Plugins para mi objetivo y necesito pasos guiados. Lee https://claude.com/plugins. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Elige un plugin de ventas desde el marketplace y prepara un brief sobre una empresa ficticia..

**Qué comprobar:** El resumen distingue los objetivos de la reunión y las preguntas pendientes sobre la empresa ficticia..

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Preparar preguntas para una reunión ficticia.
- Clasificar tres tickets inventados sin abrir un CRM.

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| buscas un procedimiento de ventas o soporte que puedas probar con información ficticia | necesitas consultar un sistema interno cuyo conector aún no tienes autorizado |

**Limitaciones:** El anfitrión consume su propio plan; los conectores de trabajo pueden requerir otra cuenta. Revisa cada plugin por separado. La revisión fue documental. No se probaron la instalación ni los binarios.

## Stack y modelos

- **Stack:** Python
- **Modo de instalación sugerido:** 📖 **Referencia** — léelo o clónalo; no lo instales de entrada

## Enlaces

- 🐙 GitHub: [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins)

## Fuentes y alcance de revisión

Acceso revisado el 2026-11-22. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/anthropics/knowledge-work-plugins/blob/0e0fcacddcc892eb92a1b7873ff9d68159c47571/README.md)
- [Fuente 2](https://claude.com/plugins)
- [Fuente 3](https://github.com/anthropics/knowledge-work-plugins/blob/main/LICENSE)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
