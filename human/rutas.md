[Inicio](README.md) · [Cómo elegir](elegir.md) · [Acceso y costes](acceso.md)

# ¿Qué quieres conseguir?

Empieza por un resultado. Los repos de entrada son opciones para comparar, no una lista que debas instalar completa.

## Programar con un agente

Elegir una herramienta de desarrollo y mejorar su flujo sin construir un agente desde cero.

**Resultado buscado:** Una tarea de código pequeña y revisable

**Prepara:** Un proyecto de prueba y una tarea concreta

**Decide primero:** ¿Necesitas un agente de terminal o una aplicación con interfaz?

| Punto de partida | Qué hace | Acceso básico |
|---|---|---|
| [Codex CLI](fichas/codex.md) | Agente de código ligero de OpenAI para la terminal, escrito en Rust y open source. | API de IA opcional |
| [Claude Code](fichas/claude-code.md) | Agente de código de Anthropic que trabaja en tu terminal, IDE o la web y entiende todo tu repositorio. | API de IA opcional |
| [OpenCode](fichas/opencode.md) | Agente de código open source para la terminal, compatible con más de 75 proveedores y modelos locales. | API de IA opcional |

[Ver la ruta en el explorador](../docs/index.html#/rutas?goal=programar)

## Automatizar tareas y conectar apps

Diseñar flujos con disparadores, acciones y seguimiento.

**Resultado buscado:** Un flujo con disparador, acción y registro del resultado

**Prepara:** Dos aplicaciones y datos de prueba

**Decide primero:** ¿Quieres conectar aplicaciones o construir una herramienta interna?

| Punto de partida | Qué hace | Acceso básico |
|---|---|---|
| [activepieces](fichas/activepieces.md) | Plataforma open-source de automatización con IA, alternativa extensible a Zapier que conecta apps mediante flujos low-code y "pieces" reutilizables. | API de IA opcional |
| [Windmill](fichas/windmill.md) | Plataforma code-first de workflows, scripts y apps internas, auto-hospedable y muy rápida. | API de IA opcional |
| [Node-RED](fichas/node-red.md) | Editor visual de flujos por eventos para IoT, APIs y automatizaciones ligeras en Node.js. | Sin clave propia de API de IA en la ruta básica |

[Ver la ruta en el explorador](../docs/index.html#/rutas?goal=automatizar)

## Atender clientes por WhatsApp

Conectar el canal, decidir el flujo y pasar a una persona cuando haga falta.

**Resultado buscado:** Un canal que recibe mensajes y permite traspasarlos a una persona

**Prepara:** Un número de prueba y una decisión sobre conexión oficial o pasarela

**Decide primero:** ¿Necesitas solo el canal o también bandeja y automatizaciones?

| Punto de partida | Qué hace | Acceso básico |
|---|---|---|
| [evolution-api](fichas/evolution-api.md) | API REST para automatizar WhatsApp y otros canales desde tus aplicaciones, con multi-instancia y webhooks. | API de IA opcional |
| [WAHA](fichas/waha.md) | API REST de WhatsApp en un contenedor Docker, con varios motores y panel web. | Sin clave propia de API de IA en la ruta básica |
| [chatwoot](fichas/chatwoot.md) | Plataforma open-source de soporte al cliente que unifica conversaciones de múltiples canales (WhatsApp, web, email, redes) en una sola bandeja de entrada. | API de IA opcional |

[Ver la ruta en el explorador](../docs/index.html#/rutas?goal=whatsapp)

## Preguntar a documentos

Extraer el contenido y elegir una solución de búsqueda o RAG.

**Resultado buscado:** Respuestas a preguntas con referencias a tus documentos

**Prepara:** Un PDF pequeño y tres preguntas cuya respuesta conozcas

**Decide primero:** ¿Quieres una aplicación lista o montar tu propio flujo RAG?

| Punto de partida | Qué hace | Acceso básico |
|---|---|---|
| [Docling](fichas/docling.md) | Librería de IBM que convierte PDF, DOCX, PPTX e imágenes en Markdown o JSON listos para IA. | API de IA opcional |
| [AnythingLLM](fichas/anything-llm.md) | App para chatear con tus documentos y usar agentes con modelos locales o en la nube, en escritorio o Docker. | API de IA opcional |
| [RAGFlow](fichas/ragflow.md) | Motor de RAG con comprensión profunda de documentos, citas y agentes, auto-hospedable. | Depende de la ruta elegida |

[Ver la ruta en el explorador](../docs/index.html#/rutas?goal=documentos)

## Investigar un tema con fuentes

Combinar búsqueda y síntesis con trazabilidad de las fuentes.

**Resultado buscado:** Un informe que permita volver a las fuentes

**Prepara:** Una pregunta acotada y criterios para aceptar una fuente

**Decide primero:** ¿Investigarás la web o solo tus documentos?

| Punto de partida | Qué hace | Acceso básico |
|---|---|---|
| [local-deep-research](fichas/local-deep-research.md) | Agente de investigación que combina buscadores, documentos y modelos locales o remotos para elaborar informes con fuentes. | API de IA opcional |
| [gpt-researcher](fichas/gpt-researcher.md) | Agente autónomo que investiga en línea y consolida reportes citados y estructurados. | API de IA opcional |
| [deer-flow](fichas/deer-flow.md) | Super-agente open-source que orquesta sub-agentes, memoria y sandboxes con skills extensibles. | Depende de la ruta elegida |

[Ver la ruta en el explorador](../docs/index.html#/rutas?goal=investigar)

## Usar IA con modelos locales

Elegir un motor, un modelo y una interfaz que funcionen con tu equipo.

**Resultado buscado:** Una ruta que ejecuta el modelo en tu equipo

**Prepara:** RAM y GPU disponibles, espacio para pesos y un modelo compatible

**Decide primero:** ¿Buscas un motor, un chat o un espacio con documentos?

| Punto de partida | Qué hace | Acceso básico |
|---|---|---|
| [Ollama](fichas/ollama.md) | Motor para descargar y correr LLM abiertos en tu equipo, con API compatible con OpenAI. | API de IA opcional |
| [Jan](fichas/jan.md) | Aplicación de escritorio para conversar con modelos locales y configurar proveedores remotos desde una misma interfaz. | API de IA opcional |
| [Open WebUI](fichas/open-webui.md) | Interfaz tipo ChatGPT auto-hospedada para Ollama y APIs compatibles con OpenAI, con RAG, voz y herramientas. | API de IA opcional |

[Ver la ruta en el explorador](../docs/index.html#/rutas?goal=local)

## Crear una web o aplicación

Elegir componentes y añadir IA solo si el producto la necesita.

**Resultado buscado:** Una primera pantalla que resuelve una tarea concreta

**Prepara:** Un boceto, textos y la función principal de la página

**Decide primero:** ¿Necesitas una página estática, una aplicación o un chat con IA?

[Elige una combinación para tu tipo de web](elegir-web.md).

| Punto de partida | Qué hace | Acceso básico |
|---|---|---|
| [ui](fichas/ui.md) | Colección de componentes copy-paste para React/Tailwind (shadcn/ui) que vives dentro de tu repo en lugar de instalar como dependencia cerrada. | Sin clave propia de API de IA en la ruta básica |
| [tailwindcss](fichas/tailwindcss.md) | Framework CSS utility-first para construir interfaces rápido y consistente aplicando clases atómicas directamente en el marcado. | Sin clave propia de API de IA en la ruta básica |
| [assistant-ui](fichas/assistant-ui.md) | Librería React y TypeScript para interfaces de chat con IA de calidad producción. | Depende de la ruta elegida |

[Ver la ruta en el explorador](../docs/index.html#/rutas?goal=web)

## Crear o editar videos

Elegir entre editar material, programar escenas o generar clips.

**Resultado buscado:** Un clip exportado que puedas reproducir y revisar

**Prepara:** Un clip o guion corto y recursos con permiso de uso

**Decide primero:** ¿Vas a cortar material, programar escenas o generar imágenes?

| Punto de partida | Qué hace | Acceso básico |
|---|---|---|
| [remotion](fichas/remotion.md) | Framework de React para crear videos por código y renderizar composiciones con contenido y tiempos definidos. | API de IA opcional |
| [MoviePy](fichas/moviepy.md) | Librería Python para editar video por código: cortes, concatenaciones, títulos, composición por capas y efectos. | Sin clave propia de API de IA en la ruta básica |
| [FFmpeg](fichas/ffmpeg.md) | Conjunto de librerías y CLI para convertir, cortar, filtrar y transmitir audio y video en casi cualquier formato. | Sin clave propia de API de IA en la ruta básica |

[Ver la ruta en el explorador](../docs/index.html#/rutas?goal=video)

## Transcribir audio a texto

Obtener texto o subtítulos a partir de una grabación.

**Resultado buscado:** Texto o subtítulos que correspondan con la grabación

**Prepara:** Un minuto de audio claro con permiso de uso

**Decide primero:** ¿Necesitas texto, tiempos por palabra o distinguir hablantes?

| Punto de partida | Qué hace | Acceso básico |
|---|---|---|
| [whisper.cpp](fichas/whisper-cpp.md) | Port de Whisper de OpenAI en C/C++ para transcribir audio rápido en CPU, Mac y móviles. | Sin clave propia de API de IA en la ruta básica |
| [faster-whisper](fichas/faster-whisper.md) | Runtime de transcripción que ejecuta Whisper con CTranslate2 y opciones de CPU, GPU y cuantización. | Sin clave propia de API de IA en la ruta básica |
| [whisperX](fichas/whisperx.md) | Pipeline de transcripción que añade alineación temporal de palabras y funciones de separación de hablantes. | Sin clave propia de API de IA en la ruta básica |

[Ver la ruta en el explorador](../docs/index.html#/rutas?goal=voz)

## Crear voz a partir de texto

Convertir un guion en narración con una ruta local o un servicio.

**Resultado buscado:** Una narración de prueba en una voz e idioma compatibles

**Prepara:** Un párrafo breve y una voz autorizada

**Decide primero:** ¿Quieres voces disponibles, clonación o una interfaz visual?

| Punto de partida | Qué hace | Acceso básico |
|---|---|---|
| [Kokoro](fichas/kokoro.md) | Modelo y biblioteca de texto a voz para generar narración localmente con distintas voces e idiomas compatibles. | Sin clave propia de API de IA en la ruta básica |
| [edge-tts](fichas/edge-tts.md) | Biblioteca y CLI de Python para sintetizar voz con el servicio en línea usado por Microsoft Edge. | Sin clave propia de API de IA en la ruta básica |

[Ver la ruta en el explorador](../docs/index.html#/rutas?goal=narrar)

## Generar o mejorar imágenes

Elegir una interfaz y revisar modelos, pesos y requisitos de GPU.

**Resultado buscado:** Una imagen generada o una mejora que puedas comparar

**Prepara:** Una imagen propia o un prompt, y los requisitos del modelo

**Decide primero:** ¿Necesitas crear, editar, quitar fondo o aumentar resolución?

| Punto de partida | Qué hace | Acceso básico |
|---|---|---|
| [ComfyUI](fichas/comfyui.md) | Motor local para crear pipelines de generación de imagen y video con IA mediante un grafo de nodos. | API de IA opcional |
| [rembg](fichas/rembg.md) | Herramienta para quitar el fondo de imágenes en local, por CLI, librería o servidor. | API de IA opcional |

[Ver la ruta en el explorador](../docs/index.html#/rutas?goal=imagenes)

## Crear una presentación

Decidir si necesitas PowerPoint editable o diapositivas web.

**Resultado buscado:** Diapositivas que puedas abrir en el formato que necesitas

**Prepara:** Un esquema breve y una decisión sobre el formato de entrega

**Decide primero:** ¿Necesitas PowerPoint editable, PDF o diapositivas web?

| Punto de partida | Qué hace | Acceso básico |
|---|---|---|
| [ppt-master](fichas/ppt-master.md) | Herramientas e instrucciones para que un agente cree presentaciones PowerPoint editables a partir de documentos. | API de IA opcional |
| [Presenton](fichas/presenton.md) | Generador de presentaciones con IA, open source y con API, alternativa a Gamma o Beautiful.ai. | API de IA opcional |
| [Slidev](fichas/slidev.md) | Presentaciones para desarrolladores escritas en Markdown, con código en vivo y componentes Vue. | Sin clave propia de API de IA en la ruta básica |

[Ver la ruta en el explorador](../docs/index.html#/rutas?goal=presentaciones)

## Dibujar un diagrama

Explicar una idea con un dibujo, un esquema o un diagrama por código.

**Resultado buscado:** Un esquema que otra persona pueda interpretar

**Prepara:** Un proceso o idea con pocas relaciones

**Decide primero:** ¿Prefieres dibujar libremente o mantener el diagrama como texto?

| Punto de partida | Qué hace | Acceso básico |
|---|---|---|
| [Excalidraw](fichas/excalidraw.md) | Pizarra virtual open source para diagramas con estilo dibujado a mano, colaborativa. | Sin clave propia de API de IA en la ruta básica |
| [Mermaid](fichas/mermaid.md) | Genera diagramas de flujo, secuencia, Gantt y más a partir de texto similar a Markdown. | Sin clave propia de API de IA en la ruta básica |
| [tldraw](fichas/tldraw.md) | SDK para construir apps de lienzo infinito en React, como pizarras y herramientas de diagramas. | Sin clave propia de API de IA en la ruta básica |

[Ver la ruta en el explorador](../docs/index.html#/rutas?goal=diagramas)

## Explorar datos y crear dashboards

Elegir una herramienta de BI o una librería de gráficos.

**Resultado buscado:** Una visualización o consulta contrastada con datos conocidos

**Prepara:** Un CSV pequeño o una base de prueba

**Decide primero:** ¿Quieres un dashboard listo o una librería para tu aplicación?

| Punto de partida | Qué hace | Acceso básico |
|---|---|---|
| [metabase](fichas/metabase.md) | Herramienta de dashboards y BI para explorar métricas de negocio conectando directamente a tus bases de datos sin escribir SQL. | Sin clave propia de API de IA en la ruta básica |
| [Apache Superset](fichas/superset.md) | Plataforma de exploración y visualización de datos de Apache, alternativa abierta a Tableau. | Sin clave propia de API de IA en la ruta básica |
| [streamlit](fichas/streamlit.md) | Framework para levantar apps internas y prototipos de datos desde Python con solo unas líneas de script, sin tocar HTML ni JS. | API de IA opcional |

[Ver la ruta en el explorador](../docs/index.html#/rutas?goal=datos)

## Dar herramientas a mi agente

Buscar un servidor existente antes de programar un conector.

**Resultado buscado:** Una herramienta conectada al cliente correcto

**Prepara:** Un dato o acción de prueba y un agente compatible

**Decide primero:** ¿Ya existe un servidor o necesitas escribir uno?

| Punto de partida | Qué hace | Acceso básico |
|---|---|---|
| [Context7](fichas/context7.md) | Servidor MCP que trae documentación actualizada y por versión de librerías al contexto del agente. | Sin clave propia de API de IA en la ruta básica |
| [Playwright MCP](fichas/playwright-mcp.md) | Servidor MCP oficial de Microsoft que permite a los agentes navegar y operar páginas con Playwright. | Sin clave propia de API de IA en la ruta básica |
| [GitHub MCP Server](fichas/github-mcp-server.md) | Servidor MCP oficial de GitHub para que los agentes lean repos, gestionen issues y PRs y revisen código. | Sin clave propia de API de IA en la ruta básica |

[Ver la ruta en el explorador](../docs/index.html#/rutas?goal=mcp)

## Mejorar Claude Code, Codex o Antigravity

Añadir instrucciones concretas al agente y conservar un conjunto pequeño.

**Resultado buscado:** Una mejora concreta en el flujo de tu agente

**Prepara:** Tu cliente y una tarea repetitiva que quieras mejorar

**Decide primero:** ¿Necesitas instrucciones, una herramienta MCP o cambiar el agente?

| Punto de partida | Qué hace | Acceso básico |
|---|---|---|
| [superpowers](fichas/superpowers.md) | Metodología completa de desarrollo para agentes construida sobre skills composables más instrucciones que aseguran que el agente realmente las invoque. | Sin clave propia de API de IA en la ruta básica |
| [Agent Skills (Addy Osmani)](fichas/agent-skills.md) | Colección de Addy Osmani con skills de ingeniería para especificar, planificar, construir, verificar y revisar software con agentes. | Sin clave propia de API de IA en la ruta básica |
| [impeccable](fichas/impeccable.md) | Vocabulario y playbooks de diseño para agentes, con detector determinista y hooks según herramienta. | API de IA opcional |

[Ver la ruta en el explorador](../docs/index.html#/rutas?goal=skills)

## Aprender a construir con IA

Empezar por un curso o ejemplo antes de desplegar una plataforma.

**Resultado buscado:** Un ejemplo pequeño que entiendas y puedas modificar

**Prepara:** Tu nivel actual y un objetivo de aprendizaje

**Decide primero:** ¿Quieres fundamentos, ejemplos de aplicaciones o práctica guiada?

| Punto de partida | Qué hace | Acceso básico |
|---|---|---|
| [Generative AI for Beginners](fichas/generative-ai-for-beginners.md) | Curso de Microsoft para aprender los conceptos y construir ejemplos de aplicaciones con inteligencia artificial generativa. | API de IA opcional |
| [ai-engineering-hub](fichas/ai-engineering-hub.md) | Colección de tutoriales y proyectos prácticos sobre LLM, RAG, agentes y aplicaciones de inteligencia artificial. | API de IA opcional |
| [LLMs from Scratch](fichas/llms-from-scratch.md) | Código del libro de Sebastian Raschka para implementar un LLM tipo ChatGPT en PyTorch paso a paso. | API de IA opcional |

[Ver la ruta en el explorador](../docs/index.html#/rutas?goal=aprender)

## Investigar mercados y estrategias

Consultar herramientas y ejemplos financieros distinguiendo análisis, backtesting y ejecución.

**Resultado buscado:** Un análisis o backtest con datos y supuestos visibles

**Prepara:** Datos de ejemplo y separación entre simulación y cuentas reales

**Decide primero:** ¿Buscas información, probar una estrategia o conectar un exchange?

| Punto de partida | Qué hace | Acceso básico |
|---|---|---|
| [qlib](fichas/qlib.md) | Plataforma de Microsoft para investigación cuantitativa con datos, modelos y evaluación de estrategias. | API de IA opcional |
| [dexter](fichas/dexter.md) | Agente de investigación financiera que planifica consultas, obtiene datos de mercado y revisa sus análisis. | Depende de la ruta elegida |
| [TradingAgents](fichas/tradingagents.md) | Framework experimental que organiza agentes de análisis financiero, debate y evaluación de decisiones de trading. | Depende de la ruta elegida |

[Ver la ruta en el explorador](../docs/index.html#/rutas?goal=finanzas)

## Organizar notas y conocimiento

Elegir una aplicación o un conjunto pequeño de extensiones para guardar, enlazar y consultar información.

**Resultado buscado:** Información guardada que puedas volver a encontrar

**Prepara:** Unas notas de prueba y tus necesidades de sincronización

**Decide primero:** ¿Buscas un editor, extensiones o preguntas con IA?

| Punto de partida | Qué hace | Acceso básico |
|---|---|---|
| [Anytype Desktop](fichas/anytype-ts.md) | Cliente de escritorio de Anytype para organizar notas, objetos y relaciones en un espacio de conocimiento personal. | Sin clave propia de API de IA en la ruta básica |
| [AppFlowy](fichas/appflowy.md) | Espacio de trabajo para notas, wikis y proyectos colaborativos, con funciones de IA y opciones de alojamiento propio. | API de IA opcional |

[Ver la ruta en el explorador](../docs/index.html#/rutas?goal=notas)

## Alojar servicios propios

Entender qué aplicación vas a alojar, qué servidor necesita y qué servicios y cuentas se configuran aparte.

**Resultado buscado:** Un servicio accesible con una prueba de respaldo

**Prepara:** Un equipo o servidor, acceso y datos de prueba

**Decide primero:** ¿Vas a alojar una aplicación o administrar varios servicios?

| Punto de partida | Qué hace | Acceso básico |
|---|---|---|
| [coolify](fichas/coolify.md) | Plataforma autoalojada para desplegar aplicaciones, sitios, bases de datos y otros servicios en servidores propios. | Sin clave propia de API de IA en la ruta básica |
| [CasaOS](fichas/casaos.md) | Entorno para administrar un servidor personal, instalar aplicaciones y organizar servicios y archivos domésticos. | Sin clave propia de API de IA en la ruta básica |
| [Home Assistant](fichas/home-assistant.md) | Motor de Home Assistant para conectar dispositivos y automatizar acciones del hogar con control local. | API de IA opcional |

[Ver la ruta en el explorador](../docs/index.html#/rutas?goal=servicios)

## Analizar software y su seguridad

Escoger entre inspeccionar código, estudiar un binario o ejecutar pruebas en un entorno autorizado.

**Resultado buscado:** Un hallazgo que puedas explicar y reproducir

**Prepara:** Código o una muestra de laboratorio que tengas autorización para analizar

**Decide primero:** ¿Inspeccionarás código, un binario o el comportamiento de una aplicación?

| Punto de partida | Qué hace | Acceso básico |
|---|---|---|
| [Semgrep](fichas/semgrep.md) | Análisis estático ligero para muchos lenguajes con reglas que se parecen al código. | Sin clave propia de API de IA en la ruta básica |
| [Trivy](fichas/trivy.md) | Escáner de seguridad versátil: busca CVE, configuraciones erróneas de IaC, secretos y licencias en imágenes, repositorios, Kubernetes y nube. | Sin clave propia de API de IA en la ruta básica |
| [Wazuh](fichas/wazuh.md) | Plataforma de seguridad abierta con SIEM y XDR: agentes en los equipos, detección de intrusiones, integridad de archivos, vulnerabilidades y cumplimiento. | Sin clave propia de API de IA en la ruta básica |

[Ver la ruta en el explorador](../docs/index.html#/rutas?goal=seguridad)

## Crear escenas y proyectos 3D

Elegir una aplicación visual, una biblioteca o instrucciones para un agente; revisar por separado modelos y recursos externos.

**Resultado buscado:** Una escena de prueba visible o renderizada

**Prepara:** Una escena mínima y recursos con licencia compatible

**Decide primero:** ¿Necesitas un editor visual, una librería o controlar un editor con un agente?

| Punto de partida | Qué hace | Acceso básico |
|---|---|---|
| [blender](fichas/blender.md) | Código de Blender, la aplicación para modelar, animar, renderizar y editar escenas y contenido tridimensional. | Sin clave propia de API de IA en la ruta básica |
| [3dviz-pro-max](fichas/3dviz-pro-max.md) | Skill para convertir ideas en escenas y visualizaciones 3D con Three.js o Blender desde un agente de código. | Sin clave propia de API de IA en la ruta básica |
| [unity-mcp](fichas/unity-mcp.md) | Servidor MCP que permite a un asistente operar escenas, scripts y recursos dentro de un proyecto del editor Unity. | Sin clave propia de API de IA en la ruta básica |

[Ver la ruta en el explorador](../docs/index.html#/rutas?goal=3d)

## Crear y coordinar agentes de IA

Definir tareas, dar memoria a los agentes y decidir cuándo deben pedir intervención humana.

**Resultado buscado:** Un agente que completa una tarea pequeña y se detiene a pedir revisión

**Prepara:** Una entrada de ejemplo y un criterio para dar el trabajo por terminado

**Decide primero:** ¿Prefieres conectar bloques visuales o programar cada paso?

| Punto de partida | Qué hace | Acceso básico |
|---|---|---|
| [LangGraph](fichas/langgraph.md) | Framework de LangChain para agentes con estado como grafos, con persistencia, human-in-the-loop y streaming. | API de IA opcional |
| [crewAI](fichas/crewai.md) | Framework para orquestar "crews" de agentes con roles y tareas. | Depende de la ruta elegida |
| [langflow](fichas/langflow.md) | Constructor visual de flujos LLM/agentes construido sobre LangChain. | Depende de la ruta elegida |

[Ver la ruta en el explorador](../docs/index.html#/rutas?goal=agentes)

## Servir, medir y evaluar modelos

Revisar el uso de un modelo, comparar resultados y controlar los recursos de una aplicación de IA.

**Resultado buscado:** Un registro con la entrada de prueba, el resultado y su duración

**Prepara:** Una petición ficticia y una respuesta que consideres correcta

**Decide primero:** ¿Necesitas servir el modelo, inspeccionar una ejecución o comparar la calidad de varias respuestas?

| Punto de partida | Qué hace | Acceso básico |
|---|---|---|
| [langfuse](fichas/langfuse.md) | Plataforma open-source de observabilidad, trazas y evaluación para apps LLM, con vista detallada de cada llamada y agente. | API de IA opcional |
| [MLflow](fichas/mlflow.md) | Plataforma open source para el ciclo de vida de modelos de ML y apps de LLM: experimentos, trazas y registro. | API de IA opcional |
| [litellm](fichas/litellm.md) | Gateway/SDK que unifica el acceso a 100+ proveedores de LLM bajo una sola interfaz compatible con el formato de OpenAI. | API de IA opcional |

[Ver la ruta en el explorador](../docs/index.html#/rutas?goal=operar-modelos)

## Entrenar o adaptar un modelo

Empezar con un ejemplo de aprendizaje automático y comparar sus resultados antes y después de un ajuste.

**Resultado buscado:** Dos resultados comparables en ejemplos que el modelo no usó para entrenar

**Prepara:** Un conjunto pequeño de ejemplos de uso autorizado y un equipo con recursos suficientes

**Decide primero:** ¿Puedes ajustar un modelo preentrenado o necesitas entrenar uno desde el principio?

| Punto de partida | Qué hace | Acceso básico |
|---|---|---|
| [PyTorch](fichas/pytorch.md) | Framework de deep learning con tensores y redes neuronales dinámicas acelerados en GPU. | Sin clave propia de API de IA en la ruta básica |
| [Transformers](fichas/transformers.md) | Librería de Hugging Face para usar y entrenar modelos de texto, visión, audio y multimodales. | Sin clave propia de API de IA en la ruta básica |
| [PEFT](fichas/peft.md) | Librería de Hugging Face para fine-tuning eficiente de parámetros como LoRA. | Sin clave propia de API de IA en la ruta básica |

[Ver la ruta en el explorador](../docs/index.html#/rutas?goal=entrenar)

## Generar música y efectos de sonido

Probar ideas musicales y crear fragmentos de audio a partir de indicaciones.

**Resultado buscado:** Un fragmento de audio corto que puedas escuchar y revisar

**Prepara:** Una descripción del ritmo, los instrumentos y la duración

**Decide primero:** ¿Quieres una canción o sonidos para acompañar otra pieza?

| Punto de partida | Qué hace | Acceso básico |
|---|---|---|
| [ACE-Step-1.5](fichas/ace-step-1-5.md) | Modelo y herramientas para generar música localmente a partir de instrucciones, con distintas variantes de tamaño. | Sin clave propia de API de IA en la ruta básica |
| [YuE2](fichas/yue.md) | Modelo abierto de generación de canciones completas (voz y acompañamiento) a partir de letra y estilo, con partitura editable, covers y una skill para agentes. | Sin clave propia de API de IA en la ruta básica |

[Ver la ruta en el explorador](../docs/index.html#/rutas?goal=musica)

## Organizar archivos, cuentas y dispositivos

Sincronizar archivos, gestionar credenciales o revisar la configuración de tus dispositivos.

**Resultado buscado:** Una prueba acotada de sincronización, gestión de cuentas o revisión de ajustes

**Prepara:** Archivos ficticios o un equipo de prueba que puedas restaurar

**Decide primero:** ¿Vas a organizar archivos, gestionar cuentas o revisar ajustes de un equipo?

| Punto de partida | Qué hace | Acceso básico |
|---|---|---|
| [syncthing](fichas/syncthing.md) | Aplicación para sincronizar archivos entre dispositivos directamente y controlar qué carpetas se comparten. | Sin clave propia de API de IA en la ruta básica |
| [Bitwarden Clients](fichas/bitwarden-clients.md) | Clientes oficiales de Bitwarden para gestionar credenciales y utilizar funciones como compartir información con Send. | Sin clave propia de API de IA en la ruta básica |
| [optimizerDuck](fichas/optimizerduck.md) | Aplicación para revisar y ajustar opciones de rendimiento, privacidad y configuración de un equipo con Windows. | Sin clave propia de API de IA en la ruta básica |

[Ver la ruta en el explorador](../docs/index.html#/rutas?goal=equipo)

## Preparar campañas y notificaciones

Preparar boletines, publicaciones y avisos sin enviar mensajes a destinatarios reales.

**Resultado buscado:** Un borrador con un destinatario ficticio y una vista previa revisada

**Prepara:** Un texto de ejemplo y una audiencia ficticia

**Decide primero:** ¿Necesitas una campaña editorial o un aviso que responda a un evento?

| Punto de partida | Qué hace | Acceso básico |
|---|---|---|
| [listmonk](fichas/listmonk.md) | Gestor self-hosted de newsletters y listas de correo de alto rendimiento, pensado para envíos masivos sin depender de un SaaS. | Sin clave propia de API de IA en la ruta básica |
| [mautic](fichas/mautic.md) | Plataforma open-source de marketing automation y segmentación de audiencias, alternativa soberana a suites comerciales como HubSpot o Marketo. | Sin clave propia de API de IA en la ruta básica |
| [novu](fichas/novu.md) | Infraestructura open-source de notificaciones que centraliza la comunicación multicanal (email, SMS, push y chat) desde un único backend. | Sin clave propia de API de IA en la ruta básica |

[Ver la ruta en el explorador](../docs/index.html#/rutas?goal=campanas)

## Estudiar un tema con ayuda de IA

Preparar explicaciones, ejercicios o una clase a partir de un tema o material de estudio.

**Resultado buscado:** Una actividad con una pregunta y una solución que puedas contrastar

**Prepara:** Un concepto y una fuente que puedas utilizar como referencia

**Decide primero:** ¿Buscas ayuda para estudiar a tu ritmo o necesitas preparar una clase?

| Punto de partida | Qué hace | Acceso básico |
|---|---|---|
| [DeepTutor](fichas/deeptutor.md) | Sistema de tutoría con agentes que personaliza el aprendizaje a partir de tus documentos. | API de IA opcional |
| [OpenMAIC](fichas/openmaic.md) | Aplicación educativa con varios agentes que prepara clases y actividades mediante modelos y recursos configurables. | Depende de la ruta elegida |

[Ver la ruta en el explorador](../docs/index.html#/rutas?goal=estudiar)
