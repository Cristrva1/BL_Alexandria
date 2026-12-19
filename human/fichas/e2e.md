[🏠 Inicio](../README.md) › [🕷️ Navegadores y automatización web](../categorias/32-navegadores-automatizacion-web.md) › Automatización y pruebas por código

# 📚 e2e

> Framework de TypeScript para probar apps web y móviles con comprobaciones exactas y pasos opcionales guiados por un agente de IA.

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 15.1k | Apache-2.0 | TypeScript | 2026-12-15 |

**Ejecución** 🔀 híbrido · **Rol** 📚 librería/SDK · **Setup** 🟡 medio · **MCP** 🔌 sí

**Nivel:** 2 Intermedio — preparación media; requiere programar con él

## ¿Qué es?

Un framework de TypeScript para recorrer una aplicación y comprobar el resultado que recibe la persona usuaria.

## ¿Qué hace?

Prueba flujos como abrir una página, enviar un formulario de demostración o navegar por una app móvil en un simulador.

## ¿Cómo lo hace?

Localiza controles y verifica estados con comprobaciones escritas en código. Los pasos opcionales del agente pueden grabar acciones verificadas para repetirlas.

## ¿Con qué otros repos se combina?

| Repo | Para qué juntarlos | Orden de instalación y cuidados |
|---|---|---|
| [Storybook](storybook.md) | Ofrece pantallas de componentes de prueba que el navegador puede abrir y comprobar. | — |
| [Ollama](ollama.md) | Puede servir un modelo local para añadir pasos de agente a las pruebas. | — |
| [Codex CLI](codex.md) | Puede preparar y revisar pruebas y ejecutar pasos del agente mediante el adaptador ACP documentado. | — |
| [TLA-ts](tla-ts.md) | Combinación recíproca: TLA-ts lo enlaza como «Comprueba cómo se manifiestan en la interfaz los estados esperados del sistema». | Orden indicado desde TLA-ts: sin orden específico |

