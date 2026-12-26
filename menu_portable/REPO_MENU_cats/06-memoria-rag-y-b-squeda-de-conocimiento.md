# 6. Memoria, RAG y búsqueda de conocimiento — detalle de repos

> Abre este archivo SOLO si tienes finalistas en esta categoría.
> Cada entrada: desc, stack, instalación, choose/avoid, combina/compite.

## `agentic-rag-for-dummies`
role=library · exec=hybrid · setup=medium · mcp=False · prov=local · tags=rag,template,jupyter-notebook

**Qué es:** Ejemplo de RAG con agentes y LangGraph para consultar documentos, con una ruta local basada en Ollama.
**Stack:** Python; checkout; Ollama local; PDFs propios; Jupyter para notebook
**Acceso y costes:**
- API de IA: Depende de la ruta elegida. La app es Ollama-first; Colab alojado no trae Ollama y requiere cambiar de modelo o conectar una instancia; las APIs alternativas consumen
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: Modelos locales documentados. No confundas instalar langchain-openai con completar todo el proyecto; revisa requisitos y la guía de ejecución de la app o notebook
- Coste: El coste depende del proveedor o la ruta. La app es Ollama-first; Colab alojado no trae Ollama y requiere cambiar de modelo o conectar una instancia; las APIs alternativas consumen
- Equipo: Preparación según la ruta elegida. Python; checkout; Ollama local; PDFs propios; Jupyter para notebook
**Repo:** https://github.com/GiovanniPasq/agentic-rag-for-dummies

**Instalación** [+]:

```
pip install -r requirements.txt
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Aprender RAG por pasos; Comparar un pipeline local con otro proveedor
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Coloca un PDF breve en docs y pregunta por un dato de una página concreta
**Qué comprobar:** Puedes ver documentos recuperados y aclarar una consulta ambigua
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `langgraph`, `ollama`, `qdrant`, `langfuse`, `ragas`

## `agentmemory`
role=library · exec=hybrid · setup=easy · mcp=True · prov=— · tags=agents,memory,typescript

**Qué es:** Memoria persistente para agentes de código (Claude Code, Copilot CLI, Cursor, Gemini CLI, Codex…), construida sobre el motor iii y expuesta como capa común entre clientes.
**Stack:** Node.js >=20; servidor local; hooks revisados en el cliente
**Acceso y costes:**
- API de IA: API de IA opcional. Captura y búsqueda por palabras funcionan sin clave; embeddings locales son opcionales; compresión LLM puede hacer una llamada por observación
- Claude Code: Integración documentada por el proyecto
- Codex: Integración documentada por el proyecto
- Antigravity: Integración documentada por el proyecto
- Modelos locales: Modelos locales documentados. Las funciones y hooks dependen del runtime del cliente; la instalación de MCP no prueba que la captura automática esté activa
- Coste: El coste depende del proveedor o la ruta. Captura y búsqueda por palabras funcionan sin clave; embeddings locales son opcionales; compresión LLM puede hacer una llamada por observación
- Equipo: Preparación según la ruta elegida. Node.js >=20; servidor local; hooks revisados en el cliente
**Repo:** https://github.com/rohitg00/agentmemory

**Instalación** [+]:

```
npx -y @agentmemory/agentmemory@latest
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Compartir contexto entre Claude Code y Codex; Consultar decisiones por proyecto
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Registra una decisión ficticia y búscala desde otro cliente conectado al mismo servidor
**Qué comprobar:** Puedes inspeccionar el recuerdo y confirmar que ambos clientes usan la misma instancia
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `claude-code`, `gemini-cli`, `hermes-agent`, `deepseek-harness`
**Alternativas (elige una):** `engram`, `supermemory`, `claude-mem`

## `chonkie`
role=library · exec=hybrid · setup=medium · mcp=False · prov=—

**Qué es:** Divide textos largos en fragmentos para indexarlos o recuperarlos, con estrategias simples y opciones basadas en modelos.
**Stack:** Python, Dockerfile, docker-compose.yml, pyproject.toml
**Acceso y costes:**
- API de IA: API de IA opcional. La ruta local o básica no necesita una clave de LLM alojado. Las modalidades remotas se configuran aparte.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: Modelos locales documentados. La guía del proyecto documenta componentes locales. Confirma qué parte corre en tu equipo y la licencia de los modelos.
- Coste: El coste depende del proveedor o la ruta. La ruta local consume equipo; proveedores, servicios alojados y bases remotas pueden cobrar.
- Equipo: Equipo normal; revisar dependencias. Entorno Python y un archivo de texto sintético.
**Repo:** https://github.com/feyninc/chonkie

**Instalación** [?]:

```
Seguir la instalación original: https://docs.chonkie.ai
```

_No se adivina el paquete ni se ejecuta un despliegue por el nombre del repo._

**Elige si:** estás decidiendo cómo dividir un manual antes de indexarlo
**Evita si:** ya tienes los fragmentos y solo necesitas ordenarlos por relevancia para una consulta
**Primera prueba propuesta:** Instala la variante básica y divide dos párrafos de prueba con una estrategia simple.
**Qué comprobar:** Puedes localizar el comienzo y el final de cada fragmento en los dos párrafos y comprobar su tamaño.
Revisión documental individual; instalación no ejecutada por Alexandría.

## `chroma`
role=runtime · exec=local · setup=easy · mcp=False · prov=— · tags=vector-db,rag,rust

**Qué es:** Base de datos de búsqueda para IA, pensada para empezar con embeddings en local.
**Stack:** Python; entorno virtual; dos documentos de prueba
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La ruta embebida del ejemplo no pide API; funciones de embeddings elegidas y Chroma Cloud pueden tener costes
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. Distingue cliente embebido, servidor y Cloud; para guardar resultados entre reinicios configura persistencia
- Coste: Sin pago a un modelo en la ruta básica. La ruta embebida del ejemplo no pide API; funciones de embeddings elegidas y Chroma Cloud pueden tener costes
- Equipo: Preparación según la ruta elegida. Python; entorno virtual; dos documentos de prueba
**Repo:** https://github.com/chroma-core/chroma

**Instalación** [+]:

