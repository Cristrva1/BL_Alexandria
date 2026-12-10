[🏠 Inicio](../README.md) › [🧑‍💻 Entender código y comprobar su calidad](../categorias/07-inteligencia-de-c-digo-datos-entrenamiento.md) › Calidad, seguridad y benchmarks de código

# 🖥️ Lighthouse

> Analiza una página web y genera un informe con comprobaciones de rendimiento, accesibilidad y prácticas para mejorarla.

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 31.3k | Apache-2.0 | JavaScript | 2026-12-08 |

**Ejecución** 🏠 local · **Rol** 🖥️ app · **Setup** 🟢 fácil

**Nivel:** 1 Básico — preparación sencilla; app o instalador listo para usar

**Puntuación de calidad** 64/100 · métricas del 2026-12-08 · [cómo se calcula](../calidad.md)

## ¿Qué es?

Auditor de páginas web incluido en Chrome DevTools y disponible como herramienta de automatización.

## ¿Qué hace?

Genera informes de rendimiento, accesibilidad, buenas prácticas y SEO con recursos para corregir hallazgos.

## ¿Cómo lo hace?

Abre una URL en Chrome o Chromium, observa su carga y evalúa reglas sobre la página y sus recursos.

## ¿Con qué otros repos se combina?

| Repo | Para qué juntarlos | Orden de instalación y cuidados |
|---|---|---|
| [Chrome DevTools MCP](chrome-devtools-mcp.md) | Inspecciona con DevTools el elemento o recurso señalado por el informe. | Genera primero el informe y luego investiga el hallazgo con una sesión de prueba. |
| [playwright](playwright.md) | Prueba el recorrido principal con Playwright además de revisar el informe de la página. | Define un recorrido de ejemplo y audita la pantalla a la que llega. |
| [Pillow](pillow.md) | Reduce el peso o tamaño de una imagen de prueba y repite la medición. | Guarda el informe inicial, crea una copia optimizada y compara los resultados con las mismas condiciones. |

Estado en GitHub: activo · último push 2026-12-08 · última versión publicada v13.7.0 (2026-12-02) · licencia declarada Apache-2.0 (consultado el 2026-12-08).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-12-08); no se instaló ni ejecutó. Fuentes: [1](https://github.com/GoogleChrome/lighthouse/blob/main/readme.md) · [2](https://developer.chrome.com/docs/lighthouse/overview/) · [3](https://developer.chrome.com/docs/lighthouse/accessibility/button-name) · [4](https://github.com/GoogleChrome/lighthouse/releases/tag/v13.7.0) · [5](https://www.npmjs.com/package/lighthouse/v/13.7.0) · [6](https://github.com/GoogleChrome/lighthouse/security/advisories/GHSA-wc53-g59r-qjv2)</sub>

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | Sin clave propia de API de IA en la ruta básica. La primera prueba funciona sin cuenta ni clave de API. |
| Claude Code | Integración no documentada |
| Codex | Integración no documentada |
| Antigravity | Integración no documentada |
| Modelos locales | La función básica no necesita un modelo. La función básica se ejecuta en el equipo sin un modelo de IA. |
| Coste | Sin pago a un modelo en la ruta básica. Apache-2.0. La auditoría local con Chrome DevTools o la CLI no requiere pago ni cuenta. |
| Equipo | Equipo normal; revisar dependencias. Chrome actualizado para DevTools. Para la CLI 13.7.0, Node 22.19 o posterior y un navegador Chrome o Chromium compatible. |

Claude Code, Codex o Antigravity pueden ayudar a preparar el ejercicio. La ejecución local usa la herramienta instalada.

## Cómo empezar

Aplicación con interfaz. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- Chrome actualizado para la ruta DevTools. Node y Chromium compatibles para CLI.

1. Abre tu página de pruebas en Chrome actualizado. El panel Lighthouse de DevTools permite empezar sin instalar un paquete.
2. En el panel Lighthouse, elige las comprobaciones de accesibilidad y pulsa Analyze page load.
3. Abre una comprobación fallida y corrige un aspecto cada vez. Por ejemplo, da un nombre visible a un botón vacío.
4. Genera otro informe con la misma configuración y comprueba si se resolvió ese hallazgo. Si lo automatizas con Node, el paquete lighthouse 13.7.0 contiene la corrección de seguridad revisada.

Se comprobó la CLI 13.7.0 en una página de prueba y con dos estados del nombre del botón. El panel DevTools tiene su propia versión.

[Instrucciones originales de instalación](https://developer.chrome.com/docs/lighthouse/overview/)

[Abrir la web o descarga indicada por el autor](https://developer.chrome.com/docs/lighthouse/overview/)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar Lighthouse para mi objetivo y necesito pasos guiados. Lee https://developer.chrome.com/docs/lighthouse/overview/. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Analiza una página local con un botón vacío y vuelve a analizarla después de añadir el texto Guardar..

**Qué comprobar:** La comprobación del nombre del botón falla al principio y se aprueba después del cambio..

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Revisar si los botones de una página de prueba tienen nombre accesible.
- Medir si una imagen optimizada cambia el rendimiento del mismo sitio.

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| Tu objetivo encaja con estos ejemplos: Revisar si los botones de una página de prueba tienen nombre accesible.; Medir si una imagen optimizada cambia el rendimiento del mismo sitio. | Para comprobar un proceso completo de varias pantallas o simular tráfico simultáneo, elige una herramienta de pruebas de navegador o de carga. |

**Limitaciones:** Revisar la versión, la licencia y los requisitos del README. La revisión es documental y no acredita una instalación ejecutada. El informe automatizado cubre un subconjunto de accesibilidad. La corrección revisada se incluye en la CLI 13.7.0. Las versiones integradas en otros productos siguen su propio calendario.

## Stack y modelos

- **Stack:** JavaScript, package.json
- **Etiquetas:** `rendimiento web` `accesibilidad` `chrome` `seo técnico`
- **Modo de instalación sugerido:** 📖 **Referencia** — léelo o clónalo; no lo instales de entrada

## Enlaces

- 🐙 GitHub: [GoogleChrome/lighthouse](https://github.com/GoogleChrome/lighthouse)
- 🌐 Web: <https://developer.chrome.com/docs/lighthouse/overview/>

## Fuentes y alcance de revisión

Acceso revisado el 2026-12-08. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/GoogleChrome/lighthouse/blob/main/readme.md)
- [Fuente 2](https://developer.chrome.com/docs/lighthouse/overview/)
- [Fuente 3](https://developer.chrome.com/docs/lighthouse/accessibility/button-name)
- [Fuente 4](https://github.com/GoogleChrome/lighthouse/releases/tag/v13.7.0)
- [Fuente 5](https://www.npmjs.com/package/lighthouse/v/13.7.0)
- [Fuente 6](https://github.com/GoogleChrome/lighthouse/security/advisories/GHSA-wc53-g59r-qjv2)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
