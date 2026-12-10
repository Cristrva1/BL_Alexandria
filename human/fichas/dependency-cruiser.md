[🏠 Inicio](../README.md) › [🧑‍💻 Entender código y comprobar su calidad](../categorias/07-inteligencia-de-c-digo-datos-entrenamiento.md) › Calidad, seguridad y benchmarks de código

# 🖥️ dependency-cruiser

> Dibuja dependencias entre módulos de JavaScript o TypeScript y comprueba reglas de arquitectura como evitar ciclos entre archivos.

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 7.5k | MIT | JavaScript | 2026-12-10 |

**Ejecución** 🏠 local · **Rol** 🖥️ app · **Setup** 🟡 medio

**Nivel:** 2 Intermedio — preparación media

**Puntuación de calidad** 55/100 · métricas del 2026-12-10 · [cómo se calcula](../calidad.md)

## ¿Qué es?

Analizador de dependencias y reglas de arquitectura para módulos de JavaScript y TypeScript.

## ¿Qué hace?

Muestra relaciones de importación, valida reglas e identifica ciclos y dependencias entre capas.

## ¿Cómo lo hace?

Recorre los archivos y sus importaciones, forma un grafo y compara sus enlaces con una configuración de reglas.

## ¿Con qué otros repos se combina?

| Repo | Para qué juntarlos | Orden de instalación y cuidados |
|---|---|---|
| [graphify](graphify.md) | Consulta un mapa del proyecto antes de acordar qué dependencias se permiten. | Prepara primero el mapa y después convierte una restricción acordada en regla comprobable. |
| [Vitest](vitest.md) | Verifica que quitar un ciclo no cambie el resultado que espera la aplicación. | Ejecuta pruebas de comportamiento antes y después de corregir las importaciones. |
| [pre-commit](pre-commit.md) | Ejecuta una regla que el equipo ya haya verificado en su flujo local de Git. | Prueba el informe y el código de salida antes de convertirlo en una comprobación del repositorio. |

Estado en GitHub: activo · último push 2026-12-08 · última versión publicada v18.9.1 (2026-12-08) · licencia declarada MIT (consultado el 2026-12-10).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-12-10); no se instaló ni ejecutó. Fuentes: [1](https://github.com/sverweij/dependency-cruiser/blob/main/README.md) · [2](https://github.com/sverweij/dependency-cruiser/blob/v18.9.1/doc/cli.md) · [3](https://github.com/sverweij/dependency-cruiser/blob/v18.9.1/doc/rules-reference.md) · [4](https://github.com/sverweij/dependency-cruiser/releases/tag/v18.9.1) · [5](https://www.npmjs.com/package/dependency-cruiser/v/18.9.1) · [6](https://github.com/sverweij/dependency-cruiser/security/advisories)</sub>

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | Sin clave propia de API de IA en la ruta básica. El ejercicio funciona sin clave de API. |
| Claude Code | Integración no documentada |
| Codex | Integración no documentada |
| Antigravity | Integración no documentada |
| Modelos locales | La función básica no necesita un modelo. La ruta básica funciona en el equipo sin cargar un modelo de IA. |
| Coste | Sin pago a un modelo en la ruta básica. Licencia MIT. El análisis de archivos se realiza en tu equipo sin pago obligatorio. |
| Equipo | Equipo normal; revisar dependencias. La versión 18.9.1 declara Node 22, Node 24 o desde Node 26. Primera prueba sin GPU. |

Claude Code, Codex o Antigravity pueden ayudar a preparar el ejercicio. Tu equipo ejecuta la comprobación.

## Cómo empezar

Requiere preparación técnica. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- Node 22, Node 24 o desde Node 26 y un proyecto de prueba.

1. Abre una terminal en una carpeta ficticia que tenga package.json. La versión 18.9.1 funciona con las ramas de Node declaradas en su paquete.
2. Instala la dependencia de desarrollo siguiendo el comando oficial y consulta el ejemplo de reglas de la documentación.
3. Crea dos archivos pequeños que se importen mutuamente y aplica una regla contra ciclos. Identifica los dos archivos señalados en el informe.
4. Retira una importación del ejemplo y repite. En una comprobación de CI elige un formato de salida que devuelva código de error cuando detecte infracciones.

**Entrada documentada (consulta la sintaxis original):**

```
npm install --save-dev dependency-cruiser
```

Se comprobó 18.9.1 con un ciclo ficticio y se repitió tras corregir la importación.

[Instrucciones originales de instalación](https://github.com/sverweij/dependency-cruiser/blob/v18.9.1/doc/cli.md)

[Abrir la web o descarga indicada por el autor](https://github.com/sverweij/dependency-cruiser/blob/v18.9.1/doc/cli.md)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar dependency-cruiser para mi objetivo y necesito pasos guiados. Lee https://github.com/sverweij/dependency-cruiser/blob/v18.9.1/doc/cli.md. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Analiza dos archivos ficticios que se importan entre sí con la regla no-circular. Elimina una de las importaciones y vuelve a analizar..

**Qué comprobar:** El primer informe señala un ciclo y el segundo se queda sin infracciones..

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Detectar un ciclo sencillo en un módulo JavaScript de prueba.
- Comprobar que los archivos de una capa de interfaz conserven las dependencias que permite el diseño.

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| Tu objetivo encaja con estos ejemplos: Detectar un ciclo sencillo en un módulo JavaScript de prueba.; Comprobar que los archivos de una capa de interfaz conserven las dependencias que permite el diseño. | Para identificar archivos que ya no forman parte del proyecto, elige una herramienta de análisis de uso como Knip. |

**Limitaciones:** Revisar la versión, la licencia y los requisitos del README. La revisión es documental y no acredita una instalación ejecutada. El formato JSON se puede leer para contar infracciones. Si una automatización depende del código de salida, comprueba el formato concreto que configuras.

## Stack y modelos

- **Stack:** JavaScript, Makefile, package.json
- **Etiquetas:** `javascript` `typescript` `arquitectura` `dependencias`
- **Modo de instalación sugerido:** 📖 **Referencia** — léelo o clónalo; no lo instales de entrada

## Enlaces

- 🐙 GitHub: [sverweij/dependency-cruiser](https://github.com/sverweij/dependency-cruiser)
- 🌐 Web: <https://npmjs.com/dependency-cruiser>

## Fuentes y alcance de revisión

Acceso revisado el 2026-12-10. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/sverweij/dependency-cruiser/blob/main/README.md)
- [Fuente 2](https://github.com/sverweij/dependency-cruiser/blob/v18.9.1/doc/cli.md)
- [Fuente 3](https://github.com/sverweij/dependency-cruiser/blob/v18.9.1/doc/rules-reference.md)
- [Fuente 4](https://github.com/sverweij/dependency-cruiser/releases/tag/v18.9.1)
- [Fuente 5](https://www.npmjs.com/package/dependency-cruiser/v/18.9.1)
- [Fuente 6](https://github.com/sverweij/dependency-cruiser/security/advisories)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