```
pip install chromadb # python client
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Prototipar búsqueda semántica local; Filtrar fragmentos por metadatos
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Crea una colección con dos textos y consulta uno de sus temas
**Qué comprobar:** Se devuelve el documento relacionado y su identificador
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `mempalace`, `anything-llm`, `langchain`
**Alternativas (elige una):** `qdrant`, `pgvector`, `milvus`, `faiss`, `lancedb`

## `claude-mem`
role=skill · exec=local · setup=easy · mcp=True · prov=anthropic,mcp · tags=memory,coding-agent,mcp,typescript

**Qué es:** Plugin que da memoria persistente entre sesiones a Claude Code y otros agentes, comprimida con IA.
**Stack:** Node 20.19+ o 22.12+; Bun y uv; agente admitido; proveedor del observador
**Acceso y costes:**
- API de IA: API de IA opcional. El observador puede usar el plan Anthropic o claves propias según el proyecto; la prueba del observador alojado pide método de pago; revisa la opción seleccionada
- Claude Code: Integración documentada por el proyecto
- Codex: Integración documentada por el proyecto
- Antigravity: Integración documentada por el proyecto
- Modelos locales: Modelo local no documentado. Antigravity documentado es la variante CLI; algunos agentes solo buscan memoria y no capturan sesiones; no todos tienen las mismas funciones
- Coste: El coste depende del proveedor o la ruta. El observador puede usar el plan Anthropic o claves propias según el proyecto; la prueba del observador alojado pide método de pago; revisa la opción seleccionada
- Equipo: Preparación según la ruta elegida. Node 20.19+ o 22.12+; Bun y uv; agente admitido; proveedor del observador
**Repo:** https://github.com/thedotmack/claude-mem

**Instalación** [+]:

```
npx claude-mem install
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Conservar decisiones entre sesiones; Recuperar el motivo de un cambio de código
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Guarda una decisión ficticia en una sesión y consulta si se recupera en una nueva
**Qué comprobar:** Puedes distinguir captura, resumen y recuperación y ver qué proveedor los produjo
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `claude-code`, `codex`, `opencode`, `openclaw`
**Alternativas (elige una):** `engram`, `agentmemory`

## `cognee`
role=library · exec=hybrid · setup=easy · mcp=True · prov=openai,local · tags=memory,rag,python

**Qué es:** Plataforma de memoria para agentes que combina grafos de conocimiento y vectores, usable con modelos pequeños.
**Stack:** Python 3.10–3.14; modelos locales iniciales; plugins opcionales
**Acceso y costes:**
- API de IA: API de IA opcional. GLiNER y embeddings locales cubren la ruta básica; generación, visión, transcripción o Cloud pueden añadir costes
- Claude Code: Integración documentada por el proyecto
- Codex: Integración documentada por el proyecto
- Antigravity: Herramienta MCP para el agente
- Modelos locales: Modelos locales documentados. Los plugins de los dos agentes están documentados; MCP usa stdio o HTTP; no asumas que sampling permite usar cualquier plan del cliente
- Coste: El coste depende del proveedor o la ruta. GLiNER y embeddings locales cubren la ruta básica; generación, visión, transcripción o Cloud pueden añadir costes
- Equipo: Preparación según la ruta elegida. Python 3.10–3.14; modelos locales iniciales; plugins opcionales
**Repo:** https://github.com/topoteretes/cognee

**Instalación** [+]:

```
uv pip install "cognee[gliner]"
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Construir memoria de documentos; Recuperar contexto desde Claude Code o Codex
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Guarda un hecho ficticio con remember y recupéralo con recall sin configurar una clave LLM
**Qué comprobar:** Se devuelve el texto de origen y no una respuesta inventada
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `claude-code`, `codex`, `openclaw`, `neo4j-mcp`
**Alternativas (elige una):** `graphiti`, `mem0`, `graphrag`, `letta`

## `dsh-noema`
role=library · exec=local · setup=medium · mcp=False · prov=— · tags=memoria,plugin,typescript

**Qué es:** Plugin de memoria persistente para DeepSeek Harness con herramientas de consulta y opciones de configuración.
**Stack:** DeepSeek Harness compatible; plugin Noema; directorio de prueba
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La memoria básica no necesita API propia; el agente anfitrión mantiene sus costes
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. Importar archivos de memoria de Claude, Codex o Antigravity no es una integración para ejecutar este plugin dentro de esos clientes
- Coste: Consumo del agente que ya utilizas. La memoria básica no necesita API propia; el agente anfitrión mantiene sus costes
- Equipo: Preparación según la ruta elegida. DeepSeek Harness compatible; plugin Noema; directorio de prueba
**Repo:** https://github.com/ZSeven-W/dsh-noema

**Instalación** [?]:

```
Seguir la instalación original: https://github.com/ZSeven-W/dsh-noema/blob/main/README.md
```

_No se adivina el paquete ni se ejecuta un despliegue por el nombre del repo._

**Elige si:** Tu objetivo encaja con estos ejemplos: Dar memoria a DeepSeek Harness; Importar una nota propia de otro agente
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Guarda un recuerdo ficticio desde DSH y comprueba que puedes verlo y eliminarlo desde ajustes
**Qué comprobar:** El recuerdo persiste y el panel muestra su contenido
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `claude-code`, `codex`, `hermes-agent`, `deepseek-harness`

## `engram`
role=runtime · exec=local · setup=easy · mcp=True · prov=mcp · tags=memory,mcp,coding-agent,go

**Qué es:** Memoria persistente para agentes de código en un solo binario Go con SQLite, MCP, API y TUI.
**Stack:** Binario oficial o Go; cliente MCP; directorio de memoria de prueba
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. SQLite y FTS5 no requieren LLM ni API; el agente que interpreta los recuerdos mantiene sus costes
- Claude Code: Herramienta MCP para el agente
- Codex: Herramienta MCP para el agente
- Antigravity: Herramienta MCP para el agente
- Modelos locales: La función básica no necesita un modelo. MCP no equivale por sí solo a captura automática; Codex añade requisitos de capacidad y sesión que debes revisar en la guía
- Coste: Sin pago a un modelo en la ruta básica. SQLite y FTS5 no requieren LLM ni API; el agente que interpreta los recuerdos mantiene sus costes
- Equipo: Preparación según la ruta elegida. Binario oficial o Go; cliente MCP; directorio de memoria de prueba
**Repo:** https://github.com/Gentleman-Programming/engram

**Instalación** [+]:

```
brew install gentleman-programming/tap/engram
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Recordar decisiones técnicas; Hacer una entrega de contexto entre sesiones
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Guarda una decisión con su razón y recupérala por palabras clave
**Qué comprobar:** El registro aparece con contenido y contexto que puedes inspeccionar
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `claude-code`, `opencode`, `gemini-cli`, `deepseek-harness`, `antigravity-cli`
**Alternativas (elige una):** `claude-mem`, `agentmemory`

