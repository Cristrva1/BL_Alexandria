[🏠 Inicio](../README.md) › [🕸️ Construir agentes y coordinar equipos de IA](../categorias/03-frameworks-orquestaci-n-de-agentes.md) › Frameworks en TypeScript y multi-lenguaje

# 📚 Eve

> Ayuda a construir agentes con estado usando archivos de configuración, instrucciones y herramientas que puedes versionar con Git.

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 6k | Apache-2.0 | TypeScript | 2026-11-22 |

**Ejecución** 🔀 híbrido · **Rol** 📚 librería/SDK · **Setup** 🟡 medio

**Nivel:** 2 Intermedio — preparación media; requiere programar con él; requiere clave de API

**Puntuación de calidad** 63/100 · métricas del 2026-11-26 · [cómo se calcula](../calidad.md)

## ¿Qué es?

Un entorno de desarrollo para agentes con estado cuyas instrucciones y herramientas se definen en archivos.

## ¿Qué hace?

Permite modificar el comportamiento del agente y revisar en Git qué instrucciones cambiaron entre versiones.

## ¿Cómo lo hace?

Organiza cada agente en archivos que definen instrucciones, estado, herramientas y funciones.

Estado en GitHub: activo · último push 2026-11-22 · última versión publicada eve@1.3.0 (2026-11-20) · licencia declarada Apache-2.0 (consultado el 2026-11-22).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-11-22); no se instaló ni ejecutó. Fuentes: [1](https://github.com/vercel/eve/blob/5c52fbff40d90e55ef1aa27daa467c298479b374/README.md) · [2](https://eve.dev/) · [3](https://github.com/vercel/eve/blob/main/LICENSE)</sub>

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | API de IA opcional. El ejemplo con Ollama usa un servidor en el equipo sin clave de un proveedor remoto. Los proveedores alojados y AI Gateway requieren su propia autenticación. |
| Claude Code | Integración no documentada |
| Codex | Integración no documentada |
| Antigravity | Integración no documentada |
| Modelos locales | Modelos locales documentados. La guía incluye modelos servidos localmente con Ollama, LM Studio, llama.cpp o vLLM a través de la interfaz de chat de OpenAI. Elige un modelo compatible con las herramientas y el tamaño de contexto que necesita el agente. |
| Coste | El coste depende del proveedor o la ruta. Puedes usar un servidor propio. Los servicios de modelos, alojamiento y almacenamiento se cobran según el proveedor elegido. |
| Equipo | Memoria y GPU según el modelo. Node.js con npm. En la ruta local, revisa memoria y contexto del modelo. Con un proveedor alojado, comprueba las credenciales. |

Poder usar un agente para instalar código no acredita que su suscripción ejecute esta aplicación.

## Cómo empezar

Pieza para un proyecto de código. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- Node.js/npm y autenticación para el proveedor o AI Gateway documentado; hosting opcional.

1. Lee Quick start y autentica el proveedor antes de usar el inicializador en una carpeta temporal.
2. Lee la guía rápida, elige un proveedor y crea un agente en un proyecto temporal con texto ficticio.
3. Comprueba el resultado: la interfaz de terminal inicia y responde con el proveedor elegido.

La primera prueba se propone; no se ejecutó el proyecto.

[Instrucciones originales de instalación](https://eve.dev/)

[Abrir la web o descarga indicada por el autor](https://eve.dev/)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar Eve para mi objetivo y necesito pasos guiados. Lee https://eve.dev/. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Lee la guía rápida, elige un proveedor y crea un agente en un proyecto temporal con texto ficticio..

**Qué comprobar:** La terminal inicia el agente del proyecto temporal y muestra la respuesta del proveedor elegido a la pregunta ficticia..

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Probar un agente de preguntas sobre una tarea ficticia.
- Versionar una habilidad de un asistente y revisar un cambio en sus instrucciones.

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| quieres mantener las reglas y funciones de un agente junto al código de un proyecto | necesitas un chat listo para usar sin configurar un proveedor de modelos |

**Limitaciones:** La licencia del framework no cubre AI Gateway, tokens ni despliegue; no asumas que tu suscripción de Codex o Claude Code concede acceso al modelo de Eve. La revisión fue documental. No se probaron la instalación ni los binarios.

## Stack y modelos

- **Stack:** TypeScript, package.json
- **Modo de instalación sugerido:** 📖 **Referencia** — léelo o clónalo; no lo instales de entrada

## Enlaces

- 🐙 GitHub: [vercel/eve](https://github.com/vercel/eve)
- 🌐 Web: <https://eve.dev>

## Fuentes y alcance de revisión

Acceso revisado el 2026-12-14. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/vercel/eve/blob/5c52fbff40d90e55ef1aa27daa467c298479b374/README.md)
- [Fuente 2](https://eve.dev/)
- [Fuente 3](https://github.com/vercel/eve/blob/main/LICENSE)
- [Fuente 4](https://github.com/vercel/eve/blob/main/docs/agent-config.md)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
