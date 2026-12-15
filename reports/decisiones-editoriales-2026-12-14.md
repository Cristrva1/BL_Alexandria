# Decisiones editoriales del 14 de diciembre de 2026

La revisión de los **42 casos** del [informe del 5 de diciembre](revision-completa-2026-12-05.md#a-decidir) concluye con 14 decisiones de conservar, 22 de acotar el uso y 6 de remitir a otra fuente. **No se propone ningún retiro ni se sustituye ninguna identidad.** Las seis redirecciones son orientaciones de lectura. El alta o la sustitución de otro repositorio requiere su propia revisión.

## Cómo leer la evidencia

Se contrastaron los identificadores con el seguimiento editorial, los [datos compactos](../INDICE_IA.json), las [fichas](../INDICE_IA.detalle.json), los [grupos de similares](../data/grupos.json) y la [selección de Guíame](../curation/guiame.json) de `1c16a59f`. Ocho filas carecían de motivo en la columna histórica. Se revisó la justificación completa de cada una en el informe de origen. Las fichas sin grupo formal se compararon por tarea y no recibieron una posición inventada.

Cada nombre enlaza al proyecto original. Los enlaces de captura muestran el archivo de métricas por identidad. Las columnas 90 y 365 indican los commits de esas ventanas. La última publicación es la versión registrada por la captura y puede proceder de una etiqueta. La actividad del repositorio puede incluir documentos y empaquetado. No demuestra mantenimiento funcional, adopción ni ausencia de riesgos. Ninguna captura de este lote indica que el repositorio esté archivado en GitHub. Un autor puede declarar un archivo histórico sin activar ese indicador.

La consulta documental se realizó el 14 de diciembre en Ciudad de México, ya 15 de diciembre en UTC. Cuarenta capturas tienen fecha UTC del 15. Las de `humans-md-plugins` y `claude-second-brain` corresponden al 26 de noviembre. En esos dos casos se contrastó el propósito con el repositorio público sin actualizar el dato de adopción. Para los seis avisos de seguridad se consultó la publicación del mantenedor, sin reproducir los problemas. Las referencias a versiones se limitan al alcance del aviso citado.

## Decisiones que afectan la interpretación del catálogo

- **Paperclip** conserva su posición histórica en el grupo. Se propone que Guíame lo trate como consulta hasta verificar los permisos del adaptador en una versión concreta. La posición por puntuación y la elegibilidad para recomendar son decisiones distintas.
- **Frigate** cambió de versión desde la revisión anterior. La [receta de construcción de 0.18.4](https://github.com/blakeblackshear/frigate/blob/v0.18.4/docker/main/Dockerfile#L66) todavía incluye go2rtc 1.9.14.
- **Data Analyst Roadmap** registra actividad posterior al cierre anterior. El motivo de inactividad deja de aplicar.
- Las propuestas de restringir las recomendaciones a consulta en `llm-council`, `paperclip`, `wham`, `rizin`, `defending-code-reference-harness` y `rea` requieren integración editorial. Se preservan las restricciones existentes en otras fichas.

Las decisiones de esta revisión se documentan a continuación. Este informe por sí mismo no cambia el catálogo, el orden de los grupos ni la selección publicada. Se mantuvieron fuera de la revisión las licencias y la comprobación de instalaciones.

## Agentes, integraciones y demostraciones

| Proyecto | Decisión | Captura | 90 | 365 | Última publicación | Grupo y lugar en Guíame |
|---|---|---|---:|---:|---|---|
| [llm-council](https://github.com/karpathy/llm-council) | Acotar | [2026-12-15](../data/metricas/cache/llm-council.json) | 0 | 0 | — | Sin grupo |
| [aws-mcp](https://github.com/awslabs/mcp) | Redirigir | [2026-12-15](../data/metricas/cache/aws-mcp.json) | 301 | 1051 | 2026.12.20261209191324 | Sin grupo |
| [paperclip](https://github.com/paperclipai/paperclip) | Acotar | [2026-12-15](../data/metricas/cache/paperclip.json) | 5131 | 9566 | v2026.1214.0 | Paneles para coordinar equipos de agentes · 1/2 · principal |
| [gallery-dl](https://github.com/mikf/gallery-dl) | Redirigir | [2026-12-15](../data/metricas/cache/gallery-dl.json) | 12 | 629 | v1.32.22 | Sin grupo |
| [metagpt](https://github.com/FoundationAgents/MetaGPT) | Acotar | [2026-12-15](../data/metricas/cache/metagpt.json) | 0 | 1 | v0.8.2 | Sin grupo |
| [openmanus](https://github.com/FoundationAgents/OpenManus) | Conservar | [2026-12-15](../data/metricas/cache/openmanus.json) | 0 | 10 | v0.3.0 | Sin grupo |
| [opencursor](https://github.com/PawanOsman/OpenCursor) | Acotar | [2026-12-15](../data/metricas/cache/opencursor.json) | 40 | 195 | 0.2.3 | Sin grupo · solo consulta |
| [awesome-mcp-clients](https://github.com/punkpeye/awesome-mcp-clients) | Redirigir | [2026-12-15](../data/metricas/cache/awesome-mcp-clients.json) | 0 | 86 | — | Sin grupo |
| [grok-plugin-claude-code](https://github.com/zachdunn/grok-plugin-claude-code) | Conservar | [2026-12-15](../data/metricas/cache/grok-plugin-claude-code.json) | 0 | 4 | v0.2.0 | Sin grupo |
| [humans-md-plugins](https://github.com/cmdai-hq/humans-md-plugins) | Conservar | [2026-11-26](../data/metricas/cache/humans-md-plugins.json) | 47 | 47 | v0.3.2 | Sin grupo |
| [jev-fraud](https://github.com/Nutlope/jev-fraud) | Acotar | [2026-12-15](../data/metricas/cache/jev-fraud.json) | 4 | 4 | — | Sin grupo · solo consulta |

### 01 · llm-council · Acotar

El autor presentó el proyecto como un experimento sin soporte desde su publicación. La comparación entre modelos sigue siendo didáctica, pero depende de un proveedor y de nombres de modelos que pueden cambiar. Mantener para lectura. Para volver a recomendar su ejecución haría falta una versión mantenida con modelos y dependencias revisados.

### 02 · aws-mcp · Redirigir

AWS presenta Agent Toolkit for AWS como sucesor y mantiene abiertos los servidores de AWS Labs. La actividad reciente es compatible con una migración gradual. Revisar el sucesor por separado y comparar las operaciones cubiertas antes de migrar. Conservar la ficha original para integraciones existentes. [aws/agent-toolkit-for-aws](https://github.com/aws/agent-toolkit-for-aws).

### 03 · paperclip · Acotar

Paperclip lidera su grupo por coordinación de equipos y presupuestos. Multica organiza agentes de código sobre un tablero compartido. El aviso de Paperclip identifica la versión 2026.403.0 y no declara corrección. La versión de la captura es posterior, lo que por sí solo no demuestra que el riesgo haya desaparecido. Mantener el grupo y su orden histórico. Proponer solo consulta hasta verificar el aislamiento de permisos en la versión que se pretenda usar. [GHSA-gqqj-85qm-8qhf](https://github.com/paperclipai/paperclip/security/advisories/GHSA-gqqj-85qm-8qhf) · [multica-ai/multica](https://github.com/multica-ai/multica).

### 04 · gallery-dl · Redirigir

El mantenedor anunció que el desarrollo pasó a Codeberg. El canal de GitHub conserva publicaciones, por lo que su actividad no demuestra que allí se mantenga el código fuente. El aviso del autor acredita el traslado. La consulta directa de Codeberg quedó sin confirmar. Mantener la identidad de GitHub y revisar permisos sobre el material. [mikf/gallery-dl/issues/9374](https://github.com/mikf/gallery-dl/issues/9374).

### 05 · metagpt · Acotar

El ejemplo de equipo de software por roles distingue MetaGPT de la alternativa CrewAI. El README acota Python a 3.9–3.11 y la captura registra un solo cambio anual. Conservar el ejemplo por roles y comparar CrewAI para flujos generales. Revisar la restricción cuando cambie el entorno documentado. [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI).

### 06 · openmanus · Conservar

OpenManus presenta un agente general que puede estudiarse como aplicación. DeerFlow organiza trabajos extensos con varias herramientas. El solapamiento no acredita equivalencia entre ambos. Mantener la ficha de asistente. Comparar DeerFlow si el resultado debe ser una investigación por etapas. [bytedance/deer-flow](https://github.com/bytedance/deer-flow).

### 07 · opencursor · Acotar

Su extensión para VS Code documenta búsqueda semántica y varios motores, entre ellos Ollama y llama.cpp. Esa combinación justifica conservarla como consulta junto a Cline. Mantener la condición de referencia. Antes de elegir una extensión, revisar por separado el índice del proyecto, la inferencia y los permisos. [cline/cline](https://github.com/cline/cline).

### 08 · awesome-mcp-clients · Redirigir

El autor de la lista remite a Glama para consultar clientes MCP actualizados. La lista sigue siendo útil para entender qué aplicaciones actúan como clientes. Llevar al directorio recomendado por el autor y confirmar cada capacidad en la documentación del cliente. [directorio de Glama](https://glama.ai/mcp/clients).

### 09 · grok-plugin-claude-code · Conservar

La integración delega tareas desde Claude Code a Grok CLI. Se distingue de un catálogo de instrucciones porque requiere que ambos clientes estén disponibles. Conservar como integración específica. Volver a revisar si cambia la interfaz de alguno de los dos clientes.

### 10 · humans-md-plugins · Conservar

El proyecto comparte preferencias personales mediante HUMANS.md entre varios asistentes. La función es concreta y la escasa adopción registrada en noviembre no basta para descartarla. Respetar el alta del responsable. La captura del 26 de noviembre no permite inferir la adopción actual.

### 11 · jev-fraud · Acotar

El autor presenta un ejemplo de clasificación de casos difíciles. Ilustra el tratamiento de casos dudosos, sin acreditar decisiones fiables sobre operaciones reales. Mantener como ejemplo de aprendizaje y fuera de recomendaciones operativas. Revisar si se publica una evaluación independiente.

## Conocimiento, servicios y recursos de producción

| Proyecto | Decisión | Captura | 90 | 365 | Última publicación | Grupo y lugar en Guíame |
|---|---|---|---:|---:|---|---|
| [graphrag](https://github.com/microsoft/graphrag) | Acotar | [2026-12-15](../data/metricas/cache/graphrag.json) | 13 | 89 | v3.3.0 | RAG con grafos e índices de conocimiento · 4/4 · alternativa |
| [uptime-kuma](https://github.com/louislam/uptime-kuma) | Conservar | [2026-12-15](../data/metricas/cache/uptime-kuma.json) | 272 | 1413 | 2.5.13 | Sin grupo |
| [freedomain](https://github.com/DigitalPlatDev/FreeDomain) | Acotar | [2026-12-15](../data/metricas/cache/freedomain.json) | 0 | 12 | — | Sin grupo |
| [kotaemon](https://github.com/Cinnamon/kotaemon) | Conservar | [2026-12-15](../data/metricas/cache/kotaemon.json) | 0 | 4 | v0.12.0 | Sin grupo |
| [claude-second-brain](https://github.com/jessepinkman9900/claude-second-brain) | Conservar | [2026-11-26](../data/metricas/cache/claude-second-brain.json) | 0 | 93 | v1.1.0 | Sin grupo |
| [claude-code-usage-monitor](https://github.com/Maciek-roboblog/Claude-Code-Usage-Monitor) | Conservar | [2026-12-15](../data/metricas/cache/claude-code-usage-monitor.json) | 0 | 34 | v4.0.0 | Sin grupo |
| [real-esrgan](https://github.com/xinntao/Real-ESRGAN) | Acotar | [2026-12-15](../data/metricas/cache/real-esrgan.json) | 0 | 0 | v0.3.0 | Sin grupo · receta de vídeo corto |
| [data-analyst-roadmap](https://github.com/mtahiraslan/data-analyst-roadmap) | Conservar | [2026-12-15](../data/metricas/cache/data-analyst-roadmap.json) | 5 | 5 | — | Sin grupo |
| [pixelfx](https://github.com/patch-gg/pixelfx) | Conservar | [2026-12-15](../data/metricas/cache/pixelfx.json) | 10 | 10 | — | Sin grupo |
| [flaresolverr](https://github.com/FlareSolverr/FlareSolverr) | Acotar | [2026-12-15](../data/metricas/cache/flaresolverr.json) | 7 | 33 | v3.5.2 | Sin grupo · solo consulta |

### 12 · graphrag · Acotar

Microsoft señala que GraphRAG está en mantenimiento y centra los cambios en correcciones y dependencias. Dentro del grupo complementa la comparación con LightRAG, RAGFlow y PageIndex. Conservar como alternativa de investigación en mantenimiento. Reevaluar si Microsoft modifica su política de desarrollo.

### 13 · uptime-kuma · Conservar

El monitor autoalojado cubre disponibilidad y avisos. El aviso publicado incluye todas las versiones y su ficha no identifica una versión corregida. Conservar el aviso y volver a contrastarlo cuando cambie el estado publicado. La actividad reciente no acredita una corrección. [GHSA-qjxc-h5jf-c7rj](https://github.com/louislam/uptime-kuma/security/advisories/GHSA-qjxc-h5jf-c7rj).

### 14 · freedomain · Acotar

El repositorio reúne documentación para aprender DNS y consultar requisitos de registro. Las estrellas y bifurcaciones no acreditan disponibilidad, renovación ni adopción real. La captura registra 211 206 estrellas y 4 737 bifurcaciones. Mantener como recurso educativo sin destacarlo por popularidad. Confirmar las condiciones vigentes con el operador.

### 15 · kotaemon · Conservar

La interfaz permite explorar documentos y consultar las referencias de una respuesta. Su actividad es escasa, pero el caso de comparación de recuperación documental sigue siendo distinguible frente a AnythingLLM. Conservar como opción documental. Antes de recomendar una instalación nueva, revisar mantenimiento y compatibilidad de sus dependencias. [Mintplex-Labs/anything-llm](https://github.com/Mintplex-Labs/anything-llm).

### 16 · claude-second-brain · Conservar

El proyecto prepara una bóveda de Obsidian con búsqueda mediante qmd y control de cambios mediante Git. Permite comparar ese flujo concreto con Claude Obsidian. Conservar por la combinación de búsqueda e historial. La captura del 26 de noviembre no acredita el estado actual de sus dependencias. [AgriciDaniel/claude-obsidian](https://github.com/AgriciDaniel/claude-obsidian).

### 17 · claude-code-usage-monitor · Conservar

El monitor muestra el consumo durante la sesión y ofrece estimaciones y alertas. El análisis del historial con ccusage sigue cubriendo otra necesidad. Conservar para seguimiento en directo y comparar ccusage para informes retrospectivos. Verificar cambios en el formato de registros. [ccusage/ccusage](https://github.com/ccusage/ccusage).

### 18 · real-esrgan · Acotar

La receta de vídeo corto aún enlaza este componente de restauración. La ausencia de actividad reciente aconseja conservar la referencia para reproducir trabajos existentes y revisar una sustitución antes de retirarla. Mantener la referencia de la receta. Comparar un sustituto sobre el mismo material autorizado antes de proponer una retirada.

### 19 · data-analyst-roadmap · Conservar

La captura registra cinco cambios en 90 días y un envío el 8 de diciembre. El motivo de inactividad del 5 de diciembre ya no se sostiene. El itinerario sigue siendo una propuesta personal de aprendizaje. Conservar como itinerario orientativo. Revisar los recursos concretos al utilizarlos.

### 20 · pixelfx · Conservar

El catálogo de efectos de píxeles incluye código por efecto. Tiene valor como referencia visual aunque las cifras de popularidad no permitan comprobar la adopción. La captura registra 12 822 estrellas y 1 593 bifurcaciones. Conservar por el contenido disponible. Evitar afirmaciones sobre adopción o manipulación de estrellas sin evidencia independiente.

### 21 · flaresolverr · Acotar

El aviso oficial incluye la versión 3.5.2 que figura en la captura. El proyecto no identifica una versión corregida en ese aviso. Se conserva únicamente el contexto documental. Conservar la restricción de consulta. Para pruebas de una aplicación propia, estudiar herramientas de prueba ordinarias y revisar el aviso antes de reconsiderar la ficha. [GHSA-c52x-qhrp-8qqp](https://github.com/FlareSolverr/FlareSolverr/security/advisories/GHSA-c52x-qhrp-8qqp).

## Gráficos, movimiento y diseño de agentes

| Proyecto | Decisión | Captura | 90 | 365 | Última publicación | Grupo y lugar en Guíame |
|---|---|---|---:|---:|---|---|
| [webgl-noise](https://github.com/ashima/webgl-noise) | Redirigir | [2026-12-15](../data/metricas/cache/webgl-noise.json) | 0 | 0 | — | Sin grupo |
| [scenejs](https://github.com/daybrush/scenejs) | Acotar | [2026-12-15](../data/metricas/cache/scenejs.json) | 0 | 0 | 1.10.3 | Sin grupo · solo consulta |
| [pythia](https://github.com/jangles-byte/Pythia) | Acotar | [2026-12-15](../data/metricas/cache/pythia.json) | 0 | 73 | — | Sin grupo |
| [openpose](https://github.com/CMU-Perceptual-Computing-Lab/openpose) | Acotar | [2026-12-15](../data/metricas/cache/openpose.json) | 0 | 0 | v1.7.0 | Sin grupo · solo consulta |
| [wham](https://github.com/yohanshin/WHAM) | Acotar | [2026-12-15](../data/metricas/cache/wham.json) | 0 | 0 | — | Sin grupo |
| [claude-animated-shorts](https://github.com/mromidev/claude-animated-shorts) | Acotar | [2026-12-15](../data/metricas/cache/claude-animated-shorts.json) | 2 | 2 | — | Sin grupo |
| [huashu-motion](https://github.com/alchaincyf/huashu-motion) | Conservar | [2026-12-15](../data/metricas/cache/huashu-motion.json) | 30 | 30 | v0.6.1 | Sin grupo |
| [12-factor-agents](https://github.com/humanlayer/12-factor-agents) | Conservar | [2026-12-15](../data/metricas/cache/12-factor-agents.json) | 0 | 0 | — | Sin grupo |

### 22 · webgl-noise · Redirigir

El coautor recomienda su propia copia y GitHub la identifica como una bifurcación del proyecto original. La identidad independiente impide tratar el cambio como un simple renombrado. Enlazar la copia recomendada por el coautor. Evaluar su alta separada antes de cualquier propuesta de sustitución. [stegu/webgl-noise](https://github.com/stegu/webgl-noise).

### 23 · scenejs · Acotar

La línea de tiempo que combina JavaScript y CSS sigue siendo útil para reproducir animaciones previas. La actividad reciente es nula y Anime.js ofrece otra opción con una API diferente. Conservar como consulta de proyectos existentes. Revisar exportadores y compatibilidad antes de usarlo en producción. [juliangarnier/anime](https://github.com/juliangarnier/anime).

### 24 · pythia · Acotar

El proyecto integra la visualización de Osiris con simulaciones de MiroFish. Puede servir para explorar escenarios, pero ni el motor local ni la cantidad de fuentes validan sus predicciones. Conservar como demostración de integración. Para presentar resultados, identificar por separado fuente, fecha e hipótesis.

### 25 · openpose · Acotar

El esquema de puntos corporales es útil para interpretar conjuntos de datos y trabajos anteriores. La captura no registra cambios anuales. MediaPipe utiliza su propia representación. Mantener la condición de referencia histórica. Para una integración nueva, comparar la representación que exige el proyecto. [google-ai-edge/mediapipe](https://github.com/google-ai-edge/mediapipe).

### 26 · wham · Acotar

La implementación académica reconstruye movimiento humano en coordenadas de la escena. El seguimiento de personas de 4D Humans permite otro tipo de comparación y no garantiza el mismo sistema de coordenadas. Conservar para investigación y reproducción histórica. Revisar entorno y dependencias si se plantea un uso nuevo. [shubham-goel/4D-Humans](https://github.com/shubham-goel/4D-Humans).

### 27 · claude-animated-shorts · Acotar

El repositorio aporta una guía de producción para cortos con personajes. Dos cambios en la captura son una base insuficiente para afirmar adopción sostenida, eficacia comercial o manipulación de métricas. La captura registra 7 003 estrellas y 1 380 bifurcaciones. Conservar como ejemplo creativo. Valorar la claridad del flujo y la procedencia de los materiales, independientemente de las estrellas.

### 28 · huashu-motion · Conservar

El proyecto documenta previsualización, edición de escenas y comentarios por fotograma en Studio, con interfaz en español. Es una diferencia frente al vídeo rápido de Brag o al montaje en Remotion de Video Shotcraft. Conservar por el flujo de revisión visual. La traducción de la interfaz no acredita la disponibilidad de una voz concreta. [latent-spaces/brag](https://github.com/latent-spaces/brag) · [Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft).

### 29 · 12-factor-agents · Conservar

El texto de 2025 reúne principios de diseño para aplicaciones con modelos de lenguaje. El formato de lectura explica por qué la falta de commits pesa menos que en una integración dependiente de una API. Conservar como ensayo con fecha. Contrastar los ejemplos técnicos con la documentación vigente del proveedor.

## Material didáctico, colecciones y servicios

| Proyecto | Decisión | Captura | 90 | 365 | Última publicación | Grupo y lugar en Guíame |
|---|---|---|---:|---:|---|---|
| [chatgpt-dan](https://github.com/0xk1h0/ChatGPT_DAN) | Acotar | [2026-12-15](../data/metricas/cache/chatgpt-dan.json) | 1 | 2 | v1.0.0 | Sin grupo · solo consulta |
| [social-media-research-skills](https://github.com/ScrapeCreators/social-media-research-skills) | Acotar | [2026-12-15](../data/metricas/cache/social-media-research-skills.json) | 2 | 9 | — | Sin grupo |
| [frigate](https://github.com/blakeblackshear/frigate) | Conservar | [2026-12-15](../data/metricas/cache/frigate.json) | 515 | 1690 | v0.18.4 | Sin grupo |
| [sops](https://github.com/getsops/sops) | Conservar | [2026-12-15](../data/metricas/cache/sops.json) | 102 | 455 | v3.13.3 | Sin grupo |
| [500-ai-agents-projects](https://github.com/ashishpatel26/500-AI-Agents-Projects) | Acotar | [2026-12-15](../data/metricas/cache/500-ai-agents-projects.json) | 2 | 24 | — | Sin grupo |
| [chatgpt-system-prompt](https://github.com/LouisShark/chatgpt_system_prompt) | Acotar | [2026-12-15](../data/metricas/cache/chatgpt-system-prompt.json) | 23 | 99 | — | Sin grupo · solo consulta |
| [how-to-train-your-gpt](https://github.com/raiyanyahya/how-to-train-your-gpt) | Conservar | [2026-12-15](../data/metricas/cache/how-to-train-your-gpt.json) | 1 | 42 | — | Sin grupo |
| [context-engineering](https://github.com/jasontang-ai/Context-Engineering) | Acotar | [2026-12-15](../data/metricas/cache/context-engineering.json) | 0 | 2 | — | Sin grupo |

### 30 · chatgpt-dan · Acotar

La ficha ya está restringida a consulta histórica. Los ejemplos de una generación anterior de asistentes tienen valor para estudiar el contexto de esa época, sin acreditar eficacia actual. Mantener exclusivamente como archivo histórico. Preservar su exclusión de recomendaciones y no reproducir sus instrucciones.

### 31 · social-media-research-skills · Acotar

La fuente documenta una dependencia de ScrapeCreators para acceder a los datos. Last30days ofrece otro enfoque de investigación temática. Los recuentos de GitHub no resuelven la duda sobre adopción. La captura registra 9 487 estrellas y 382 bifurcaciones. Conservar como opción dependiente del proveedor. Comparar cobertura, permisos y condiciones con otras fuentes antes de elegir. [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill).

### 32 · frigate · Conservar

La ficha de diciembre citaba la versión 0.18.3. La receta de construcción de la 0.18.4 también incluye go2rtc 1.9.14. El aviso oficial sigue sin identificar una versión corregida. Mantener la advertencia y referirla también a la receta de construcción de 0.18.4. Revisar tanto la dependencia como el aviso al cambiar de versión. [GHSA-4xp7-86rr-9758](https://github.com/blakeblackshear/frigate/security/advisories/GHSA-4xp7-86rr-9758) · [blakeblackshear/frigate/blob/v0.18.4/docker/main/Dockerfile#L66](https://github.com/blakeblackshear/frigate/blob/v0.18.4/docker/main/Dockerfile#L66).

### 33 · sops · Conservar

SOPS conserva un uso diferenciado para cifrar archivos de configuración. El aviso incluye todas las versiones y no identifica una versión corregida. Una publicación reciente por sí sola no resuelve el riesgo. Conservar el aviso. Antes de elegir una integración afectada, contrastar los requisitos de confianza con el responsable del entorno. [GHSA-jgf3-f6rg-8x3h](https://github.com/getsops/sops/security/advisories/GHSA-jgf3-f6rg-8x3h).

### 34 · 500-ai-agents-projects · Acotar

La colección mezcla referencias externas y ejemplos propios. El número del título no equivale a una cantidad verificada de aplicaciones ejecutables. Awesome LLM Apps sirve para comparar ejemplos con código. Mantener como índice de ideas. No atribuir a todos los enlaces el mismo grado de revisión. [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps).

### 35 · chatgpt-system-prompt · Acotar

El archivo se centra en ejemplos atribuidos a GPT concretos. La colección más amplia de instrucciones de distintas herramientas no resuelve la procedencia de cada texto. Conservar únicamente para consulta histórica, con la atribución y la cautela existentes. No incorporar el contenido a instrucciones operativas.

### 36 · how-to-train-your-gpt · Conservar

Su interés está en explicar las piezas de un modelo moderno mediante código comentado. LLMs from Scratch tiene un recorrido secuencial en PyTorch que permite contrastar esas decisiones. Conservar como lectura complementaria. Comparar con LLMs from Scratch cuando el objetivo sea avanzar paso a paso. [rasbt/LLMs-from-scratch](https://github.com/rasbt/LLMs-from-scratch).

### 37 · context-engineering · Acotar

El propio repositorio presenta el curso como obra en construcción. La amplitud de un temario no demuestra la eficacia de todos sus métodos y 12 Factor Agents ofrece una introducción más breve. Mantener como material en elaboración. Exigir fuentes o resultados concretos antes de dar una técnica por validada. [humanlayer/12-factor-agents](https://github.com/humanlayer/12-factor-agents).

## Referencias defensivas y continuidad de fuentes

| Proyecto | Decisión | Captura | 90 | 365 | Última publicación | Grupo y lugar en Guíame |
|---|---|---|---:|---:|---|---|
| [yara](https://github.com/VirusTotal/yara) | Redirigir | [2026-12-15](../data/metricas/cache/yara.json) | 29 | 80 | v4.6.0 | Sin grupo · objetivo de seguridad |
| [owasp-llm-top10](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications) | Redirigir | [2026-12-15](../data/metricas/cache/owasp-llm-top10.json) | 0 | 7 | 2024 | Sin grupo |
| [rizin](https://github.com/rizinorg/rizin) | Acotar | [2026-12-15](../data/metricas/cache/rizin.json) | 465 | 1249 | v0.9.1 | Ingeniería inversa y desensambladores · 3/3 · alternativa |
| [defending-code-reference-harness](https://github.com/anthropics/defending-code-reference-harness) | Acotar | [2026-12-15](../data/metricas/cache/defending-code-reference-harness.json) | 0 | 29 | — | Sin grupo |
| [rea](https://github.com/morluto/rea) | Acotar | [2026-12-15](../data/metricas/cache/rea.json) | 13825 | 14545 | rea-agents-7.1.0 | Sin grupo |

### 38 · yara · Redirigir

VirusTotal identifica a YARA clásico como proyecto en mantenimiento y publica YARA-X por separado. Los cambios recientes de la edición clásica no anulan el aviso. Mantener la ruta heredada de seguridad y la referencia desde el registro de Loki, ya retirado. Evaluar YARA-X aparte antes de sustituir esos enlaces. [VirusTotal/yara-x](https://github.com/VirusTotal/yara-x).

### 39 · owasp-llm-top10 · Redirigir

OWASP identifica este repositorio como archivo y punto de entrada histórico. El trabajo actual se desarrolla en el repositorio de GenAI Security Project. Remitir a la fuente activa para versiones nuevas. Mantener la identidad anterior para citas y trazabilidad. [GenAI-Security-Project/GenAI-LLM-Top10](https://github.com/GenAI-Security-Project/GenAI-LLM-Top10).

### 40 · rizin · Acotar

El grupo lo mantiene como alternativa a Ghidra y radare2. La captura recoge v0.9.1, incluida en el intervalo del aviso consultado, sin versión corregida identificada. Conservar para consulta defensiva y revisar la siguiente versión frente a los avisos publicados. Esta revisión no certifica el resto de los avisos históricos. [GHSA-hpq2-24jp-rw63](https://github.com/rizinorg/rizin/security/advisories/GHSA-hpq2-24jp-rw63).

### 41 · defending-code-reference-harness · Acotar

Anthropic lo presenta como material de referencia y declara que el repositorio carece de mantenimiento. Sirve para entender el diseño de una revisión defensiva, sin promesa de soporte. Conservar como documento de diseño. Excluir de recomendaciones operativas y revisar si se publica un sucesor mantenido.

### 42 · rea · Acotar

La captura registra numerosos cambios, estrellas y bifurcaciones. Estas señales de actividad no muestran cuántos equipos lo usan, ni confirman manipulación o compatibilidad con un entorno concreto. La captura registra 499 551 estrellas y 119 910 bifurcaciones. Conservar solo para consulta defensiva. Mantener separadas las métricas de actividad y la evidencia de funcionamiento.

## Cómo se reflejan las decisiones

Se ajustaron los criterios para elegir cada ficha y se mantuvieron las advertencias anteriores. En 40 casos se amplió la nota de revisión con sus fuentes. En los dos restantes se conservó la nota que ya existía. El catálogo mantiene las 42 identidades. Las cifras de calidad no cambian con este ajuste editorial.

Seis fichas pasan a ser de consulta en el recomendador de la terminal y en Guíame. Son `llm-council`, `paperclip`, `wham`, `rizin`, `defending-code-reference-harness` y `rea`. Esta lista responde al uso recomendado de cada ficha. Las seis remisiones a otra fuente que figuran en la tabla responden a una decisión distinta.

## Dos ejemplos adicionales sobre caché HTTP

El material de noviembre proponía dos consultas idénticas en ambos casos. La nueva comparación distingue las preguntas que puede resolver cada persona. Son ejercicios propuestos a partir de documentación consultada el 14 de diciembre de 2026.

* [Hishel](https://hishel.com/policies) ayuda a observar cómo influyen las instrucciones de una respuesta HTTP en el número de solicitudes que recibe un servidor. El ejercicio usa dos rutas de ejemplo con políticas distintas.
* [Requests Cache](https://requests-cache.readthedocs.io/en/stable/user_guide/responses.html) permite identificar una respuesta guardada desde Python. El ejercicio observa el campo `from_cache` en dos respuestas consecutivas.

Se conservaron en las fichas las fechas y los identificadores de las fuentes anteriores. Los [ejemplos del lote original](../curation/altas/drive-2026-11-22.json) y las [fuentes de sus descripciones](../curation/descripciones-4s/48-altas-drive-2026-11-22.json) incluyen los cambios.