## `faiss`
role=library · exec=local · setup=medium · mcp=False · prov=— · tags=vector-db,python,cpp

**Qué es:** Librería de Meta para búsqueda de similitud y clustering de vectores densos, en CPU y GPU.
**Stack:** Paquete CPU o GPU compatible con tu sistema; vectores en memoria
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. No usa un LLM ni cobra una API; la variante GPU necesita hardware y dependencias propias
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. Es una biblioteca de índices, no una base con panel, autenticación y persistencia automática de una aplicación
- Coste: Sin pago a un modelo en la ruta básica. No usa un LLM ni cobra una API; la variante GPU necesita hardware y dependencias propias
- Equipo: Preparación según la ruta elegida. Paquete CPU o GPU compatible con tu sistema; vectores en memoria
**Repo:** https://github.com/facebookresearch/faiss

**Instalación** [?]:

```
Seguir la instalación original: https://github.com/facebookresearch/faiss/blob/main/INSTALL.md
```

_No se adivina el paquete ni se ejecuta un despliegue por el nombre del repo._

**Elige si:** Tu objetivo encaja con estos ejemplos: Comparar embeddings de imágenes; Experimentar con índices y compresión
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Construye un índice con cinco vectores y consulta el más cercano a uno conocido
**Qué comprobar:** El resultado coincide con el vecino calculado para la muestra
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `langchain`, `llama-index`, `transformers`
**Alternativas (elige una):** `qdrant`, `chroma`

## `flagembedding`
role=library · exec=local · setup=medium · mcp=False · prov=—

**Qué es:** Calcula representaciones y relevancia de textos con modelos BGE para ordenar documentos según una consulta de búsqueda.
**Stack:** Python, setup.py
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La prueba con los modelos locales indicados no necesita contratar una API de IA.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: Modelos locales documentados. La inferencia usa pesos compatibles en el equipo; comprueba memoria, acelerador y licencia.
- Coste: Sin pago a un modelo en la ruta básica. La inferencia local usa hardware, energía y almacenamiento. Una GPU alquilada y una licencia de pesos pueden tener costes aparte.
- Equipo: Memoria y GPU según el modelo. Python, dependencias del proyecto y pesos compatibles con la licencia y memoria de tu equipo.
**Repo:** https://github.com/FlagOpen/FlagEmbedding

**Instalación** [?]:

```
Seguir la instalación original: https://github.com/FlagOpen/FlagEmbedding/blob/897baa67c0ffddbfccf4e6776ff55310d67809d4/README.md
```

_No se adivina el paquete ni se ejecuta un despliegue por el nombre del repo._

**Elige si:** tienes varios pasajes candidatos y necesitas decidir cuál responde mejor a una pregunta
**Evita si:** solo quieres dividir un documento en bloques sin cargar un modelo
**Primera prueba propuesta:** Selecciona un modelo local pequeño en la guía y compara una consulta con tres frases.
**Qué comprobar:** Puedes ordenar las tres frases por su relación con la consulta e identificar cuál queda primero.
Revisión documental individual; instalación no ejecutada por Alexandría.

## `graphiti`
role=library · exec=hybrid · setup=medium · mcp=True · prov=openai,anthropic · tags=memory,rag,python

**Qué es:** Librería de Zep para construir grafos de conocimiento temporales en tiempo real para agentes.
**Stack:** Python; Neo4j o FalkorDB; LLM y embeddings configurados
**Acceso y costes:**
- API de IA: Depende de la ruta elegida. El valor por defecto usa OpenAI; admite servidores locales compatibles; base de grafos y embeddings también consumen recursos
- Claude Code: Herramienta MCP para el agente
- Codex: Herramienta MCP para el agente
- Antigravity: Herramienta MCP para el agente
- Modelos locales: Modelos locales documentados. Su MCP es una referencia experimental sin autenticación ni autorización: úsalo aislado para pruebas, no como despliegue público de producción
- Coste: El coste depende del proveedor o la ruta. El valor por defecto usa OpenAI; admite servidores locales compatibles; base de grafos y embeddings también consumen recursos
- Equipo: Preparación según la ruta elegida. Python; Neo4j o FalkorDB; LLM y embeddings configurados
**Repo:** https://github.com/getzep/graphiti

**Instalación** [+]:

```
pip install graphiti-core
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Representar cambios de una relación comercial; Conservar hechos de conversaciones con fechas
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Añade dos hechos con fechas distintas y consulta cuál era válido en cada momento
**Qué comprobar:** El grafo conserva relaciones temporales y sus fuentes
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `claude-code`, `langgraph`, `mcp-neo4j`, `mirofish`, `neo4j-mcp`
**Alternativas (elige una):** `cognee`, `graphrag`, `hindsight`

## `graphrag`
role=library · exec=hybrid · setup=medium · mcp=False · prov=— · tags=rag,python

**Qué es:** Sistema de RAG de Microsoft que recupera información sobre un grafo de conocimiento extraído del corpus, en lugar de buscar solo fragmentos sueltos por similitud.
**Stack:** Python según guía; modelo y embeddings; corpus pequeño; presupuesto de indexación
**Acceso y costes:**
- API de IA: Depende de la ruta elegida. La indexación usa LLM y puede ser costosa antes de la primera consulta; calcula un lote pequeño
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: Modelo local no documentado. Proyecto de investigación en mantenimiento: el autor no prevé nuevas funciones ni nuevas PRs, aunque mantiene correcciones y dependencias
- Coste: El coste depende del proveedor o la ruta. La indexación usa LLM y puede ser costosa antes de la primera consulta; calcula un lote pequeño
- Equipo: Preparación según la ruta elegida. Python según guía; modelo y embeddings; corpus pequeño; presupuesto de indexación
**Repo:** https://github.com/microsoft/graphrag

**Instalación** [+]:

```
python -m pip install graphrag
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** quieres estudiar cómo las relaciones entre entidades cambian la respuesta sobre un conjunto de documentos
**Evita si:** necesitas funciones nuevas o dependes de que Microsoft incorpore tus cambios al proyecto
**Primera prueba propuesta:** Indexa unos textos ficticios y pregunta por un tema que conecte varios de ellos
**Qué comprobar:** Puedes revisar entidades, comunidades y fuentes de la respuesta
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `litellm`, `mcp-neo4j`, `docling`, `graphify`, `scrapegraph-ai`, `kotaemon`
**Alternativas (elige una):** `graphiti`, `cognee`, `lightrag`

