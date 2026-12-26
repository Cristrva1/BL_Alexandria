[🏠 Inicio](../README.md) › [🎨 Diseñar y construir interfaces web](../categorias/09-dise-o-ui-frontend.md) › UI generada con IA y frontends para agentes

# 📚 A2UI

> Convierte JSON en componentes de interfaz para que un agente muestre formularios y tarjetas interactivas dentro de una aplicación.

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 20.5k | Apache-2.0 | TypeScript | 2026-12-26 |

**Ejecución** 🔀 híbrido · **Rol** 📚 librería/SDK · **Setup** 🟡 medio

**Nivel:** 2 Intermedio — preparación media; requiere programar con él

## ¿Qué es?

A2UI es una especificación abierta con bibliotecas para dibujar interfaces a partir de datos estructurados. Sirve cuando un chat necesita mostrar controles además de texto.

## ¿Qué hace?

Permite visualizar campos, tarjetas, botones y listas. El cliente conserva el control de los componentes y las acciones registradas.

## ¿Cómo lo hace?

Un procesador recibe los mensajes y aplica cambios a cada superficie. El renderizador usa el catálogo y el modelo de datos del cliente para mostrar los componentes.

## ¿Con qué otros repos se combina?

| Repo | Para qué juntarlos | Orden de instalación y cuidados |
|---|---|---|
| [CopilotKit](copilotkit.md) | Explora el transporte de eventos de un agente por AG-UI si necesitas conectar el cliente a un flujo conversacional. | — |
| [Vitest](vitest.md) | Prueba con datos ficticios la validación de mensajes y el manejo de eventos de tu cliente. | — |
| [LangGraph.js](langgraphjs.md) | Coordina un flujo con varios pasos que produzca datos para un cliente A2UI. | — |

