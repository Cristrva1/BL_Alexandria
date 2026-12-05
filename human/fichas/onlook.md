[🏠 Inicio](../README.md) › [🎨 Diseñar y construir interfaces web](../categorias/09-dise-o-ui-frontend.md) › Diseño visual, canvas y builders

# ✏️ Onlook

> Aplicación de escritorio para diseñar sobre tu app real en un lienzo visual mientras tu agente de código (Claude Code o Codex) escribe los cambios.

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 27.2k | Apache-2.0 | TypeScript | 2026-11-10 |

**Ejecución** 🏠 local · **Rol** 🖥️ app · **Setup** 🟢 fácil

**Nivel:** 2 Intermedio — preparación sencilla; varios servicios con Docker Compose

**Puntuación de calidad** 56/100 · métricas del 2026-11-16 · [cómo se calcula](../calidad.md)

## ¿Qué es?

Onlook es un editor visual de código abierto (Apache-2.0) que desde la versión 2 se distribuye como aplicación de escritorio local. Según su README, publica instaladores para macOS (Apple silicon e Intel) y Windows x64; Linux no tiene instalador publicado.

## ¿Qué hace?

Abre un repositorio Git de tu equipo, arranca su servidor de desarrollo y muestra la app en un lienzo con marcos de móvil, tableta y escritorio. Puedes señalar elementos, pedir variaciones a tu agente y exportar bocetos a HTML, PNG, JPEG o PDF. Trabaja sobre una copia de trabajo para no tocar tu carpeta original.

## ¿Cómo lo hace?

Es una app Electron que no incluye modelo propio: conectas tu cuenta de Claude Code o de ChatGPT/Codex durante la configuración y ese agente edita el proyecto. Se instala desde la página de descarga oficial; el código fuente se compila en Mac con Bun y Node según SOURCE_BUILD.md, sin cuenta de Onlook ni claves en la nube.

## ¿Con qué otros repos se combina?

| Repo | Para qué juntarlos | Orden de instalación y cuidados |
|---|---|---|
| [Claude Code](claude-code.md) | Onlook no trae modelo propio: conectas Claude Code y ese agente escribe los cambios que pides en el lienzo (README de Onlook). | Instala y autentica Claude Code antes de abrir Onlook. |
| [Codex CLI](codex.md) | Alternativa a Claude Code como agente conectado: Onlook acepta tu cuenta de ChatGPT/Codex (README de Onlook). | Instala y autentica Codex antes de abrir Onlook. |
| [tailwindcss](tailwindcss.md) | Stack de estilos habitual en las apps web que se editan visualmente. | Configura Tailwind en el proyecto antes de abrirlo en Onlook. |
| [ui](ui.md) | Componentes base para las apps que diseñas. (combinación por arquitectura) | Inicializa shadcn/ui en el proyecto antes de editarlo visualmente. |

**Notas:** Alternativas (elige una): open-design.

Estado en GitHub: activo · último push 2026-12-05 · última versión publicada v2.0.2 (2026-11-19) · licencia declarada Apache-2.0 (consultado el 2026-12-05).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-11-15); no se instaló ni ejecutó. Fuentes: [1](https://github.com/onlook-dev/onlook/blob/main/README.md) · [2](https://github.com/onlook-dev/onlook/blob/main/SOURCE_BUILD.md)</sub>

## Ver similares

Grupo **Editores visuales de diseño con IA**: Onlook ocupa la posición 2 de 2 (alternativa). Orden por puntuación de calidad; revisa «Cuándo elegirlo» antes de decidir: no todos cubren lo mismo.

| # | Repo | Puntuación | Cuándo elegirlo |
|---:|---|---:|---|
| 1 | [open-design](open-design.md) ⭐ recomendado | 78 | Si buscas esto: espacio de diseño colaborativo con IA que genera, maqueta y anima interfaces desde lenguaje natural. |
| 2 | **Onlook** (esta ficha) | 56 | Si buscas esto: aplicación de escritorio para diseñar sobre tu app real en un lienzo visual mientras tu agente de código (Claude Code o Codex) escribe los cambios. |

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | Sin clave propia de API de IA en la ruta básica. No pide clave de API propia: el agente conectado usa tu cuenta de Claude Code o de ChatGPT/Codex |
| Claude Code | Integración documentada por el proyecto |
| Codex | Integración documentada por el proyecto |
| Antigravity | Integración no documentada |
| Modelos locales | Modelo local no documentado. La app y tu código se ejecutan en tu equipo; el modelo es el de tu agente conectado |
| Coste | Consumo del agente que ya utilizas. La app es gratuita y de código abierto; el coste depende del plan del agente que conectes |
| Equipo | Preparación según la ruta elegida. macOS (Apple silicon o Intel) o Windows x64; sin instalador para Linux |

Conecta tu cuenta de Claude Code o de ChatGPT/Codex; el consumo cuenta en ese plan

## Cómo empezar

Aplicación con interfaz. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- macOS o Windows x64
- un repositorio Git de prueba
- cuenta de Claude Code o de ChatGPT/Codex

1. Descarga el instalador oficial para tu sistema desde la página enlazada.
2. Abre la app y conecta tu cuenta de Claude Code o Codex en la configuración inicial.
3. Crea un proyecto a partir de una copia de prueba de tu repositorio y pide un cambio visual pequeño.
4. Revisa el diff en Git antes de integrar el cambio.

Instrucciones de la versión 2: ver README oficial (revisado el 2026-12-05, no ejecutadas por Alexandría). La compilación desde código para Mac está en SOURCE_BUILD.md.

[Instrucciones originales de instalación](https://github.com/onlook-dev/onlook/blob/main/README.md)

[Abrir la web o descarga indicada por el autor](https://www.onlook.com/install)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar Onlook para mi objetivo y necesito pasos guiados. Lee https://github.com/onlook-dev/onlook/blob/main/README.md. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Instala la app de escritorio, abre una copia de prueba de tu proyecto y pide a tu agente un cambio visual pequeño.

**Qué comprobar:** El cambio aparece en el lienzo y puedes revisar el diff en Git.

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Ajustar una interfaz React de forma visual
- Prototipar un rediseño sobre código

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| Tu objetivo encaja con estos ejemplos: Ajustar una interfaz React de forma visual; Prototipar un rediseño sobre código | Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo |

**Limitaciones:** Sin instalador para Linux; la compilación desde código está documentada solo para Mac. Necesitas una cuenta de Claude Code o Codex para editar con el agente

## Stack y modelos

- **Stack:** Aplicación de escritorio (macOS o Windows x64); un repositorio Git con su servidor de desarrollo; cuenta de Claude Code o Codex
- **Etiquetas:** `design` `ui` `coding-agent` `typescript`
- **Modo de instalación sugerido:** 📖 **Referencia** — léelo o clónalo; no lo instales de entrada

## Alternativas (elige una)

| Repo | ⭐ | Qué hace |
|---|---:|---|
| [open-design](open-design.md) | 108k | Espacio de diseño colaborativo con IA que genera, maqueta y anima interfaces desde lenguaje natural. |

## Enlaces

- 🐙 GitHub: [onlook-dev/onlook](https://github.com/onlook-dev/onlook)
- 🌐 Web: <https://onlook.com>

## Fuentes y alcance de revisión

Acceso revisado el 2026-12-05. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/onlook-dev/onlook/blob/main/README.md)
- [Fuente 2](https://github.com/onlook-dev/onlook/blob/main/SOURCE_BUILD.md)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