## `hindsight`
role=platform · exec=hybrid · setup=heavy · mcp=True · prov=— · tags=memoria persistente,postgresql,ollama

**Qué es:** Guarda recuerdos de un agente entre sesiones y permite recuperarlos o elaborar una respuesta con la información disponible.
**Stack:** Python, package.json, pyproject.toml
**Acceso y costes:**
- API de IA: API de IA opcional. La ruta con Ollama usa su servicio local y no requiere una clave de API externa. El proveedor remoto se configura y factura por separado.
- Claude Code: Herramienta MCP para el agente
- Codex: Integración documentada por el proyecto
- Antigravity: Integración documentada por el proyecto
- Modelos locales: Modelos locales documentados. La documentación ofrece Ollama y rutas con servidores locales compatibles. Para reflect necesitas un modelo que admita herramientas.
- Coste: El coste depende del proveedor o la ruta. MIT con una ruta autogestionada que usa Ollama sin pago por tokens. Las APIs externas y la infraestructura son rutas opcionales con condiciones propias.
- Equipo: Memoria y GPU según el modelo. Instancia local y PostgreSQL integrado para la prueba según la guía. La RAM, VRAM y disco del modelo de Ollama se suman a los del servicio.
**Repo:** https://github.com/hindsightai/hindsight

**Instalación** [?]:

```
Seguir la instalación original: https://hindsight.ai/oss/blog/2026/03/10/run-hindsight-with-ollama
```

_No se adivina el paquete ni se ejecuta un despliegue por el nombre del repo._

**Elige si:** Tu objetivo encaja con estos ejemplos: Recordar el tema visual de un proyecto ficticio entre dos sesiones de prueba.; Comprobar si una aplicación recupera la preferencia correcta cuando tiene dos bancos separados.
**Evita si:** no quieres mantener un servidor, sus copias de seguridad y sus actualizaciones
**Primera prueba propuesta:** Guarda la frase «La aplicación de muestra usa el tema oscuro» y consulta sus preferencias visuales.
**Qué comprobar:** La recuperación incluye el recuerdo sobre el tema oscuro.
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `ollama`, `hermes-agent`, `llama-index`
**Alternativas (elige una):** `mem0`, `graphiti`

## `knowledge-compiler`
role=app · exec=hybrid · setup=medium · mcp=False · prov=— · tags=documentos,Markdown,búsqueda local,notas,grafos

**Qué es:** Organiza notas y documentos en una biblioteca Markdown que puedes buscar, recorrer como grafo y contrastar con sus fuentes originales.
**Stack:** Python, Makefile, pyproject.toml
**Acceso y costes:**
- API de IA: API de IA opcional. El grafo de ejemplo, la consulta local y la validación de Markdown funcionan sin clave de IA. Las tareas que delegues a un agente usan el acceso de ese agente.
- Claude Code: Dentro del agente: skills o instrucciones
- Codex: Dentro del agente: skills o instrucciones
- Antigravity: Integración documentada por el proyecto
- Modelos locales: La función básica no necesita un modelo. Puedes conservar los archivos en disco y buscar en ellos sin un modelo. Si activas un agente o una sincronización, revisa qué datos envía.
- Coste: Sin pago a un modelo en la ruta básica. La demostración y la CLI se pueden usar sin contratar un servicio. El uso de un agente hospedado puede consumir cuota o saldo de su plan.
- Equipo: Equipo normal; revisar dependencias. La demostración requiere un navegador. La guía de la CLI pide Git y Python 3.10 o posterior y recomienda 3.11.
**Repo:** https://github.com/GoogleCloudPlatform/knowledge-compiler

**Instalación** [+]:

```
python3 -m pip install -e ".[extract]"
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Crear una carpeta de preguntas frecuentes ficticias y enlazar cada respuesta a la nota que la respalda.; Guardar apuntes públicos de un curso en Markdown y localizar referencias entre conceptos de dos unidades.
**Evita si:** necesitas una instalación sin cuentas ni dependencias adicionales
**Primera prueba propuesta:** Abre Search Hub en el grafo de ejemplo y busca BigQuery.
**Qué comprobar:** Aparecen notas relacionadas que se pueden consultar sin vincular una cuenta.
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `markitdown`, `docling`, `graphify`

## `kotaemon`
role=app · exec=hybrid · setup=medium · mcp=False · prov=— · tags=rag,python,docs,local

**Qué es:** Interfaz RAG limpia y personalizable para chatear con documentos, con modelos locales o por API y soporte de GraphRAG y LightRAG.
**Stack:** Python, Dockerfile, pyproject.toml
**Acceso y costes:**
- API de IA: API de IA opcional. El proyecto describe rutas locales y remotas. Las funciones seleccionadas determinan modelos, credenciales y consumos.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: Modelos locales documentados. Existe una ruta local documentada. Revisa qué componentes cubre: no equivale a ejecutar todas las funciones sin servicios remotos.
- Coste: El coste depende del proveedor o la ruta. La ruta local consume recursos del equipo; las APIs y servicios remotos aplican sus cuotas o tarifas. Una integración de suscripción, cuando esté documentada, consume los límites de ese plan.
- Equipo: Memoria y GPU según el modelo. Comprueba sistema operativo, memoria, disco y dependencias de la distribución elegida.
**Repo:** https://github.com/Cinnamon/kotaemon

**Instalación** [+]:

```
docker run -e GRADIO_SERVER_NAME=0.0.0.0 -e GRADIO_SERVER_PORT=7860 -v ./ktem_app_data:/app/ktem_app_data -p 7860:7860 -it --rm ghcr.io/cinnamon/kotaemon:main-full
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** te interesa contrastar respuestas con citas y revisar cómo se recuperaron los documentos
**Evita si:** buscas un espacio general de asistentes y gestión de modelos con mantenimiento frecuente
**Primera prueba propuesta:** Arranca la imagen Docker main-lite (u ollama) del README, sube un PDF y haz una pregunta.
**Qué comprobar:** La respuesta incluye citas enlazadas a las páginas del documento.
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `ollama`, `lightrag`, `graphrag`, `docling`

## `lancedb`
role=library · exec=local · setup=easy · mcp=False · prov=— · tags=vector-db,rag,rust,library

