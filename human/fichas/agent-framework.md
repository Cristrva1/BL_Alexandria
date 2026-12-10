[🏠 Inicio](../README.md) › [🕸️ Construir agentes y coordinar equipos de IA](../categorias/03-frameworks-orquestaci-n-de-agentes.md) › Frameworks en TypeScript y multi-lenguaje

# 🟦 Microsoft Agent Framework

> Framework de Microsoft para agentes y workflows multiagente en Python y .NET, sucesor de AutoGen y Semantic Kernel.

## Cuándo elegir esta ficha

Microsoft reabrió el repositorio el 30 de noviembre de 2026. Su aviso de seguridad identifica dos versiones comprometidas del metapaquete Python (1.26.1 y 1.26.2) y recomienda fijar 1.26.0. Los paquetes .NET quedaron fuera del incidente.

Revisión documental del 2026-12-10. [Fuente 1](https://github.com/microsoft/agent-framework/blob/main/README.md) · [Fuente 2](https://github.com/microsoft/agent-framework) · [Fuente 3](https://learn.microsoft.com/en-us/agent-framework/overview/) · [Fuente 4](https://devblogs.microsoft.com/agent-framework/microsoft-agent-framework-repository-update/) · [Fuente 5](https://pypi.org/project/agent-framework/1.26.0/)

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 14.7k | MIT | Python | 2026-11-10 |

**Ejecución** 🔀 híbrido · **Rol** 🧩 motor/runtime · **Setup** 🟡 medio

**Nivel:** 2 Intermedio — preparación media

**Puntuación de calidad** 66/100 · métricas del 2026-11-16 · [cómo se calcula](../calidad.md)

## ¿Qué es?

Framework open source (MIT) de Microsoft para construir, orquestar y desplegar agentes y workflows multiagente. Lo presentan como sucesor de AutoGen y Semantic Kernel, con guías oficiales de migración desde ambos. Tiene SDK de Python, implementaciones en.NET y un SDK de Go en otro repositorio.

## ¿Qué hace?

Ofrece agentes con varios proveedores de LLM, un sistema de middleware para el procesamiento de peticiones y respuestas, y workflows basados en grafos (secuenciales, concurrentes, con checkpoints y human-in-the-loop). También incluye agentes declarativos en YAML y 'Agent Skills' construidas a partir de varias fuentes. Trae una DevUI para probar y depurar y paquetes experimentales en 'AF Labs' (benchmarks, aprendizaje por refuerzo). Además permite desplegar agentes alojados en Microsoft Foundry.

## ¿Cómo lo hace?

Paquetes `agent-framework` en PyPI (Python) y `Microsoft.Agents.AI` en NuGet (.NET), con una API coherente entre los dos lenguajes. Trae instrumentación OpenTelemetry integrada para trazas distribuidas. Funciona con Azure OpenAI, OpenAI y otros proveedores; parte de las funciones (Foundry Hosted Agents) dependen de servicios de Azure. La documentación está en Microsoft Learn.

## ¿Con qué otros repos se combina?

| Repo | Para qué juntarlos | Orden de instalación y cuidados |
|---|---|---|
| [langfuse](langfuse.md) | Trazas de agentes y workflows a través de OpenTelemetry (integración oficial de Langfuse para Microsoft Agent Framework). | Langfuse primero; configura el exportador OTLP antes de crear los agentes. |
| [CopilotKit](copilotkit.md) | Interfaz React/Next.js para agentes de Agent Framework (integración documentada por CopilotKit). | Expón el agente desde el backend de Agent Framework y conecta CopilotKit en el frontend. |
| [ag2](ag2.md) | Útil si migras desde AutoGen 0.2/AG2: hay una guía oficial de migración desde AutoGen. (combinación por arquitectura: no se integran entre sí, se usan como origen y destino de una migración). | Mantén AG2 solo mientras portas los agentes a Agent Framework con la guía de Microsoft. |
| [Ollama](ollama.md) | Modelos locales para desarrollo mediante un endpoint compatible con OpenAI. (combinación por arquitectura) | Arranca Ollama y apunta el cliente compatible con OpenAI a su URL local. |
| [AI Agents for Beginners](ai-agents-for-beginners.md) | Combinación recíproca: AI Agents for Beginners lo enlaza como «Framework usado en todos los ejemplos de código del curso». | Orden indicado desde AI Agents for Beginners: Sigue la lección de configuración del curso; instala agent-framework en Python. |

**Notas:** Sin alternativas declaradas en el catálogo; frameworks comparables: langgraph, crewai, openai-agents-python. Hallazgo: AutoGen (microsoft/autogen) no está en el catálogo; Agent Framework es su sucesor oficial.

Estado en GitHub: activo · último push 2026-11-15 · última versión publicada python-1.26.0 (2026-11-13) · licencia declarada MIT (consultado el 2026-11-15).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-11-15); no se instaló ni ejecutó. Fuentes: [1](https://github.com/microsoft/agent-framework/blob/main/README.md) · [2](https://learn.microsoft.com/en-us/agent-framework/migration-guide/from-autogen) · [3](https://learn.microsoft.com/en-us/agent-framework/migration-guide/from-semantic-kernel) · [4](https://docs.langfuse.com/integrations/frameworks/microsoft-agent-framework) · [5](https://docs.copilotkit.ai/microsoft-agent-framework)</sub>

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | Depende de la ruta elegida. Admite Ollama y otros proveedores; Foundry y despliegues gestionados pueden generar gasto |
| Claude Code | Dentro del agente: skills o instrucciones |
| Codex | Dentro del agente: skills o instrucciones |
| Antigravity | Dentro del agente: skills o instrucciones |
| Modelos locales | Modelos locales documentados. La skill de construcción usa el agente; el runtime tiene autenticación y costes propios; módulos Lab son experimentales |
| Coste | El coste depende del proveedor o la ruta. Admite Ollama y otros proveedores; Foundry y despliegues gestionados pueden generar gasto |
| Equipo | Preparación según la ruta elegida. Python o .NET; proveedor configurado |

La skill de construcción usa el agente; el runtime tiene autenticación y costes propios; módulos Lab son experimentales

## Cómo empezar

Requiere preparación técnica. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- Python o .NET
- proveedor configurado

1. Elige el inicio rápido de Python o de .NET en Microsoft Learn.
2. Para Python, crea un entorno virtual y usa el comando de abajo con la versión fijada por Microsoft. Para .NET, sigue las instrucciones de NuGet del inicio rápido.
3. Configura el proveedor que usará tu ejemplo y comprueba su coste antes de ejecutarlo.

**Entrada documentada (bash):**

```
python -m pip install agent-framework==1.26.0
```

Microsoft recomienda fijar la versión 1.26.0 del metapaquete Python tras la retirada de las versiones 1.26.1 y 1.26.2. Alexandría verificó la documentación y la disponibilidad del paquete en PyPI el 10 de diciembre de 2026. La instalación queda por probar en el entorno elegido.

[Instrucciones originales de instalación](https://devblogs.microsoft.com/agent-framework/microsoft-agent-framework-repository-update/)

[Abrir la web o descarga indicada por el autor](https://learn.microsoft.com/en-us/agent-framework/overview/)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar Microsoft Agent Framework para mi objetivo y necesito pasos guiados. Lee https://devblogs.microsoft.com/agent-framework/microsoft-agent-framework-repository-update/. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Prueba un agente y después un workflow con dos pasos y un punto de control.

**Qué comprobar:** Puedes seguir las transiciones y recuperar el estado.

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Migrar una prueba de Semantic Kernel
- Coordinar especialistas con un flujo explícito

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| Tu objetivo encaja con estos ejemplos: Migrar una prueba de Semantic Kernel; Coordinar especialistas con un flujo explícito | Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo |

**Limitaciones:** La skill de construcción usa el agente; el runtime tiene autenticación y costes propios; módulos Lab son experimentales

## Stack y modelos

- **Stack:** Python o .NET; proveedor configurado
- **Etiquetas:** `agents` `python`
- **Modo de instalación sugerido:** 📖 **Referencia** — léelo o clónalo; no lo instales de entrada

## Enlaces

- 🐙 GitHub: [microsoft/agent-framework](https://github.com/microsoft/agent-framework)
- 🌐 Web: <https://aka.ms/agent-framework>

## Fuentes y alcance de revisión

Acceso revisado el 2026-11-15. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/microsoft/agent-framework/blob/main/README.md)
- [Fuente 2](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/?pivots=programming-language-python)
- [Fuente 3](https://github.com/vercel-labs/skills/blob/main/docs/agents.md)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
