[🏠 Inicio](../README.md) › [🕸️ Infraestructura, despliegue y herramientas para agentes](../categorias/22-infraestructura-despliegue.md) › Infraestructura: sandboxes, herramientas y protocolos

# 📂 Agent2Agent (A2A)

> Define un protocolo abierto para que agentes de aplicaciones distintas se descubran, intercambien mensajes y comuniquen el estado de sus tareas.

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 27.1k | Apache-2.0 | Shell | 2026-12-29 |

**Ejecución** 🏠 local · **Rol** 📂 catálogo/recurso · **Setup** 🟡 medio

**Nivel:** 2 Intermedio — la prueba guiada requiere un entorno virtual de Python y conectar un cliente con un servidor local · corregido a mano

**Puntuación de calidad** 60/100 · métricas del 2026-12-29 · [cómo se calcula](../calidad.md)

## ¿Qué es?

La especificación abierta Agent2Agent para comunicar aplicaciones que exponen agentes mediante una interfaz compartida.

## ¿Qué hace?

Describe cómo descubrir un agente, enviarle mensajes y recibir estados, actualizaciones y resultados de una tarea.

## ¿Cómo lo hace?

Usa tarjetas de agente, mensajes y tareas con formatos comunes. El ejemplo Hello World usa una interfaz JSON-RPC en la interfaz local del propio equipo.

## ¿Con qué otros repos se combina?

| Repo | Para qué juntarlos | Orden de instalación y cuidados |
|---|---|---|
| [Agent Development Kit (ADK)](adk-python.md) | Construye un agente que puedas exponer mediante la integración A2A documentada por ADK. | — |
| [LangGraph](langgraph.md) | Organiza los pasos de tu agente antes de exponerlo mediante una interfaz A2A compatible. | — |
| [FastMCP](fastmcp.md) | Prepara las herramientas del agente con MCP y reserva A2A para los mensajes entre agentes. | — |

Estado en GitHub: activo · último push 2026-12-16 · última versión publicada v1.0.1 (2026-05-28) · licencia declarada Apache-2.0 (consultado el 2026-12-29).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-12-29); no se instaló ni ejecutó. Fuentes: [1](https://github.com/a2aproject/A2A/releases/tag/v1.0.1) · [2](https://github.com/a2aproject/a2a-samples/tree/81e5f1bec7f6e47ff3e48ad4c3d405479337e002/samples/python/agents/helloworld) · [3](https://github.com/a2aproject/a2a-python/releases/tag/v1.4.1) · [4](https://a2a-protocol.org/latest/specification/) · [5](https://github.com/a2aproject/a2a-python/security/advisories)</sub>

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | Sin clave propia de API de IA en la ruta básica. La demostración devuelve un texto fijo sin credenciales ni llamadas a un proveedor de IA. Cada agente real decide cómo genera su respuesta. |
| Claude Code | Integración no documentada |
| Codex | Integración no documentada |
| Antigravity | Integración no documentada |
| Modelos locales | La función básica no necesita un modelo. El ejemplo no carga modelos. Un agente implementado detrás del protocolo puede elegir su motor. |
| Coste | Sin pago a un modelo en la ruta básica. La especificación, el SDK y la prueba local se pueden usar gratis. Un agente externo o su alojamiento pueden tener costes propios. |
| Equipo | Equipo normal; revisar dependencias. Python 3.10 o posterior, dos terminales y puerto local 9999 libre. La demostración no usa GPU. |

No se requiere una suscripción de Claude Code, Codex ni Antigravity. Puedes usar uno para ayudarte a configurar el ejemplo. Las integraciones requieren un cliente o un servidor A2A y se revisan por separado.

## Cómo empezar

Pieza para un proyecto de código. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- Python 3.10 o posterior, un entorno virtual y una copia del ejemplo Hello World.

1. Abre el ejemplo Hello World Agent enlazado. Prepara Python 3.10 o posterior, descarga ese ejemplo del repositorio oficial y abre su carpeta samples/python/agents/helloworld.
2. Crea un entorno virtual y actívalo en las dos terminales. Para repetir la revisión, instala en ese entorno a2a-sdk[http-server] en la versión 1.4.1, uvicorn y pytest. El archivo de requisitos del ejemplo fija una versión anterior del SDK.
3. En la primera terminal usa python __main__.py. El ejemplo escucha en 127.0.0.1:9999. En la segunda usa python test_client.py para leer la tarjeta y enviar un texto de prueba.
4. Comprueba el estado completado y el texto devuelto. Al terminar, detén la primera terminal con Ctrl+C. Mantén la muestra en 127.0.0.1 y usa solo datos ficticios.

**Entrada documentada (consulta la sintaxis original):**

```
python __main__.py
```

El ejemplo abre el puerto local 9999. Se revisó con el SDK Python 1.4.1 sin credenciales.

[Instrucciones originales de instalación](https://github.com/a2aproject/a2a-samples/tree/81e5f1bec7f6e47ff3e48ad4c3d405479337e002/samples/python/agents/helloworld)

[Abrir la web o descarga indicada por el autor](https://github.com/a2aproject/a2a-samples/tree/81e5f1bec7f6e47ff3e48ad4c3d405479337e002/samples/python/agents/helloworld)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar Agent2Agent (A2A) para mi objetivo y necesito pasos guiados. Lee https://github.com/a2aproject/a2a-samples/tree/81e5f1bec7f6e47ff3e48ad4c3d405479337e002/samples/python/agents/helloworld. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Arranca el servidor Hello World y ejecuta el cliente del ejemplo en otra terminal..

**Qué comprobar:** El cliente muestra la tarjeta Hello World Agent y el resultado de la tarea con el texto enviado.

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Enviar un mensaje de prueba desde un cliente local a un agente que confirma que lo recibió.
- Consultar la tarjeta y el estado de un agente ficticio que genera un resumen de un catálogo.

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| Tu objetivo encaja con estos ejemplos: Enviar un mensaje de prueba desde un cliente local a un agente que confirma que lo recibió.; Consultar la tarjeta y el estado de un agente ficticio que genera un resumen de un catálogo. | Si tu aplicación solo necesita ejecutar herramientas desde un cliente, empieza por un servidor MCP. |

**Limitaciones:** Revisar la versión, la licencia y los requisitos del README. La revisión es documental y no acredita una instalación ejecutada. El ejemplo escucha solo en la interfaz local. Antes de habilitar una red, revisa autenticación, autorización y datos de la tarjeta y los mensajes.

## Stack y modelos

- **Stack:** Shell
- **Etiquetas:** `agentes` `interoperabilidad` `protocolo` `Python`
- **Modo de instalación sugerido:** 📖 **Referencia** — léelo o clónalo; no lo instales de entrada

## Enlaces

- 🐙 GitHub: [a2aproject/A2A](https://github.com/a2aproject/A2A)
- 🌐 Web: <https://a2a-protocol.org/>

## Fuentes y alcance de revisión

Acceso revisado el 2026-12-29. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/a2aproject/A2A/blob/main/README.md)
- [Fuente 2](https://github.com/a2aproject/A2A/releases/tag/v1.0.1)
- [Fuente 3](https://github.com/a2aproject/a2a-samples/tree/81e5f1bec7f6e47ff3e48ad4c3d405479337e002/samples/python/agents/helloworld)
- [Fuente 4](https://github.com/a2aproject/a2a-python/releases/tag/v1.4.1)
- [Fuente 5](https://a2a-protocol.org/latest/specification/)
- [Fuente 6](https://github.com/a2aproject/a2a-python/security/advisories)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
