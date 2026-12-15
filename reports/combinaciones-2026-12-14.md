# Revisión de combinaciones del 14 de diciembre de 2026

Se revisaron 13 fichas que cubren 12 parejas. AirLLM y PEFT tienen una entrada por sentido. La revisión contrasta código y documentación de los proyectos. Los pasos de comprobación son propuestas para quien elija la herramienta. No se instalaron productos ni se ejecutaron integraciones.

### Fluxer con Coolify

Fluxer permite alojar una instancia en un contenedor. Coolify despliega imágenes Docker. El punto común es la imagen y la propuesta requiere adaptar su configuración. Compara los volúmenes, las variables y los puertos de la guía de Fluxer con la configuración de Coolify. Antes de usar datos reales, comprueba que una instancia de prueba conserva los datos al reiniciarla.

[Opciones de alojamiento de Fluxer](https://github.com/fluxerapp/fluxer/blob/main/README.md#self-hosting) · [Despliegue de imágenes en Coolify](https://coolify.io/docs/applications/deployments/docker-image)

### AG2 y Langfuse según la versión

AG2 permite trazar llamadas al modelo y a herramientas mediante OpenTelemetry. La guía de Langfuse con OpenInference cubre AG2 0.14 y excluye la API 1.0. Identifica la versión. Para AG2 1.0 consulta TelemetryMiddleware y configura la exportación de trazas a Langfuse. Comprueba una llamada ficticia antes de registrar conversaciones.

[Telemetría de AG2](https://docs.ag2.ai/docs/user-guide/telemetry/agent/) · [Límite de la guía de Langfuse](https://langfuse.com/integrations/frameworks/ag2)

### Mastra con un modelo local de Ollama

Mastra documenta una pasarela personalizada que utiliza la interfaz compatible con OpenAI de Ollama. Esta ruta permite elegir un modelo alojado en el equipo. Comprueba que Ollama sirve el modelo elegido. Configura la pasarela de Mastra con la dirección local y el nombre del modelo, y confirma en el servidor que recibió una petición de prueba.

[Ejemplo de pasarela de Mastra](https://mastra.ai/blog/introducing-private-model-gateways) · [Alcance de la API de Ollama](https://docs.ollama.com/api/openai-compatibility)

### RAGFlow 1.1.0 y Langfuse

RAGFlow 1.1.0 documenta una integración con Langfuse para rastrear las solicitudes de chat y la generación del modelo. El alcance descrito se limita al chat. Usa un proyecto de prueba de Langfuse y configura el seguimiento en RAGFlow. Envía una pregunta ficticia y revisa la traza y el consumo de tokens. Las trazas pueden incluir mensajes e identificadores.

[Seguimiento de chat en RAGFlow 1.1.0](https://ragflow.io/docs/v1.1.0/tracing)

### AirLLM con PEFT en el ejemplo QLoRA

El ejemplo training/qlora.py de AirLLM usa PEFT para crear o cargar adaptadores LoRA. El entrenamiento por capas de AirLLM emplea su propio mecanismo de guardado. Elige el ejemplo QLoRA si necesitas trabajar con PEFT. Revisa las versiones de sus dependencias y el formato de los adaptadores antes de intentar reutilizar pesos.

[Ejemplo QLoRA de AirLLM](https://github.com/lyogavin/airllm/blob/main/training/qlora.py#L347-L370) · [Entrenamiento por capas de AirLLM](https://github.com/lyogavin/airllm/blob/main/air_llm/airllm/airllm_lora.py#L370-L378) · [Configuración de adaptadores en PEFT](https://github.com/huggingface/peft/blob/main/README.md#quickstart)

### PEFT con el ejemplo de AirLLM

El ejemplo QLoRA de AirLLM muestra cómo aplicar un adaptador de PEFT a un modelo base. El uso de PEFT se acredita en ese ejemplo concreto. Revisa LoraConfig y get_peft_model en training/qlora.py. Si partes de un adaptador guardado por AirLLMLoRA, verifica su formato por separado antes de cargarlo.

[Ejemplo QLoRA de AirLLM](https://github.com/lyogavin/airllm/blob/main/training/qlora.py#L347-L370) · [Entrenamiento por capas de AirLLM](https://github.com/lyogavin/airllm/blob/main/air_llm/airllm/airllm_lora.py#L370-L378) · [Configuración de adaptadores en PEFT](https://github.com/huggingface/peft/blob/main/README.md#quickstart)

### llamafile con Open WebUI

La guía de llamafile describe un servidor con chat compatible con OpenAI. Open WebUI permite añadir proveedores con esa interfaz. La propuesta depende de las rutas que exponga el ejecutable elegido. Comprueba que tu compilación responde en /v1/chat/completions. Registra la URL base accesible desde Open WebUI y prueba una conversación con el modelo seleccionado.

[API de llamafile](https://docs.mozilla.ai/llamafile/using-llamafile/api) · [Cambios de la serie 0.10](https://docs.mozilla.ai/llamafile) · [Proveedores compatibles en Open WebUI](https://docs.openwebui.com/getting-started/quick-start/connect-a-provider/starting-with-openai-compatible/)

### Impeccable y el validador DESIGN.md de Google

El comando document de Impeccable genera un archivo DESIGN.md. El validador de Google permite detectar diferencias entre el archivo resultante y su especificación. Genera el documento y ejecuta el validador sobre una copia. Revisa las referencias a tokens y las advertencias de estructura y contraste antes de adoptar el archivo.

[Comandos de Impeccable](https://github.com/pbakaus/impeccable/blob/main/README.md#L62) · [Validador de Google](https://github.com/google-labs-code/design.md/blob/main/README.md#lint)

### PDFMathTranslate y Ollama

El código de pdf2zh incluye OllamaTranslator y permite elegir el servidor y el modelo para traducir texto. La ubicación de ese servidor determina dónde se procesa la traducción. Confirma que tu versión ofrece el servicio ollama y elige un modelo multilingüe. Prueba una página ficticia y revisa los destinos de todas las etapas antes de tratar documentos privados.

[Selector de traducción](https://github.com/PDFMathTranslate/PDFMathTranslate/blob/main/pdf2zh/converter.py#L159-L177) · [Adaptador para Ollama](https://github.com/PDFMathTranslate/PDFMathTranslate/blob/main/pdf2zh/translator.py#L286-L320)

### Financial Services y Claude Code

Anthropic documenta cómo añadir su catálogo financiero a Claude Code y enumera complementos concretos, entre ellos financial-analysis. El alcance se limita a los complementos indicados para ese cliente. Revisa los permisos y los conectores de un único complemento compatible con Claude Code. Usa un ejercicio ficticio y contrasta sus cálculos con resultados conocidos.

[Instrucciones para Claude Code de Anthropic](https://github.com/anthropics/financial-services/blob/main/README.md#claude-code)

### FreeToken y Codex

FreeToken implementa para Codex un subconjunto sin estado de la API Responses. El servidor ignora las opciones de almacenamiento, continuación por identificador y ejecución en segundo plano. Comprueba que tu cliente admite un proveedor personalizado con Responses. Prueba una petición ficticia y un segundo turno con el contexto completo, sin depender de respuestas guardadas.

[Límites del servidor de FreeToken](https://github.com/FlashML-org/FreeToken/blob/main/python/freetoken/server/responses_api.py#L1-L15) · [Protocolo del cliente Codex](https://github.com/openai/codex/blob/main/codex-rs/model-provider-info/src/lib.rs#L115-L138) · [Configuración y restricciones del cliente](https://developers.openai.com/codex/config-reference/)

### AgentScope y Langfuse mediante OpenTelemetry

TracingMiddleware de AgentScope produce trazas de respuestas, modelos y herramientas mediante OpenTelemetry. Langfuse puede recibirlas a través de OTLP si se configura un exportador compatible. Revisa la versión de AgentScope, configura el proveedor de trazas y el exportador hacia el proyecto de Langfuse, y activa el middleware. Comprueba una interacción ficticia y revisa qué datos se registraron.

[Middleware de AgentScope](https://github.com/agentscope-ai/agentscope/blob/main/src/agentscope/middleware/_tracing/_trace.py#L120-L136) · [Recepción de trazas en Langfuse](https://langfuse.com/integrations/native/opentelemetry)

### SiYuan y Claude Code mediante una exportación

SiYuan permite exportar una nota como Markdown y Claude Code puede leer archivos del proyecto. Es un intercambio manual de una copia, sin sincronización automática ni dependencia de un conector MCP. Exporta una nota ficticia, revisa el texto y guarda una copia en una carpeta aislada. Pide a Claude Code que la resuma y contrasta el resultado con la copia. Mantén el token de SiYuan fuera del proyecto.

[Exportación de SiYuan](https://github.com/siyuan-note/siyuan/blob/master/docs/API.md#export-markdown) · [Lectura de archivos de Claude Code](https://code.claude.com/docs/en/how-claude-code-works)
