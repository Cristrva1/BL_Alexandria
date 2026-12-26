[🏠 Inicio](../README.md) › [🧑‍💻 Entender código y comprobar su calidad](../categorias/07-inteligencia-de-c-digo-datos-entrenamiento.md) › Calidad, seguridad y benchmarks de código

# 📚 Vitest

> Ejecuta pruebas de JavaScript y TypeScript para comprobar que una función de tu proyecto devuelve el resultado esperado.

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 17.7k | MIT | TypeScript | 2026-12-08 |

**Ejecución** 🏠 local · **Rol** 📚 librería/SDK · **Setup** 🟢 fácil

**Nivel:** 3 Avanzado — preparación sencilla; requiere programar con él; necesita GPU

**Puntuación de calidad** 70/100 · métricas del 2026-12-08 · [cómo se calcula](../calidad.md)

## ¿Qué es?

Herramienta de pruebas para proyectos JavaScript y TypeScript.

## ¿Qué hace?

Comprueba resultados, localiza aserciones que fallan y puede repetir las pruebas al editar archivos.

## ¿Cómo lo hace?

Ejecuta los módulos de prueba y compara el resultado observado con lo que afirma cada expect.

## ¿Con qué otros repos se combina?

| Repo | Para qué juntarlos | Orden de instalación y cuidados |
|---|---|---|
| [playwright](playwright.md) | Prueba una función con Vitest y recorre el flujo completo en el navegador con Playwright. | Empieza con la prueba de la función y luego agrega un recorrido de la aplicación. |
| [Semgrep](semgrep.md) | Revisa patrones problemáticos en el código y cubre con pruebas el comportamiento corregido. | Ejecuta el análisis estático y luego añade o ejecuta las pruebas en la carpeta de prueba. |
| [SonarQube Community Build](sonarqube.md) | Combina pruebas de comportamiento con un informe sobre calidad del código. | Comprueba Vitest en local antes de configurar un análisis de calidad en CI. |
| [Knip](knip.md) | Combinación recíproca: Knip lo enlaza como «Comprueba que las funciones se comportan igual después de retirar código confirmado como sobrante». | Orden indicado desde Knip: Ejecuta las pruebas antes y después de cada retiro. |
| [dependency-cruiser](dependency-cruiser.md) | Combinación recíproca: dependency-cruiser lo enlaza como «Verifica que quitar un ciclo no cambie el resultado que espera la aplicación». | Orden indicado desde dependency-cruiser: Ejecuta pruebas de comportamiento antes y después de corregir las importaciones. |
| [TLA-ts](tla-ts.md) | Combinación recíproca: TLA-ts lo enlaza como «Comprueba casos de ejecución del código que complementan las propiedades del modelo». | Orden indicado desde TLA-ts: sin orden específico |

## Usado por

Repos que lo citan en sus combinaciones sin que figuren arriba (1). La lista se genera automáticamente; el motivo está en la ficha de cada uno.

[A2UI](a2ui.md)

Estado en GitHub: activo · último push 2026-12-08 · última versión publicada v5.1.2 (2026-11-25) · licencia declarada MIT (consultado el 2026-12-08).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-12-08); no se instaló ni ejecutó. Fuentes: [1](https://github.com/vitest-dev/vitest/blob/main/README.md) · [2](https://vitest.dev/guide/) · [3](https://github.com/vitest-dev/vitest/releases/tag/v5.1.2) · [4](https://www.npmjs.com/package/vitest/v/5.1.2) · [5](https://github.com/vitest-dev/vitest/security/advisories)</sub>

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | Sin clave propia de API de IA en la ruta básica. La primera prueba funciona sin cuenta ni clave de API. |
| Claude Code | Integración no documentada |
| Codex | Integración no documentada |
| Antigravity | Integración no documentada |
| Modelos locales | La función básica no necesita un modelo. La función básica se ejecuta en el equipo sin un modelo de IA. |
| Coste | Sin pago a un modelo en la ruta básica. MIT. La ejecución local de las pruebas no requiere suscripción o servicio de pago. |
| Equipo | Equipo normal; revisar dependencias. La versión 5.1.2 admite Node ^22.12.0, ^24.0.0 o >=26.0.0. Las pruebas de funciones no requieren Chrome ni GPU. |

Claude Code, Codex o Antigravity pueden ayudar a preparar el ejercicio. La ejecución local usa la herramienta instalada.

## Cómo empezar

Pieza para un proyecto de código. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- Uso de npm y una versión compatible de Node.js.

1. Abre una terminal en una carpeta de prueba con package.json y una versión compatible de Node.js. Para la versión revisada, usa Node 24, Node 22 desde 22.12 o Node 26 en adelante.
2. Instala Vitest como dependencia de desarrollo siguiendo la guía oficial. La versión 5.1.2 pasó el ejercicio de Alexandría.
3. Crea el archivo de prueba del tutorial. Comprueba dos casos de una suma, como valores 2 y 3 y una lista vacía. Ejecuta una sola pasada con la opción de la guía.
4. Cambia temporalmente el resultado esperado de 5 a 6. La prueba debe fallar y mostrar los valores esperado y recibido. Después restaura la expectativa.

**Entrada documentada (consulta la sintaxis original):**

```
npm install -D vitest
```

La guía oficial publica el comando. Se comprobó Vitest 5.1.2 con un proyecto sintético y dos casos.

[Instrucciones originales de instalación](https://vitest.dev/guide/)

[Abrir la web o descarga indicada por el autor](https://vitest.dev/guide/)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar Vitest para mi objetivo y necesito pasos guiados. Lee https://vitest.dev/guide/. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Ejecuta dos pruebas de una suma ficticia, una con valores y otra con una lista vacía. Cambia una expectativa para comprobar el fallo..

**Qué comprobar:** Primero pasan las dos pruebas. Después falla la expectativa incorrecta y aparece la diferencia entre 6 y 5..

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Probar el cálculo de un total usando valores de ejemplo.
- Verificar que una función devuelva cero al recibir una lista vacía.

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| Tu objetivo encaja con estos ejemplos: Probar el cálculo de un total usando valores de ejemplo.; Verificar que una función devuelva cero al recibir una lista vacía. | Para recorrer pantallas, botones y navegación en un navegador, usa una prueba de extremo a extremo con Playwright. |

**Limitaciones:** Revisar la versión, la licencia y los requisitos del README. La revisión es documental y no acredita una instalación ejecutada. Usa una versión estable con correcciones como 5.1.2. El ejercicio usa el entorno Node local. Los modos de navegador, UI y cobertura tienen dependencias adicionales.

## Stack y modelos

- **Stack:** TypeScript, package.json
- **Etiquetas:** `javascript` `typescript` `pruebas unitarias` `vite`
- **Modo de instalación sugerido:** 📖 **Referencia** — léelo o clónalo; no lo instales de entrada

## Enlaces

- 🐙 GitHub: [vitest-dev/vitest](https://github.com/vitest-dev/vitest)
- 🌐 Web: <https://vitest.dev>

## Fuentes y alcance de revisión

Acceso revisado el 2026-12-08. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/vitest-dev/vitest/blob/main/README.md)
- [Fuente 2](https://vitest.dev/guide/)
- [Fuente 3](https://github.com/vitest-dev/vitest/releases/tag/v5.1.2)
- [Fuente 4](https://www.npmjs.com/package/vitest/v/5.1.2)
- [Fuente 5](https://github.com/vitest-dev/vitest/security/advisories)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
