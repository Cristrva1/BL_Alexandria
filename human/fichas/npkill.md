[🏠 Inicio](../README.md) › [🧑‍💻 Entender código y comprobar su calidad](../categorias/07-inteligencia-de-c-digo-datos-entrenamiento.md) › CLIs y SDKs de desarrollo

# 🖥️ npkill

> Muestra cuánto espacio ocupan carpetas generadas por herramientas de desarrollo y permite revisarlas antes de eliminar residuos.

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 9.6k | MIT | TypeScript | 2026-11-22 |

**Ejecución** 🏠 local · **Rol** 🖥️ app · **Setup** 🟢 fácil

**Nivel:** 1 Básico — preparación sencilla

**Puntuación de calidad** 56/100 · métricas del 2026-11-26 · [cómo se calcula](../calidad.md)

## ¿Qué es?

Una herramienta de terminal para localizar carpetas generadas durante el desarrollo y revisar el espacio que ocupan.

## ¿Qué hace?

Muestra la ruta y el tamaño de directorios como node_modules para que decidas cuáles conviene conservar.

## ¿Cómo lo hace?

Escanea rutas según perfiles de desarrollo y muestra el espacio de cada candidato antes del borrado.

Estado en GitHub: activo · último push 2026-11-16 · última versión publicada v1.0.0 (2026-11-12) · licencia declarada MIT (consultado el 2026-11-22).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-11-22); no se instaló ni ejecutó. Fuentes: [1](https://github.com/voidcosmos/npkill/blob/ca908483869c51ccf81dcde05a717c165b053785/README.md) · [2](https://npkill.js.org) · [3](https://github.com/voidcosmos/npkill#usage) · [4](https://github.com/voidcosmos/npkill/blob/main/LICENSE)</sub>

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | Sin clave propia de API de IA en la ruta básica. La primera prueba descrita no llama a un modelo generativo ni exige una clave de IA. |
| Claude Code | Integración no documentada |
| Codex | Integración no documentada |
| Antigravity | Integración no documentada |
| Modelos locales | La función básica no necesita un modelo. La función básica no depende de un modelo de lenguaje. No se presenta como un asistente de IA autónomo. |
| Coste | Sin pago a un modelo en la ruta básica. Sin pago a un modelo en esta ruta; los recursos, cuentas externas o despliegue elegidos pueden tener costes. |
| Equipo | Equipo normal; revisar dependencias. Node.js/npm para la distribución oficial y una carpeta de prueba sin datos importantes. |

Poder usar un agente para instalar código no acredita que su suscripción ejecute esta aplicación.

## Cómo empezar

Requiere preparación técnica. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- Node.js/npm para la distribución oficial y una carpeta de prueba sin datos importantes.

1. Abre Usage, elige el paquete oficial y limita el directorio a una carpeta de prueba con el modo de simulación.
2. Usa el modo documentado de simulación dentro de la carpeta de prueba, sin confirmar eliminaciones.
3. Comprueba el resultado: ves una lista de candidatos y los archivos del ejemplo siguen presentes.

La primera prueba se propone; no se ejecutó el proyecto.

[Instrucciones originales de instalación](https://npkill.js.org)

[Abrir la web o descarga indicada por el autor](https://npkill.js.org)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar npkill para mi objetivo y necesito pasos guiados. Lee https://npkill.js.org. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Usa el modo documentado de simulación dentro de la carpeta de prueba, sin confirmar eliminaciones..

**Qué comprobar:** La simulación muestra las rutas y tamaños de las carpetas candidatas, y los archivos de prueba siguen en su sitio..

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Medir el tamaño de node_modules en un proyecto de ejemplo.
- Revisar sin borrar los residuos de un directorio de pruebas.

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| quieres revisar qué carpetas de dependencias ocupan más espacio en un proyecto de prueba | necesitas recuperar archivos eliminados o no puedes verificar qué rutas son prescindibles |

**Limitaciones:** Una eliminación real puede ser irreversible. Verifica la ruta y el modo antes de confirmar; no barrer todo el disco para la primera prueba. El tamaño de una carpeta no indica si es seguro borrarla. La revisión fue documental. No se probaron la instalación ni los binarios.

## Stack y modelos

- **Stack:** TypeScript, package.json
- **Modo de instalación sugerido:** 📖 **Referencia** — léelo o clónalo; no lo instales de entrada

## Enlaces

- 🐙 GitHub: [voidcosmos/npkill](https://github.com/voidcosmos/npkill)
- 🌐 Web: <https://npkill.js.org>

## Fuentes y alcance de revisión

Acceso revisado el 2026-11-22. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/voidcosmos/npkill/blob/ca908483869c51ccf81dcde05a717c165b053785/README.md)
- [Fuente 2](https://npkill.js.org)
- [Fuente 3](https://github.com/voidcosmos/npkill#usage)
- [Fuente 4](https://github.com/voidcosmos/npkill/blob/main/LICENSE)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