**Qué es:** Base de datos vectorial embebida sobre el formato columnar Lance: búsqueda vectorial, de texto completo y SQL sin servidor que mantener.
**Stack:** Rust, Cargo.toml, docker-compose.yml
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La función básica es software o material que no necesita llamar a un modelo de IA.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. La función básica no depende de un modelo de lenguaje. No se presenta como un asistente de IA autónomo.
- Coste: Sin pago a un modelo en la ruta básica. No exige consumo de un modelo en esa ruta. Revisar licencia, alojamiento, cuentas y servicios externos.
- Equipo: Equipo normal; revisar dependencias. Comprueba sistema operativo, memoria, disco y dependencias de la distribución elegida.
**Repo:** https://github.com/lancedb/lancedb

**Instalación** [+]:

```
pip install lancedb pandas
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: añadir búsqueda vectorial a una app local sin desplegar un servidor; gestionar datos multimodales y sus embeddings con versiones para entrenamiento
**Evita si:** buscas una aplicación lista y no quieres preparar un proyecto de código
**Primera prueba propuesta:** Instala el SDK de Python, crea una tabla con vectores de ejemplo y lanza una búsqueda.
**Qué comprobar:** La búsqueda devuelve los vecinos más cercanos y la tabla queda guardada en una carpeta local.
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `langchain`, `llama-index`, `duckdb`, `polars`
**Alternativas (elige una):** `chroma`

## `letta`
role=platform · exec=hybrid · setup=medium · mcp=False · prov=openai,anthropic,local · tags=memory,agents,typescript

**Qué es:** Harness de agentes con estado (Letta Code, antes MemGPT): memoria, identidad y skills que el propio agente reescribe con el tiempo.
**Stack:** Node.js y npm, o Python 3.9+ con uv/pipx; credenciales del proveedor de modelos o cuenta de Letta
**Acceso y costes:**
- API de IA: Depende de la ruta elegida. El runtime, Letta Cloud y los modelos tienen condiciones propias; el comando npm no aporta créditos
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: Modelos locales documentados. Con `letta backend local`, los proveedores Ollama o LM Studio mantienen el estado del agente y el modelo en tu equipo (docs.letta.com/letta-code/models).
- Coste: El coste depende del proveedor o la ruta. El runtime, Letta Cloud y los modelos tienen condiciones propias; el comando npm no aporta créditos
- Equipo: Preparación según la ruta elegida. Node.js y npm, o Python 3.9+ con uv/pipx; Linux glibc 2.28+, macOS 14+ o Windows x64
**Repo:** https://github.com/letta-ai/letta-code

**Instalación** [+]:

```
npm install -g @letta-ai/letta-code
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Estudiar un agente con memoria persistente; Crear un asistente que conserve preferencias
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Sigue el enlace al código actual y crea un agente con una nota de memoria ficticia
**Qué comprobar:** Puedes recuperar esa nota en una conversación posterior
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `ollama`, `vllm`, `openclaw`, `hermes-agent`
**Alternativas (elige una):** `mem0`, `cognee`

## `lightrag`
role=library · exec=hybrid · setup=medium · mcp=False · prov=openai,local · tags=rag,python

**Qué es:** RAG simple y rápido que combina grafo de conocimiento y vectores, de la Universidad de Hong Kong.
**Stack:** Python y uv; LLM; embeddings; almacenamiento; configuración .env
**Acceso y costes:**
- API de IA: Depende de la ruta elegida. Indexar y responder pueden llamar varios modelos; admite configuración Ollama; el coste depende de roles, corpus y proveedor
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: Modelos locales documentados. Configura HOST o autenticación antes de arrancar en red; conserva el mismo modelo de embeddings entre indexación y consulta
- Coste: El coste depende del proveedor o la ruta. Indexar y responder pueden llamar varios modelos; admite configuración Ollama; el coste depende de roles, corpus y proveedor
- Equipo: Preparación según la ruta elegida. Python y uv; LLM; embeddings; almacenamiento; configuración .env
**Repo:** https://github.com/HKUDS/LightRAG

**Instalación** [+]:

```
# Install LightRAG Server as a tool using uv (recommended)
uv tool install "lightrag-hku[api]"
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Consultar relaciones entre conceptos; Combinar búsqueda de grafos y vectores
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Indexa un documento ficticio y compara una consulta sobre una entidad con otra sobre sus relaciones
**Qué comprobar:** Puedes inspeccionar los resultados y las relaciones recuperadas
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `pgvector`, `ollama`, `docling`, `langfuse`, `ragas`, `deeptutor`
**Alternativas (elige una):** `graphrag`, `ragflow`, `pageindex`

## `meilisearch`
role=platform · exec=hybrid · setup=easy · mcp=False · prov=— · tags=rag,search,rust,docker

**Qué es:** Motor de búsqueda rápido en Rust con texto completo, búsqueda semántica e híbrida, facetas, tolerancia a erratas y API sencilla.
**Stack:** Rust, Cargo.toml, Dockerfile
**Acceso y costes:**
- API de IA: API de IA opcional. La función básica y las funciones de IA se configuran por separado; activar un proveedor puede añadir credenciales y consumo.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. La función básica no depende de un modelo de lenguaje. No se presenta como un asistente de IA autónomo.
- Coste: El coste depende del proveedor o la ruta. No exige consumo de un modelo en esa ruta. Revisar licencia, alojamiento, cuentas y servicios externos.
- Equipo: Equipo normal; revisar dependencias. Comprueba sistema operativo, memoria, disco y dependencias de la distribución elegida.
**Repo:** https://github.com/meilisearch/meilisearch

**Instalación** [+]:

```
docker run -it --rm -p 7700:7700 -v $(pwd)/meili_data:/meili_data getmeili/meilisearch:latest
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: añadir búsqueda instantánea con facetas a una web o aplicación; combinar búsqueda por palabras y semántica como capa de recuperación para RAG
**Evita si:** no quieres mantener un servidor, sus copias de seguridad y sus actualizaciones
**Primera prueba propuesta:** Arranca Meilisearch con Docker o el script de instalación, sube un JSON de ejemplo y busca con una errata.
**Qué comprobar:** La búsqueda devuelve los documentos correctos en milisegundos pese a la errata.
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `ollama`, `langchain`, `firecrawl`

## `mem0`
role=library · exec=hybrid · setup=easy · mcp=False · prov=— · tags=memory,python

