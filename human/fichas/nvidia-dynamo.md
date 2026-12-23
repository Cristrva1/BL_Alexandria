[🏠 Inicio](../README.md) › [🧬 Operar, evaluar y medir modelos de IA](../categorias/23-operacion-evaluacion-modelos.md) › Serving y gateways de LLM

# ⚙️ NVIDIA Dynamo

> Coordina servidores de inferencia como vLLM y SGLang para repartir solicitudes y reutilizar memoria entre equipos con GPU.

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 8.8k | Apache-2.0 | Rust | 2026-12-23 |

**Ejecución** 🏠 local · **Rol** ⚙️ plataforma · **Setup** 🔴 pesado

**Nivel:** 3 Avanzado — preparación pesada; necesita GPU

**Puntuación de calidad** 71/100 · métricas del 2026-12-23 · [cómo se calcula](../calidad.md)

## ¿Qué es?

Una capa de orquestación de inferencia distribuida que se instala por encima de los motores de modelos.

## ¿Qué hace?

Expone un punto de acceso HTTP para varios procesos de inferencia y puede repartir solicitudes y ajustar capacidad.

## ¿Cómo lo hace?

Dirige solicitudes según el motor y el estado de su caché. En Kubernetes, un contenedor auxiliar permite integrar motores con su imagen propia.

## ¿Con qué otros repos se combina?

| Repo | Para qué juntarlos | Orden de instalación y cuidados |
|---|---|---|
| [vLLM](vllm.md) | Usa vLLM como el motor de inferencia de la primera prueba. | — |
| [SGLang](sglang.md) | Dedica una prueba aparte a SGLang si tu modelo ya funciona en ese motor. | — |
| [TensorRT-LLM](tensorrt-llm.md) | Comprueba la matriz de compatibilidad antes de preparar recetas que usan TensorRT-LLM. | — |

