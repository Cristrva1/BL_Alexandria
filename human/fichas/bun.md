[🏠 Inicio](../README.md) › [🧑‍💻 Entender código y comprobar su calidad](../categorias/07-inteligencia-de-c-digo-datos-entrenamiento.md) › Calidad, seguridad y benchmarks de código

# 🧩 Bun

> Ejecuta JavaScript y TypeScript y reúne pruebas, análisis de código, formato y revisión de tipos en una misma herramienta de terminal.

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 97.6k | MIT | Rust | 2026-12-29 |

**Ejecución** 🏠 local · **Rol** 🧩 motor/runtime · **Setup** 🟢 fácil

**Nivel:** 1 Básico — preparación sencilla

**Puntuación de calidad** 60/100 · métricas del 2026-12-29 · [cómo se calcula](../calidad.md)

## ¿Qué es?

Un entorno de ejecución y un conjunto de herramientas de desarrollo para proyectos JavaScript y TypeScript. Desde la versión 1.5 incluye verificador de tipos, linter y formateador.

## ¿Qué hace?

Ejecuta programas, instala paquetes y permite comprobar pruebas, reglas, tipos y formato desde una terminal.

## ¿Cómo lo hace?

Usa JavaScriptCore para ejecutar código. El ejecutor busca archivos de prueba y los demás comandos leen la configuración de formato, reglas o tipos de cada proyecto.

## ¿Con qué otros repos se combina?

| Repo | Para qué juntarlos | Orden de instalación y cuidados |
|---|---|---|
| [playwright](playwright.md) | Añade pruebas de navegación real para complementar las comprobaciones de código. | — |
| [Knip](knip.md) | Localiza dependencias y exportaciones sin uso después de revisar los scripts. | — |
| [pre-commit](pre-commit.md) | Ejecuta verificaciones acotadas antes de confirmar un cambio. | — |

Estado en GitHub: activo · último push 2026-12-29 · última versión publicada bun-v1.5.0 (2026-12-18) · licencia declarada NOASSERTION (consultado el 2026-12-29).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-12-29); no se instaló ni ejecutó. Fuentes: [1](https://github.com/oven-sh/bun/releases/tag/bun-v1.5.0) · [2](https://bun.com/blog/bun-v1.5) · [3](https://bun.com/docs/installation) · [4](https://bun.com/docs/test) · [5](https://bun.com/docs/lint) · [6](https://bun.com/docs/runtime/check) · [7](https://bun.com/docs/format) · [8](https://github.com/oven-sh/bun/blob/bun-v1.5.0/LICENSE.md) · [9](https://github.com/oven-sh/bun/security/advisories)</sub>

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | Sin clave propia de API de IA en la ruta básica. El ejecutable funciona sin clave de IA. Instalar dependencias de un proyecto puede requerir red y, para registros privados, sus propias credenciales. |
| Claude Code | Integración no documentada |
| Codex | Integración no documentada |
| Antigravity | Integración no documentada |
| Modelos locales | La función básica no necesita un modelo. Las comprobaciones se ejecutan en el equipo sin un modelo. |
| Coste | Sin pago a un modelo en la ruta básica. El binario y el primer ejercicio son gratuitos. El alojamiento, los registros privados y otros servicios tienen condiciones propias. |
| Equipo | Equipo normal; revisar dependencias. Windows, macOS o Linux en las arquitecturas admitidas. El ZIP para Windows no exige Node.js para el ejercicio. |

Claude Code, Codex y Antigravity pueden ayudarte a preparar pruebas y ejecutar una CLI cuando tengan permiso de terminal. Bun no usa sus planes para funcionar.

## Cómo empezar

Pieza para un proyecto de código. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- Un binario oficial de Bun para tu sistema, una terminal y una carpeta de prueba.

1. Abre la guía oficial de instalación y elige tu sistema. Para repetir esta revisión, descarga el binario 1.5.0 apropiado para tu equipo desde GitHub Releases, compáralo con SHASUMS256.txt y descomprime el archivo en una carpeta tuya.
2. Comprueba la versión con bun --version. Si no está en PATH, abre la carpeta donde quedó el ejecutable e invócalo por su ruta.
3. En una carpeta vacía, sigue Run tests en la guía Test runner. Pon una suma sencilla dentro de la prueba y ejecuta bun test. Cambia el resultado esperado para ver cómo se detecta una regresión.
4. En tu propio proyecto, registra primero qué comprueban los scripts actuales. En una rama de prueba usa bun lint, bun check y bun fmt --check. Conserva las herramientas que detecten casos que aún necesites.

**Entrada documentada (consulta la sintaxis original):**

```
bun test
```

El comando ejecuta las pruebas de la carpeta. El primer ejercicio se comprobó con Bun 1.5.0 en Windows x64.

[Instrucciones originales de instalación](https://bun.com/docs/test)

[Abrir la web o descarga indicada por el autor](https://bun.com/docs/installation)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar Bun para mi objetivo y necesito pasos guiados. Lee https://bun.com/docs/test. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Crea una prueba mínima con la guía oficial y ejecuta bun test desde la carpeta del ejemplo..

**Qué comprobar:** La prueba pasa con el resultado correcto. Con un resultado esperado incorrecto, falla e indica la diferencia.

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Probar que un cálculo de totales con datos inventados devuelve el mismo importe antes y después de un cambio.
- Comprobar el formato de un proyecto web en una rama de prueba sin reescribir los archivos.

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| Tu objetivo encaja con estos ejemplos: Probar que un cálculo de totales con datos inventados devuelve el mismo importe antes y después de un cambio.; Comprobar el formato de un proyecto web en una rama de prueba sin reescribir los archivos. | Conserva tu entorno actual si dependes de una extensión o regla sin equivalente comprobado en Bun. |

**Limitaciones:** Revisar la versión, la licencia y los requisitos del README. La revisión es documental y no acredita una instalación ejecutada. El motor no garantiza equivalencia completa con tu configuración de Jest, Vitest, ESLint o Prettier. Los avisos de Bun consultados indican correcciones en 1.4.4 y 1.4.5. Revisa avisos vigentes y las licencias de las bibliotecas incluidas si vas a redistribuir el binario.

## Stack y modelos

- **Stack:** Rust, Cargo.toml, package.json
- **Etiquetas:** `JavaScript` `TypeScript` `pruebas unitarias` `formato` `lint` `runtime`
- **Modo de instalación sugerido:** 📖 **Referencia** — léelo o clónalo; no lo instales de entrada

## Enlaces

- 🐙 GitHub: [oven-sh/bun](https://github.com/oven-sh/bun)
- 🌐 Web: <https://bun.com>

## Fuentes y alcance de revisión

Acceso revisado el 2026-12-29. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/oven-sh/bun/blob/main/README.md)
- [Fuente 2](https://github.com/oven-sh/bun/releases/tag/bun-v1.5.0)
- [Fuente 3](https://bun.com/blog/bun-v1.5)
- [Fuente 4](https://bun.com/docs/installation)
- [Fuente 5](https://bun.com/docs/test)
- [Fuente 6](https://bun.com/docs/lint)
- [Fuente 7](https://bun.com/docs/runtime/check)
- [Fuente 8](https://bun.com/docs/format)
- [Fuente 9](https://github.com/oven-sh/bun/blob/bun-v1.5.0/LICENSE.md)
- [Fuente 10](https://github.com/oven-sh/bun/security/advisories)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
