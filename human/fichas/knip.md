[🏠 Inicio](../README.md) › [🧑‍💻 Entender código y comprobar su calidad](../categorias/07-inteligencia-de-c-digo-datos-entrenamiento.md) › Calidad, seguridad y benchmarks de código

# 🖥️ Knip

> Señala archivos, dependencias y exportaciones sin uso en proyectos JavaScript o TypeScript para revisar qué se puede retirar.

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 12.8k | ISC | TypeScript | 2026-12-10 |

**Ejecución** 🏠 local · **Rol** 🖥️ app · **Setup** 🟢 fácil

**Nivel:** 1 Básico — preparación sencilla

**Puntuación de calidad** 71/100 · métricas del 2026-12-10 · [cómo se calcula](../calidad.md)

## ¿Qué es?

Herramienta de análisis de uso para código y dependencias de JavaScript y TypeScript.

## ¿Qué hace?

Enumera archivos, exportaciones y paquetes que parecen quedar fuera del recorrido que analizó.

## ¿Cómo lo hace?

Sigue puntos de entrada, importaciones y configuraciones de frameworks y reúne los hallazgos en un informe.

## ¿Con qué otros repos se combina?

| Repo | Para qué juntarlos | Orden de instalación y cuidados |
|---|---|---|
| [Biome](biome.md) | Aplica reglas de calidad y formato al código que conserves. | Registra primero los hallazgos de Knip y aplica el formato en un cambio pequeño. |
| [Vitest](vitest.md) | Comprueba que las funciones se comportan igual después de retirar código confirmado como sobrante. | Ejecuta las pruebas antes y después de cada retiro. |
| [pre-commit](pre-commit.md) | Ejecuta verificaciones acordadas en el repositorio una vez que el informe tenga pocos falsos positivos. | Ajusta el análisis de Knip con datos de prueba antes de añadirlo al flujo de Git. |
| [Bun](bun.md) | Combinación recíproca: Bun lo enlaza como «Localiza dependencias y exportaciones sin uso después de revisar los scripts». | Orden indicado desde Bun: sin orden específico |

Estado en GitHub: activo · último push 2026-12-10 · última versión publicada knip@6.55.0 (2026-12-09) · licencia declarada ISC (consultado el 2026-12-10).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-12-10); no se instaló ni ejecutó. Fuentes: [1](https://github.com/webpro-nl/knip/blob/main/README.md) · [2](https://knip.dev/overview/getting-started) · [3](https://github.com/webpro-nl/knip/releases/tag/knip%406.55.0) · [4](https://www.npmjs.com/package/knip/v/6.55.0) · [5](https://github.com/webpro-nl/knip/security/advisories)</sub>

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | Sin clave propia de API de IA en la ruta básica. El ejercicio funciona sin clave de API. |
| Claude Code | Integración no documentada |
| Codex | Integración no documentada |
| Antigravity | Integración no documentada |
| Modelos locales | La función básica no necesita un modelo. La ruta básica funciona en el equipo sin cargar un modelo de IA. |
| Coste | Sin pago a un modelo en la ruta básica. Licencia ISC. La revisión local funciona sin cuenta o servicio de pago. |
| Equipo | Equipo normal; revisar dependencias. Knip 6.55.0 declara Node ^20.19.0 o >=22.12.0. La primera prueba usa archivos pequeños. |

Claude Code, Codex o Antigravity pueden ayudar a preparar el ejercicio. Tu equipo ejecuta la comprobación.

## Cómo empezar

Requiere preparación técnica. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- Node 24 para repetir el ejercicio y package.json en la carpeta de prueba.

1. Prepara una carpeta de prueba con package.json y una versión compatible de Node. La prueba se hizo con Node 24 y Knip 6.55.0.
2. Instala Knip como dependencia de desarrollo siguiendo la guía oficial y añade el script que allí se muestra.
3. Configura un archivo de entrada y deja un segundo archivo sin importar. Ejecuta Knip y busca ese segundo archivo en el informe.
4. Importa y utiliza el segundo archivo desde la entrada. Repite la comprobación y revisa si ese hallazgo desaparece. Comprueba los puntos de entrada antes de retirar archivos de un proyecto real.

**Entrada documentada (consulta la sintaxis original):**

```
npm run knip
```

Se comprobó Knip 6.55.0 con un archivo auxiliar ficticio antes y después de importarlo.

[Instrucciones originales de instalación](https://knip.dev/overview/getting-started)

[Abrir la web o descarga indicada por el autor](https://knip.dev/overview/getting-started)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar Knip para mi objetivo y necesito pasos guiados. Lee https://knip.dev/overview/getting-started. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Analiza una carpeta con dos archivos JavaScript. Deja el auxiliar sin importar y repite después de utilizarlo desde la entrada..

**Qué comprobar:** Knip señala el auxiliar en la primera ejecución y deja de señalarlo en la segunda..

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Encontrar un archivo auxiliar que quedó sin uso en una aplicación de ejemplo.
- Revisar una dependencia tras sustituir la función que la utilizaba.

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| Tu objetivo encaja con estos ejemplos: Encontrar un archivo auxiliar que quedó sin uso en una aplicación de ejemplo.; Revisar una dependencia tras sustituir la función que la utilizaba. | Si necesitas verificar si una función devuelve el valor correcto, usa una prueba de comportamiento. |

**Limitaciones:** Revisar la versión, la licencia y los requisitos del README. La revisión es documental y no acredita una instalación ejecutada. Las entradas dinámicas que falten en la configuración pueden producir hallazgos engañosos. Revisa el uso y las pruebas antes de retirar nada.

## Stack y modelos

- **Stack:** TypeScript, package.json
- **Etiquetas:** `javascript` `typescript` `dependencias` `código sin uso`
- **Modo de instalación sugerido:** 📖 **Referencia** — léelo o clónalo; no lo instales de entrada

## Enlaces

- 🐙 GitHub: [webpro-nl/knip](https://github.com/webpro-nl/knip)
- 🌐 Web: <https://knip.dev>

## Fuentes y alcance de revisión

Acceso revisado el 2026-12-10. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/webpro-nl/knip/blob/main/README.md)
- [Fuente 2](https://knip.dev/overview/getting-started)
- [Fuente 3](https://github.com/webpro-nl/knip/releases/tag/knip%406.55.0)
- [Fuente 4](https://www.npmjs.com/package/knip/v/6.55.0)
- [Fuente 5](https://github.com/webpro-nl/knip/security/advisories)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