Estado en GitHub: activo · último push 2026-12-15 · última versión publicada @e2e-dev/core@0.26.1 (2026-12-02) · licencia declarada Apache-2.0 (consultado el 2026-12-15).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-12-15); no se instaló ni ejecutó. Fuentes: [1](https://github.com/e2e-inc/e2e/blob/main/README.md) · [2](https://github.com/e2e-inc/e2e/blob/26eb3231f29b0015bdc1725f648b30086868677d/docs/quickstart.mdx) · [3](https://github.com/e2e-inc/e2e/blob/26eb3231f29b0015bdc1725f648b30086868677d/docs/subscriptions.mdx) · [4](https://github.com/e2e-inc/e2e/blob/26eb3231f29b0015bdc1725f648b30086868677d/docs/models.mdx) · [5](https://github.com/e2e-inc/e2e/blob/26eb3231f29b0015bdc1725f648b30086868677d/docs/security.mdx) · [6](https://github.com/e2e-inc/e2e/releases/tag/e2e%400.26.1) · [7](https://github.com/e2e-inc/e2e/actions/runs/49170670040) · [8](https://github.com/e2e-inc/e2e/security/advisories)</sub>

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | API de IA opcional. La prueba inicial con controles y comprobaciones exactas funciona sin clave ni modelo. Los pasos con IA pueden consumir la API que configures. |
| Claude Code | Integración documentada por el proyecto |
| Codex | Integración documentada por el proyecto |
| Antigravity | Compatibilidad por confirmar |
| Modelos locales | Modelos locales documentados. La guía de modelos de la versión revisada documenta la conexión a un servidor compatible con OpenAI y describe el ajuste para Ollama. |
| Coste | El coste depende del proveedor o la ruta. El código es Apache-2.0. Una prueba web local se puede preparar sin comprar software. El proveedor de IA, los dispositivos alojados y el soporte pueden tener coste. |
| Equipo | Preparación según la ruta elegida. Para web, Node.js compatible y navegador. Usa WSL en Windows. Para iOS, macOS con Xcode y simulador. Para Android, Android SDK y emulador. |

La versión revisada documenta Claude Code y Codex con adaptadores ACP y la sesión de cada cliente. La documentación general menciona Antigravity, cuya disponibilidad en la versión revisada queda por confirmar.

## Cómo empezar

Pieza para un proyecto de código. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- Un entorno de desarrollo compatible con el lenguaje y los requisitos del README.

1. Abre una copia de tu app web de prueba y entra a su carpeta desde una terminal. Instala Node.js 24.8 o posterior, o Node.js 22 a partir de 22.22.3. En Windows, usa WSL.
2. Ejecuta el comando de inicio. Selecciona Web y Skip for now para preparar pruebas sin IA. Revisa los cambios que muestra el asistente antes de aceptarlos.
3. Inicia la aplicación y confirma que su dirección coincide con la del archivo e2e.config.ts. Ejecuta npx e2e run desde la misma carpeta.
4. Abre el resultado y comprueba que el ejemplo detecta el contenido de la portada. Cambia la comprobación para buscar un encabezado real de tu página de prueba y vuelve a ejecutarla.

**Entrada documentada (consulta la sintaxis original):**

```
npx e2e init
```

Comando de entrada seleccionado y presente en la fuente revisada; consulta la instalación completa y sus requisitos. No se ha ejecutado este proyecto.

[Instrucciones originales de instalación](https://github.com/e2e-inc/e2e/blob/main/README.md)

[Abrir la web o descarga indicada por el autor](https://github.com/e2e-inc/e2e/blob/26eb3231f29b0015bdc1725f648b30086868677d/docs/quickstart.mdx)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar e2e para mi objetivo y necesito pasos guiados. Lee https://github.com/e2e-inc/e2e/blob/main/README.md. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Ejecuta la prueba inicial en una app web local, seleccionando Skip for now al configurar el modelo..

**Qué comprobar:** La terminal indica que pasó la comprobación del contenido visible de la portada..

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Verificar que un formulario local de demostración muestra un mensaje de confirmación después de enviarlo con datos ficticios.
- Comprobar que una aplicación Android de ejemplo abre la pantalla esperada en un emulador.

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| Quieres probar navegador y apps móviles con TypeScript y añadir pasos de IA solo donde una acción sea difícil de mantener con código. Para una suite web de pasos exactos, considera Playwright. Si tu equipo ya usa WebDriver y Appium, revisa WebdriverIO. | buscas una aplicación lista y no quieres preparar un proyecto de código |

**Limitaciones:** Revisar la versión, la licencia y los requisitos del README. La revisión es documental y no acredita una instalación ejecutada. Prueba solo en tu aplicación y con cuentas ficticias. Los modelos remotos pueden recibir capturas cuando activas el agente. Revisa las dependencias y los permisos del asistente de instalación.

## Stack y modelos

- **Stack:** TypeScript, Cargo.toml, package.json
- **Etiquetas:** `e2e` `testing` `android` `ios` `playwright`
- **Modo de instalación sugerido:** 📖 **Referencia** — léelo o clónalo; no lo instales de entrada

## Alternativas (elige una)

| Repo | ⭐ | Qué hace |
|---|---:|---|
| [playwright](playwright.md) | 100k | Framework de Microsoft para automatización y testing de navegadores Chromium, Firefox y WebKit, con una sola API multiplataforma y soporte multi-lenguaje. |
| [WebdriverIO](webdriverio.md) | 9.9k | Framework de automatización de navegadores y apps móviles para Node.js basado en WebDriver, WebDriver BiDi y Appium, con servidor MCP para asistentes de IA. |

## Enlaces

- 🐙 GitHub: [e2e-inc/e2e](https://github.com/e2e-inc/e2e)
- 🌐 Web: <https://e2e.com>

## Fuentes y alcance de revisión

Acceso revisado el 2026-12-15. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/e2e-inc/e2e/blob/main/README.md)
- [Fuente 2](https://github.com/e2e-inc/e2e/blob/26eb3231f29b0015bdc1725f648b30086868677d/docs/quickstart.mdx)
- [Fuente 3](https://github.com/e2e-inc/e2e/blob/26eb3231f29b0015bdc1725f648b30086868677d/docs/subscriptions.mdx)
- [Fuente 4](https://github.com/e2e-inc/e2e/blob/26eb3231f29b0015bdc1725f648b30086868677d/docs/models.mdx)
- [Fuente 5](https://github.com/e2e-inc/e2e/blob/26eb3231f29b0015bdc1725f648b30086868677d/docs/security.mdx)
- [Fuente 6](https://e2e.com/docs/subscriptions)
- [Fuente 7](https://e2e.com/privacy)
- [Fuente 8](https://github.com/e2e-inc/e2e/actions/runs/49170670040)
- [Fuente 9](https://github.com/e2e-inc/e2e/security/advisories)
- [Fuente 10](https://www.npmjs.com/package/e2e/v/0.26.1)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