**Qué es:** Capa de memoria persistente para agentes y apps de IA que guarda, recupera y actualiza recuerdos del usuario y de la sesión de forma incremental.
**Stack:** Python; LLM; embeddings; almacén; identificador ficticio de usuario
**Acceso y costes:**
- API de IA: Depende de la ruta elegida. La plataforma y el SDK abierto tienen rutas distintas; Ollama sirve para LLM local, pero el ejemplo conserva OpenAI para embeddings si no los cambias
- Claude Code: Dentro del agente: skills o instrucciones
- Codex: Dentro del agente: skills o instrucciones
- Antigravity: Dentro del agente: skills o instrucciones
- Modelos locales: Modelos locales documentados. Las skills enseñan a integrar Mem0; no incluyen el servicio ni ejecutan gratis la memoria de tu aplicación
- Coste: El coste depende del proveedor o la ruta. La plataforma y el SDK abierto tienen rutas distintas; Ollama sirve para LLM local, pero el ejemplo conserva OpenAI para embeddings si no los cambias
- Equipo: Preparación según la ruta elegida. Python; LLM; embeddings; almacén; identificador ficticio de usuario
**Repo:** https://github.com/mem0ai/mem0

**Instalación** [+]:

```
pip install mem0ai
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Recordar preferencias de atención; Mantener contexto de una app entre conversaciones
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Guarda dos preferencias de un usuario ficticio y consulta una de ellas por su identificador
**Qué comprobar:** La búsqueda devuelve la preferencia del usuario correcto
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `langgraph`, `crewai`, `qdrant`, `hermes-desktop`, `agents-towards-production`, `agno`
**Alternativas (elige una):** `letta`, `cognee`, `supermemory`, `hindsight`

## `mempalace`
role=library · exec=local · setup=easy · mcp=True · prov=— · tags=memory,python

**Qué es:** Memoria de IA local-first con almacenamiento verbatim y backend conectable, pensada para alto recall sin enviar datos a servicios externos.
**Stack:** Python o Docker; modelo de embeddings descargado; directorio de prueba
**Acceso y costes:**
- API de IA: API de IA opcional. La ruta básica usa embeddings locales sin API; proveedores opcionales de embeddings pueden costar; no necesita LLM generativo para buscar
- Claude Code: Herramienta MCP para el agente
- Codex: Herramienta MCP para el agente
- Antigravity: Herramienta MCP para el agente
- Modelos locales: Modelos locales documentados. El primer uso descarga el modelo; montar archivos en Docker es necesario para que pueda leerlos; los porcentajes de benchmark son del autor
- Coste: El coste depende del proveedor o la ruta. La ruta básica usa embeddings locales sin API; proveedores opcionales de embeddings pueden costar; no necesita LLM generativo para buscar
- Equipo: Preparación según la ruta elegida. Python o Docker; modelo de embeddings descargado; directorio de prueba
**Repo:** https://github.com/MemPalace/mempalace

**Instalación** [+]:

```
python -m venv .venv && source .venv/bin/activate
pip install mempalace
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Recuperar decisiones antiguas; Consultar archivos de contexto sin resúmenes destructivos
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Indexa dos notas propias y busca una decisión con palabras distintas a las originales
**Qué comprobar:** Puedes abrir el fragmento literal y comprobar su origen
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `claude-code`, `chroma`, `codex`

## `milvus`
role=runtime · exec=local · setup=heavy · mcp=False · prov=— · tags=vector-db,rag,go,docker

**Qué es:** Base de datos vectorial nativa de la nube para búsqueda a escala de miles de millones de vectores.
**Stack:** Python para cliente; servidor o modo local según guía; vectores de prueba
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. No exige LLM; infraestructura y generación de vectores se presupuestan aparte
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. pymilvus es el cliente y no toda la infraestructura del servidor; elige explícitamente el modo antes de instalar
- Coste: Sin pago a un modelo en la ruta básica. No exige LLM; infraestructura y generación de vectores se presupuestan aparte
- Equipo: Preparación según la ruta elegida. Python para cliente; servidor o modo local según guía; vectores de prueba
**Repo:** https://github.com/milvus-io/milvus

**Instalación** [+]:

```
git clone https://github.com/milvus-io/milvus.git
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Buscar productos por similitud; Indexar embeddings a gran escala
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Crea una colección, inserta tres vectores y busca uno cercano
**Qué comprobar:** Puedes contrastar el vecino y los metadatos devueltos
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `anything-llm`, `lightrag`, `llama-index`, `langchain4j`
**Alternativas (elige una):** `qdrant`, `chroma`, `pgvector`, `weaviate`

## `onyx`
role=app · exec=hybrid · setup=medium · mcp=True · prov=local · tags=rag,agent,python

**Qué es:** Plataforma de chat y búsqueda con IA sobre fuentes de una organización, con conectores y control de acceso.
**Stack:** Docker o ruta elegida; proveedor; fuente documental de prueba
**Acceso y costes:**
- API de IA: Depende de la ruta elegida. Community y Enterprise tienen condiciones distintas; modelos locales o APIs, almacenamiento y conectores añaden costes según ruta
- Claude Code: Herramienta MCP para el agente
- Codex: Herramienta MCP para el agente
- Antigravity: Herramienta MCP para el agente
- Modelos locales: Modelos locales documentados. Lite es un chat ligero y no indexa documentos; para la prueba documental necesitas el despliegue completo
- Coste: El coste depende del proveedor o la ruta. Community y Enterprise tienen condiciones distintas; modelos locales o APIs, almacenamiento y conectores añaden costes según ruta
- Equipo: Preparación según la ruta elegida. Docker o ruta elegida; proveedor; fuente documental de prueba
**Repo:** https://github.com/onyx-dot-app/onyx

**Instalación** [+]:

```
uv tool install onyx-cli && onyx-cli deploy install
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Buscar conocimiento de equipo; Dar contexto organizacional a un agente de código
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Conecta dos documentos de prueba y formula una consulta que exija una cita
**Qué comprobar:** La respuesta muestra fuentes accesibles para el usuario que consulta
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `ollama`, `litellm`, `searxng`, `firecrawl`
**Alternativas (elige una):** `anything-llm`

## `openviking`
role=platform · exec=hybrid · setup=heavy · mcp=False · prov=local · tags=memoria,server,python