Estado en GitHub: activo · último push 2026-12-25 · última versión publicada cli-v0.8.0 (2026-12-22) · licencia declarada Apache-2.0 (consultado el 2026-12-26).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-12-26); no se instaló ni ejecutó. Fuentes: [1](https://github.com/a2ui-project/a2ui/blob/dcc9f1820f6daacb2b8cd78ef2aa630c7f517651/README.md) · [2](https://a2ui.org/concepts/overview/) · [3](https://a2ui.org/guides/client-integration/) · [4](https://a2ui-project.github.io/composer/) · [5](https://github.com/a2ui-project/composer/blob/00a78e471b002deb2c9fa6a4e3e8fdc3db7deeee/package.json) · [6](https://github.com/a2ui-project/composer/commit/7668155342149e9d92dbe898ef7b7c534fe4e7b3) · [7](https://github.com/a2ui-project/a2ui/security/advisories/GHSA-72qq-p3r5-f7wq) · [8](https://github.com/a2ui-project/a2ui/actions/runs/51680989735)</sub>

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | API de IA opcional. La muestra y el renderizado de JSON fijo funcionan sin una clave. El asistente Gemini de Composer y un generador conectado a un proveedor de IA se configuran aparte. |
| Claude Code | Integración no documentada |
| Codex | Integración no documentada |
| Antigravity | Integración no documentada |
| Modelos locales | La función básica no necesita un modelo. El renderizador puede recibir JSON preparado sin usar un modelo. Si construyes un agente, comprueba que el generador y el servidor que elijas respeten el esquema. |
| Coste | Sin pago a un modelo en la ruta básica. La demostración pública y el código abierto permiten una primera prueba sin costo. Si eliges generación mediante un proveedor, consulta sus cuotas antes de conectarlo. |
| Equipo | Equipo normal; revisar dependencias. Un navegador basta para probar Composer. La integración web añade Node.js y las dependencias del framework descritas en la guía. |

Puedes pedir ayuda para preparar el cliente a Claude Code, Codex o Antigravity. La documentación revisada describe el renderizador y el agente propio. El modelo que genere sus mensajes depende de tu integración.

## Cómo empezar

Pieza para un proyecto de código. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- Un entorno de desarrollo compatible con el lenguaje y los requisitos del README.

1. Abre A2UI Composer desde el enlace de la ficha. Si aparece la opción de añadir una clave de Gemini, déjala vacía. La muestra inicial se dibuja con datos de ejemplo.
2. En A2UI JSON Editor localiza un texto de la interfaz de ejemplo. En Rendered A2UI Preview comprueba dónde aparece y abre Component Tree para ver qué componente lo contiene.
3. Para usar A2UI en una web propia, prepara un proyecto de prueba con Node.js y React. Abre How to Integrate A2UI into a Client, elige React y sigue Step 1: Install dependencies. Comprueba qué versión de @a2ui/web_core queda en el archivo de dependencias antes de iniciar el proyecto.
4. Prueba primero con un mensaje JSON fijo y una acción que solo registre un evento de prueba. Mantén desactivados los enlaces externos y las acciones sobre datos reales mientras compruebas el comportamiento.

Comando de entrada seleccionado y presente en la fuente revisada; consulta la instalación completa y sus requisitos. No se ha ejecutado este proyecto.

[Instrucciones originales de instalación](https://github.com/a2ui-project/a2ui/blob/main/README.md)

[Abrir la web o descarga indicada por el autor](https://a2ui-project.github.io/composer/)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar A2UI para mi objetivo y necesito pasos guiados. Lee https://github.com/a2ui-project/a2ui/blob/main/README.md. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Abre la muestra inicial de A2UI Composer y espera a que cargue Rendered A2UI Preview..

**Qué comprobar:** La vista previa muestra un formulario y Component Tree identifica sus componentes..

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Previsualizar un formulario de reservas ficticio y comprobar cómo se relacionan los campos con el JSON.
- Diseñar una tarjeta de estado para un chat que muestre nombre y fecha de una tarea de prueba.

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| Tu objetivo encaja con estos ejemplos: Previsualizar un formulario de reservas ficticio y comprobar cómo se relacionan los campos con el JSON.; Diseñar una tarjeta de estado para un chat que muestre nombre y fecha de una tarea de prueba. | buscas una aplicación lista y no quieres preparar un proyecto de código |

**Limitaciones:** Revisar la versión, la licencia y los requisitos del README. La revisión es documental y no acredita una instalación ejecutada. El aviso GHSA-72qq-p3r5-f7wq afecta a @a2ui/web_core 0.9.0, 0.9.1, 0.9.2, 0.10.0 y 0.10.1. Usa una versión corregida compatible, valida los mensajes y limita las acciones del cliente.

## Stack y modelos

- **Stack:** TypeScript, package.json, pyproject.toml
- **Etiquetas:** `interfaces` `componentes` `JSON` `prototipos web`
- **Modo de instalación sugerido:** 📖 **Referencia** — léelo o clónalo; no lo instales de entrada

## Enlaces

- 🐙 GitHub: [a2ui-project/a2ui](https://github.com/a2ui-project/a2ui)
- 🌐 Web: <https://a2ui.org/>

## Fuentes y alcance de revisión

Acceso revisado el 2026-12-26. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/a2ui-project/a2ui/blob/main/README.md)
- [Fuente 2](https://github.com/a2ui-project/a2ui/blob/dcc9f1820f6daacb2b8cd78ef2aa630c7f517651/README.md)
- [Fuente 3](https://a2ui.org/concepts/overview/)
- [Fuente 4](https://a2ui.org/guides/client-integration/)
- [Fuente 5](https://a2ui-project.github.io/composer/)
- [Fuente 6](https://github.com/a2ui-project/composer/blob/00a78e471b002deb2c9fa6a4e3e8fdc3db7deeee/package.json)
- [Fuente 7](https://github.com/a2ui-project/composer/commit/7668155342149e9d92dbe898ef7b7c534fe4e7b3)
- [Fuente 8](https://github.com/a2ui-project/a2ui/security/advisories/GHSA-72qq-p3r5-f7wq)
- [Fuente 9](https://github.com/a2ui-project/a2ui/actions/runs/51680989735)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