Estado en GitHub: activo · último push 2026-12-23 · última versión publicada v1.8.0 (2026-12-18) · licencia declarada NOASSERTION (consultado el 2026-12-23).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-12-23); no se instaló ni ejecutó. Fuentes: [1](https://github.com/ai-dynamo/dynamo/blob/main/README.md) · [2](https://github.com/ai-dynamo/dynamo/blob/v1.8.0/README.md) · [3](https://github.com/ai-dynamo/dynamo/blob/v1.8.0/LICENSE) · [4](https://github.com/ai-dynamo/dynamo/blob/v1.8.0/pyproject.toml) · [5](https://docs.nvidia.com/dynamo/v1.8.0/cli/getting-started/quickstart) · [6](https://docs.nvidia.com/dynamo/v1.8.0/cli/installation/install-dynamo) · [7](https://docs.nvidia.com/dynamo/v1.8.0/kubernetes/model-deployment/deploy-with-a-sidecar-engine) · [8](https://github.com/ai-dynamo/dynamo/actions/runs/51141013425) · [9](https://cveawg.mitre.org/api/cve/CVE-2026-67467) · [10](https://docs.nvidia.com/dynamo/latest/reference/releases/v1-8-0)</sub>

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | Sin clave propia de API de IA en la ruta básica. El ejemplo expone una API HTTP en tu equipo. No necesita una clave de OpenAI ni una API de inferencia de pago. |
| Claude Code | Integración no documentada |
| Codex | Integración no documentada |
| Antigravity | Integración no documentada |
| Modelos locales | Modelos locales documentados. La GPU del equipo procesa el modelo público del inicio rápido una vez descargados sus pesos. Un modelo restringido puede pedir un token y condiciones diferentes. |
| Coste | Sin pago a un modelo en la ruta básica. El código principal está bajo Apache-2.0; consulta las notas de licencia de datos de prueba. La prueba con equipo propio y Qwen público no exige contratar un servicio. GPU alquilada, electricidad y operación se pagan aparte si aplican. |
| Equipo | GPU o infraestructura especializada. Linux, GPU y controlador según la matriz de compatibilidad, Docker Engine con NVIDIA Container Toolkit y espacio para la imagen y los pesos. |

El repositorio incluye instrucciones para que Claude Code y Codex ayuden a configurar Dynamo. El servicio ejecuta el modelo del motor elegido y funciona sin suscripciones de esos agentes o de Antigravity.

## Cómo empezar

Requiere preparación técnica. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- Un entorno de instalación o servidor y las dependencias indicadas por el README.

1. Comprueba la tabla de compatibilidad de Dynamo 1.8.0. Para el ejemplo usa un Linux aislado, una GPU NVIDIA compatible, controlador admitido, Docker Engine y NVIDIA Container Toolkit.
2. Abre Quick Start en el README de v1.8.0 y elige la opción vLLM. Usa la imagen oficial etiquetada como 1.8.0 en un equipo de prueba sin acceso desde redes externas. La receta usa la red del host.
3. Dentro del contenedor inicia los dos procesos que indica la guía: la entrada HTTP y el motor vLLM con el modelo público Qwen/Qwen3-0.6B. Ambos se encuentran con el modo file, apropiado para una prueba de un solo equipo.
4. Envía la solicitud de prueba a localhost del README. Confirma que el servidor devuelve JSON con una respuesta. Cierra los procesos y el contenedor al terminar.

Comando de entrada seleccionado y presente en la fuente revisada; consulta la instalación completa y sus requisitos. No se ha ejecutado este proyecto.

[Instrucciones originales de instalación](https://github.com/ai-dynamo/dynamo/blob/main/README.md)

[Abrir la web o descarga indicada por el autor](https://docs.nvidia.com/dynamo/v1.8.0/cli/getting-started/quickstart)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar NVIDIA Dynamo para mi objetivo y necesito pasos guiados. Lee https://github.com/ai-dynamo/dynamo/blob/main/README.md. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Usa el inicio rápido v1.8.0 con una GPU compatible y envía la petición local del README..

**Qué comprobar:** El JSON de respuesta contiene una salida generada por el modelo Qwen registrado..

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Servir un modelo Qwen pequeño en una GPU propia desde una aplicación que usa una API compatible con OpenAI.
- Probar el contenedor auxiliar para un motor vLLM ya conocido antes de preparar un clúster compartido.

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| Tu objetivo encaja con estos ejemplos: Servir un modelo Qwen pequeño en una GPU propia desde una aplicación que usa una API compatible con OpenAI.; Probar el contenedor auxiliar para un motor vLLM ya conocido antes de preparar un clúster compartido. | no quieres mantener un servidor, sus copias de seguridad y sus actualizaciones |

**Limitaciones:** Revisar la versión, la licencia y los requisitos del README. La revisión es documental y no acredita una instalación ejecutada. Utiliza la versión revisada y coteja los avisos del proveedor antes de reutilizar un despliegue antiguo. CVE-2026-67467 afecta a versiones de Linux hasta 1.5.9. Mantén el puerto en una red aislada durante la prueba.

## Stack y modelos

- **Stack:** Rust, Cargo.toml, pyproject.toml
- **Etiquetas:** `GPU` `inferencia` `Kubernetes` `vLLM` `SGLang` `TensorRT-LLM`
- **Modo de instalación sugerido:** ⏳ **Diferir** — pesado: solo si llega a finalista

## Enlaces

- 🐙 GitHub: [ai-dynamo/dynamo](https://github.com/ai-dynamo/dynamo)
- 🌐 Web: <https://docs.nvidia.com/dynamo/latest>

## Fuentes y alcance de revisión

Acceso revisado el 2026-12-23. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/ai-dynamo/dynamo/blob/main/README.md)
- [Fuente 2](https://github.com/ai-dynamo/dynamo/blob/v1.8.0/README.md)
- [Fuente 3](https://github.com/ai-dynamo/dynamo/blob/v1.8.0/LICENSE)
- [Fuente 4](https://github.com/ai-dynamo/dynamo/blob/v1.8.0/pyproject.toml)
- [Fuente 5](https://docs.nvidia.com/dynamo/v1.8.0/cli/getting-started/quickstart)
- [Fuente 6](https://docs.nvidia.com/dynamo/v1.8.0/cli/installation/install-dynamo)
- [Fuente 7](https://docs.nvidia.com/dynamo/v1.8.0/kubernetes/model-deployment/deploy-with-a-sidecar-engine)
- [Fuente 8](https://github.com/ai-dynamo/dynamo/actions/runs/51141013425)
- [Fuente 9](https://cveawg.mitre.org/api/cve/CVE-2026-67467)
- [Fuente 10](https://docs.nvidia.com/dynamo/latest/reference/releases/v1-8-0)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