**Qué es:** Base de contexto para agentes que organiza memoria, documentos y skills y permite consultar esa información.
**Stack:** uv; proveedor o Ollama; servidor; Node 18+ y macOS/Linux para instalador de plugins
**Acceso y costes:**
- API de IA: Depende de la ruta elegida. La edición abierta AGPL no exige activación; Enterprise y proveedores tienen condiciones propias; el autor documenta Ollama y Codex OAuth
- Claude Code: Integración documentada por el proyecto
- Codex: Integración documentada por el proyecto
- Antigravity: Integración documentada por el proyecto
- Modelos locales: Modelos locales documentados. El instalador de plugins tiene restricciones de sistema; en Windows el autor orienta hacia la app de escritorio; no extrapoles soporte de hooks
- Coste: El coste depende del proveedor o la ruta. La edición abierta AGPL no exige activación; Enterprise y proveedores tienen condiciones propias; el autor documenta Ollama y Codex OAuth
- Equipo: Preparación según la ruta elegida. uv; proveedor o Ollama; servidor; Node 18+ y macOS/Linux para instalador de plugins
**Repo:** https://github.com/volcengine/OpenViking

**Instalación** [+]:

```
uv tool install openviking --upgrade && openviking-server init
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Conservar contexto de un proyecto; Consultar conocimientos y skills desde un almacén común
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Guarda una nota de contexto ficticia y consulta cómo se recupera en otra sesión
**Qué comprobar:** Puedes inspeccionar el documento y la memoria que usa el agente
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `claude-code`, `openclaw`, `ollama`

## `pageindex`
role=library · exec=cloud · setup=easy · mcp=False · prov=openai · tags=rag,docs,python

**Qué es:** Índice de documentos para RAG sin vectores, basado en razonamiento sobre una tabla de contenidos.
**Stack:** Python; documento de prueba; proveedor para modo local o cuenta Cloud
**Acceso y costes:**
- API de IA: Depende de la ruta elegida. El autor documenta API propia, Cloud y una ruta Claude Code con plan del usuario; revisa límites y condiciones de autenticación de esa ruta
- Claude Code: Integración documentada por el proyecto
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: Modelo local no documentado. Sin base vectorial no significa sin modelo ni coste; su adaptador Claude es integración del proyecto y no una aprobación universal de planes
- Coste: El coste depende del proveedor o la ruta. El autor documenta API propia, Cloud y una ruta Claude Code con plan del usuario; revisa límites y condiciones de autenticación de esa ruta
- Equipo: Preparación según la ruta elegida. Python; documento de prueba; proveedor para modo local o cuenta Cloud
**Repo:** https://github.com/VectifyAI/PageIndex

**Instalación** [+]:

```
pip install -U pageindex
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Consultar informes largos por su estructura; Encontrar una sección de un contrato
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Indexa un PDF con secciones y pregunta por un dato de una sección concreta
**Qué comprobar:** La recuperación señala la parte pertinente del documento
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `claude-code`, `openai-agents-python`, `claude-agent-sdk-python`
**Alternativas (elige una):** `lightrag`

## `pgvector`
role=library · exec=local · setup=easy · mcp=False · prov=— · tags=vector-db,postgres,rag

**Qué es:** Extensión de PostgreSQL para búsqueda de similitud vectorial junto a tus datos relacionales.
**Stack:** PostgreSQL; permisos de extensión; paquete o compilación adecuados al sistema
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. No requiere modelo; PostgreSQL, hosting y generación de embeddings son recursos separados
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. Es una extensión de PostgreSQL; las instrucciones Windows con nmake requieren el entorno de compilación correspondiente
- Coste: Sin pago a un modelo en la ruta básica. No requiere modelo; PostgreSQL, hosting y generación de embeddings son recursos separados
- Equipo: Preparación según la ruta elegida. PostgreSQL; permisos de extensión; paquete o compilación adecuados al sistema
**Repo:** https://github.com/pgvector/pgvector

**Instalación** [+]:

```
brew install pgvector
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Buscar similitud junto a datos SQL; Filtrar resultados vectoriales por columnas del negocio
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Habilita la extensión en una base de prueba y compara tres vectores junto a sus filas
**Qué comprobar:** La consulta devuelve la fila más cercana usando la distancia elegida
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `supabase`, `anything-llm`, `librechat`, `lightrag`, `langchain4j`
**Alternativas (elige una):** `qdrant`, `chroma`, `milvus`

## `qdrant`
role=runtime · exec=local · setup=easy · mcp=False · prov=— · tags=vector-db,rag,rust,docker

**Qué es:** Base de datos vectorial de alto rendimiento escrita en Rust, con filtros y búsqueda híbrida.
**Stack:** Docker; vectores y metadatos de prueba
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. El servidor no requiere modelo; generar embeddings y Qdrant Cloud pueden costar aparte
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. La base vectorial almacena y busca; no genera por sí sola respuestas de un chatbot
- Coste: Sin pago a un modelo en la ruta básica. El servidor no requiere modelo; generar embeddings y Qdrant Cloud pueden costar aparte
- Equipo: Preparación según la ruta elegida. Docker; vectores y metadatos de prueba
**Repo:** https://github.com/qdrant/qdrant

**Instalación** [+]:

```
docker run -p 6333:6333 qdrant/qdrant
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Guardar embeddings de documentos; Combinar similitud y filtros de metadatos
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Inserta tres vectores pequeños con etiquetas y consulta el más parecido con un filtro
**Qué comprobar:** La búsqueda devuelve el registro esperado y respeta el filtro
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `docling`, `activepieces`, `llama-index`, `langchain`, `crawl4ai`
**Alternativas (elige una):** `milvus`, `chroma`, `pgvector`, `faiss`, `weaviate`

## `ragflow`
role=platform · exec=local · setup=heavy · mcp=False · prov=openai,local · tags=rag,docs,agents,docker

**Qué es:** Motor de RAG con comprensión profunda de documentos, citas y agentes, auto-hospedable.
**Stack:** Docker; configuración inicial orientativa 4 CPU,16 GB RAM,50 GB disco; modelos
**Acceso y costes:**
- API de IA: Depende de la ruta elegida. LLM, embeddings y reranker se configuran por separado; modelos locales necesitan recursos adicionales; APIs remotas tienen consumo
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: Modelos locales documentados. Los mínimos del servidor no incluyen necesariamente ejecutar los modelos; prueba pocos documentos antes de ampliar
- Coste: El coste depende del proveedor o la ruta. LLM, embeddings y reranker se configuran por separado; modelos locales necesitan recursos adicionales; APIs remotas tienen consumo
- Equipo: Preparación según la ruta elegida. Docker; configuración inicial orientativa 4 CPU,16 GB RAM,50 GB disco; modelos
**Repo:** https://github.com/infiniflow/ragflow

**Instalación** [+]:

