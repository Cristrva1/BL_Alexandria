[🏠 Inicio](../README.md) › [🎨 Skills de diseño, contenido y especialidades](../categorias/27-skills-especializadas.md) › Skills de dominio: marketing, SEO y negocio

# 🎨 Claude Ads

> Audita campañas de publicidad con Claude Code y organiza los hallazgos por plataforma, evidencia y prioridad.

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 11.2k | MIT | Python | 2026-11-22 |

**Ejecución** 🏠 local · **Rol** 🎨 skill/prompt · **Setup** 🟡 medio

**Nivel:** 2 Intermedio — preparación media; se instala dentro de un agente (skill, plugin o MCP)

**Puntuación de calidad** 56/100 · métricas del 2026-11-26 · [cómo se calcula](../calidad.md)

## ¿Qué es?

Un conjunto de instrucciones de auditoría publicitaria para Claude Code.

## ¿Qué hace?

Ordena las incidencias de una campaña por plataforma y prioridad, y señala qué cifras respaldan cada observación.

## ¿Cómo lo hace?

Contrasta métricas con reglas por plataforma y conserva un informe con lo que pudo comprobar.

Estado en GitHub: activo · último push 2026-11-01 · última versión publicada v2.1.0 (2026-10-16) · licencia declarada MIT (consultado el 2026-11-22).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-11-22); no se instaló ni ejecutó. Fuentes: [1](https://github.com/AgriciDaniel/claude-ads/blob/fc3908e786c318776df89a3a098333da377364be/README.md) · [2](https://github.com/AgriciDaniel/claude-ads/blob/main/LICENSE)</sub>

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
| Equipo | Equipo normal; revisar dependencias. Claude Code, una cuenta de prueba y Python 3.11 o 3.12 si activas dependencias gestionadas. |

Consume el acceso y los límites del agente donde lo configures. No incluye servicios externos de generación, datos o alojamiento.

## Cómo empezar

Se configura en tu agente. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- Claude Code, una cuenta de prueba y Python 3.11 o 3.12 si activas dependencias gestionadas.

1. Añade el marketplace y el plugin de Claude Ads desde las instrucciones de Quickstart; abre el apartado de auditoría sin habilitar acciones de escritura.
2. Selecciona la skill de auditoría y entrega métricas ficticias, sin conectar cuentas.
3. Comprueba el resultado: el informe separa hallazgos, evidencia y datos que faltan.

La primera prueba se propone; no se ejecutó el proyecto.

[Instrucciones originales de instalación](https://github.com/AgriciDaniel/claude-ads/blob/fc3908e786c318776df89a3a098333da377364be/README.md)

[Abrir la web o descarga indicada por el autor](https://github.com/AgriciDaniel/claude-ads/blob/fc3908e786c318776df89a3a098333da377364be/README.md)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar Claude Ads para mi objetivo y necesito pasos guiados. Lee https://github.com/AgriciDaniel/claude-ads/blob/fc3908e786c318776df89a3a098333da377364be/README.md. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Selecciona la skill de auditoría y entrega métricas ficticias, sin conectar cuentas..

**Qué comprobar:** Para cada hallazgo puedes localizar la métrica que lo respalda o el dato que falta para confirmarlo..

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Crear una lista de comprobaciones para una campaña ficticia.
- Preparar un informe a partir de un CSV de métricas inventadas.

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| quieres revisar un informe de campaña antes de decidir qué cambios autorizar | esperas que un informe por sí solo modifique anuncios o presupuestos |

**Limitaciones:** Las operaciones que cambian cuentas dependen de conectores y permisos; el catálogo recomienda empezar solo con datos de muestra. Un CSV incompleto solo permite evaluar las métricas que incluye. La revisión fue documental. No se probaron la instalación ni los binarios.

## Stack y modelos

- **Stack:** Python, pyproject.toml, requirements.txt
- **Modo de instalación sugerido:** 📖 **Referencia** — léelo o clónalo; no lo instales de entrada

## Enlaces

- 🐙 GitHub: [AgriciDaniel/claude-ads](https://github.com/AgriciDaniel/claude-ads)
- 🌐 Web: <skool.com/ai-marketing-hub-pro>

## Fuentes y alcance de revisión

Acceso revisado el 2026-11-22. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/AgriciDaniel/claude-ads/blob/fc3908e786c318776df89a3a098333da377364be/README.md)
- [Fuente 2](https://github.com/AgriciDaniel/claude-ads/blob/main/LICENSE)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
