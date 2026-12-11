[🏠 Inicio](../README.md) › [🗂️ Organizar notas, archivos y servicios personales](../categorias/15-notas-archivos-y-servicios-personales.md) › Herramientas y organización personal

# 🖥️ OpenProject Community

> Organiza trabajo de equipo en tareas, responsables y fechas, y consulta su secuencia en un diagrama de Gantt autoalojado.

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 18.2k | GPL-3.0 | Ruby | 2026-12-11 |

**Ejecución** 🏠 local · **Rol** 🖥️ app · **Setup** 🔴 pesado

**Nivel:** 3 Avanzado — preparación pesada

**Puntuación de calidad** 65/100 · métricas del 2026-12-11 · [cómo se calcula](../calidad.md)

## ¿Qué es?

Una aplicación web para gestionar proyectos con tareas, cronograma y seguimiento de avances.

## ¿Qué hace?

Agrupa paquetes de trabajo, muestra dependencias en un Gantt y permite asignar estados y responsables.

## ¿Cómo lo hace?

La edición Community corre en un servidor propio. Un contenedor oficial puede agrupar la aplicación y su base de datos para una prueba local.

## ¿Con qué otros repos se combina?

| Repo | Para qué juntarlos | Orden de instalación y cuidados |
|---|---|---|
| [AppFlowy](appflowy.md) | Prepara la wiki o notas de trabajo del equipo. | — |
| [Mattermost](mattermost.md) | Vincula el cronograma que revisa el equipo con sus conversaciones. | — |
| [Documenso](documenso.md) | Gestiona un documento que requiera firma al cierre de una tarea. | — |

Estado en GitHub: activo · último push 2026-12-11 · última versión publicada v18.0.2 (2026-12-09) · licencia declarada GPL-3.0 (consultado el 2026-12-11).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-12-11); no se instaló ni ejecutó. Fuentes: [1](https://www.openproject.org/docs/installation-and-operations/installation/docker/) · [2](https://www.openproject.org/docs/user-guide/gantt-chart/) · [3](https://www.openproject.org/pricing/) · [4](https://github.com/opf/openproject/releases/tag/v18.0.2) · [5](https://github.com/opf/openproject/security/advisories/GHSA-2292-2q7f-ghgj)</sub>

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | Sin clave propia de API de IA en la ruta básica. La primera prueba prescinde de claves de API de IA. |
| Claude Code | Integración no documentada |
| Codex | Integración no documentada |
| Antigravity | Integración no documentada |
| Modelos locales | La función básica no necesita un modelo. El ejercicio básico funciona sin cargar un modelo de IA. |
| Coste | Sin pago a un modelo en la ruta básica. Community puede autogestionarse sin compra. El equipo, el hosting y las funciones Enterprise pueden tener coste. |
| Equipo | Preparación según la ruta elegida. Docker en Linux o en un equipo con Docker Desktop compatible, arquitectura AMD64 o ARM64 según la guía. Necesita recursos para la base de datos y la aplicación. |

Claude Code, Codex y Antigravity pueden ayudar a preparar la prueba. La herramienta corre con su propio entorno.

## Cómo empezar

Requiere preparación técnica. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- Un entorno de instalación o servidor y las dependencias indicadas por el README.

1. Prepara Docker en un equipo compatible. Abre la guía oficial de la imagen todo en uno para la primera prueba.
2. Elige una imagen con OpenProject 18.0.2 o posterior corregida. Usa una clave de sesión propia, limita el puerto a la interfaz local y deja el entorno sin acceso desde Internet durante la prueba.
3. Abre la instancia en el navegador y cambia la contraseña inicial al configurar la cuenta. Crea un proyecto de ejemplo y dos paquetes de trabajo con fechas consecutivas.
4. Une los dos paquetes con una relación de precedencia y abre el Gantt para comprobar que enlaza sus barras.

Comando de entrada seleccionado y presente en la fuente revisada; consulta la instalación completa y sus requisitos. No se ha ejecutado este proyecto.

[Instrucciones originales de instalación](https://www.openproject.org/docs/installation-and-operations/installation/docker/)

[Abrir la web o descarga indicada por el autor](https://www.openproject.org/docs/installation-and-operations/installation/docker/)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar OpenProject Community para mi objetivo y necesito pasos guiados. Lee https://www.openproject.org/docs/installation-and-operations/installation/docker/. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Crea dos paquetes de trabajo con fechas y una dependencia en un proyecto de muestra..

**Qué comprobar:** El Gantt muestra las dos barras y la conexión de precedencia..

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Ver el orden de dos entregas de un proyecto ficticio.
- Asignar fechas a una revisión y a su entrega para mostrar la dependencia en un cronograma.

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| Tu objetivo encaja con estos ejemplos: Ver el orden de dos entregas de un proyecto ficticio.; Asignar fechas a una revisión y a su entrega para mostrar la dependencia en un cronograma. | necesitas una instalación sin cuentas ni dependencias adicionales |

**Limitaciones:** Revisar la versión, la licencia y los requisitos del README. La revisión es documental y no acredita una instalación ejecutada. Aplica las correcciones de seguridad antes de usar datos de trabajo. La guía todo en uno es una entrada para probar con datos ficticios.

## Stack y modelos

- **Stack:** Ruby, Gemfile, docker-compose.yml, package.json
- **Etiquetas:** `proyectos` `gantt` `autoalojado`
- **Modo de instalación sugerido:** ⏳ **Diferir** — pesado: solo si llega a finalista

## Enlaces

- 🐙 GitHub: [opf/openproject](https://github.com/opf/openproject)
- 🌐 Web: <https://www.openproject.org>

## Fuentes y alcance de revisión

Acceso revisado el 2026-12-11. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/opf/openproject/blob/dev/README.md)
- [Fuente 2](https://www.openproject.org/docs/installation-and-operations/installation/docker/)
- [Fuente 3](https://www.openproject.org/docs/user-guide/gantt-chart/)
- [Fuente 4](https://www.openproject.org/pricing/)
- [Fuente 5](https://github.com/opf/openproject/releases/tag/v18.0.2)
- [Fuente 6](https://github.com/opf/openproject/security/advisories/GHSA-2292-2q7f-ghgj)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