```
docker compose -f docker-compose.yml up -d
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Consultar manuales de una organización; Combinar documentos en una base de conocimiento
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Indexa un PDF propio corto y pregunta por un dato identificable con cita
**Qué comprobar:** La respuesta permite abrir el fragmento y comprobar su procedencia
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `ollama`, `activepieces`, `langfuse`, `paddleocr`
**Alternativas (elige una):** `dify`, `lightrag`

## `supermemory`
role=platform · exec=hybrid · setup=easy · mcp=True · prov=— · tags=memory,rag,typescript

**Qué es:** Motor de memoria y contexto con API para apps de IA y app propia, ejecutable en local.
**Stack:** Node.js para ruta local; modelo elegido; cuenta para Cloud
**Acceso y costes:**
- API de IA: Depende de la ruta elegida. La instancia local admite embeddings locales y Ollama; API Cloud y proveedores remotos tienen planes y consumo separados
- Claude Code: Integración documentada por el proyecto
- Codex: Integración documentada por el proyecto
- Antigravity: Herramienta MCP para el agente
- Modelos locales: Modelos locales documentados. Los plugins y MCP son vías de conexión; confirma que apuntan a la instancia local si buscas mantener el procesamiento en tu equipo
- Coste: El coste depende del proveedor o la ruta. La instancia local admite embeddings locales y Ollama; API Cloud y proveedores remotos tienen planes y consumo separados
- Equipo: Preparación según la ruta elegida. Node.js para ruta local; modelo elegido; cuenta para Cloud
**Repo:** https://github.com/supermemoryai/supermemory

**Instalación** [+]:

```
npx supermemory local
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Conservar contexto entre agentes; Buscar documentos y recuerdos de un proyecto
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Guarda una nota de prueba y consulta su contenido desde una segunda sesión
**Qué comprobar:** Puedes verificar qué se almacenó y en qué instancia
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `claude-code`, `opencode`, `ollama`
**Alternativas (elige una):** `mem0`, `agentmemory`

## `turbovec`
role=library · exec=local · setup=easy · mcp=False · prov=— · tags=automation,vector-db,rust

**Qué es:** Librería de búsqueda vectorial rápida basada en la cuantización TurboQuant, pensada como capa de recuperación embebida.
**Stack:** Python; wheel compatible o Rust y maturin para compilar; embeddings de prueba
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La biblioteca no exige API; obtener embeddings y disponer de RAM sigue siendo necesario
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. Sus cifras de rendimiento son benchmarks del autor; no predicen el comportamiento de tu máquina o corpus
- Coste: Sin pago a un modelo en la ruta básica. La biblioteca no exige API; obtener embeddings y disponer de RAM sigue siendo necesario
- Equipo: Preparación según la ruta elegida. Python; wheel compatible o Rust y maturin para compilar; embeddings de prueba
**Repo:** https://github.com/RyanCodrai/turbovec

**Instalación** [+]:

```
pip install turbovec
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Explorar índices vectoriales embebidos; Reducir memoria de una búsqueda local
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Indexa un conjunto pequeño y compara vecinos antes y después de cuantizar
**Qué comprobar:** Puedes medir memoria, tiempo y coincidencia en tus propios datos
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `langchain`, `llama-index`, `haystack`

## `txtai`
role=library · exec=hybrid · setup=easy · mcp=False · prov=— · tags=rag,python,library,mcp

**Qué es:** Framework de IA para búsqueda semántica, RAG, pipelines con LLM, flujos y agentes sobre una base de embeddings propia.
**Stack:** Python, pyproject.toml, setup.py
**Acceso y costes:**
- API de IA: API de IA opcional. El proyecto describe rutas locales y remotas. Las funciones seleccionadas determinan modelos, credenciales y consumos.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: Modelos locales documentados. Existe una ruta local documentada. Revisa qué componentes cubre: no equivale a ejecutar todas las funciones sin servicios remotos.
- Coste: El coste depende del proveedor o la ruta. La ruta local consume recursos del equipo; las APIs y servicios remotos aplican sus cuotas o tarifas. Una integración de suscripción, cuando esté documentada, consume los límites de ese plan.
- Equipo: Memoria y GPU según el modelo. Comprueba sistema operativo, memoria, disco y dependencias de la distribución elegida.
**Repo:** https://github.com/neuml/txtai

**Instalación** [+]:

```
pip install txtai
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: indexar documentos y hacer búsqueda semántica con SQL en local; montar un RAG o un grafo de conocimiento sin desplegar varios servicios
**Evita si:** buscas una aplicación lista y no quieres preparar un proyecto de código
**Primera prueba propuesta:** Instala con `pip install txtai`, indexa unas frases y busca por significado.
**Qué comprobar:** La búsqueda devuelve las frases más parecidas aunque no compartan palabras.
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `transformers`, `litellm`, `llama-cpp`, `claude-code`

## `weaviate`
role=platform · exec=hybrid · setup=medium · mcp=False · prov=— · tags=vector-db,rag,go,docker

**Qué es:** Base de datos vectorial nativa de la nube que guarda objetos y vectores, con búsqueda híbrida, filtros, RAG y vectorización integrada.
**Stack:** Go, Dockerfile, docker-compose.yml, go.mod, pyproject.toml
**Acceso y costes:**
- API de IA: API de IA opcional. El proyecto describe rutas locales y remotas. Las funciones seleccionadas determinan modelos, credenciales y consumos.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: Modelos locales documentados. Existe una ruta local documentada. Revisa qué componentes cubre: no equivale a ejecutar todas las funciones sin servicios remotos.
- Coste: El coste depende del proveedor o la ruta. La ruta local consume recursos del equipo; las APIs y servicios remotos aplican sus cuotas o tarifas. Una integración de suscripción, cuando esté documentada, consume los límites de ese plan.
- Equipo: Memoria y GPU según el modelo. Comprueba sistema operativo, memoria, disco y dependencias de la distribución elegida.
**Repo:** https://github.com/weaviate/weaviate

**Instalación** [+]:

```
pip install -U weaviate-client
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: montar la búsqueda semántica con filtros de un catálogo o base documental; servir la recuperación de un sistema RAG con búsqueda híbrida
**Evita si:** no quieres mantener un servidor, sus copias de seguridad y sus actualizaciones
**Primera prueba propuesta:** Arranca Weaviate con el Docker Compose del quickstart local, crea una colección y busca con el cliente de Python.
**Qué comprobar:** La consulta híbrida devuelve objetos ordenados por relevancia con sus propiedades.
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `langchain`, `llama-index`, `ollama`, `claude-code`
**Alternativas (elige una):** `qdrant`, `milvus`
