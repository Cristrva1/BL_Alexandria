# 22. Infraestructura, despliegue y herramientas para agentes — detalle de repos

> Abre este archivo SOLO si tienes finalistas en esta categoría.
> Cada entrada: desc, stack, instalación, choose/avoid, combina/compite.

## `a2a`
role=directory · exec=local · setup=medium · mcp=False · prov=— · tags=agentes,interoperabilidad,protocolo,Python

**Qué es:** Define un protocolo abierto para que agentes de aplicaciones distintas se descubran, intercambien mensajes y comuniquen el estado de sus tareas.
**Stack:** Shell
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La demostración devuelve un texto fijo sin credenciales ni llamadas a un proveedor de IA. Cada agente real decide cómo genera su respuesta.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. El ejemplo no carga modelos. Un agente implementado detrás del protocolo puede elegir su motor.
- Coste: Sin pago a un modelo en la ruta básica. La especificación, el SDK y la prueba local se pueden usar gratis. Un agente externo o su alojamiento pueden tener costes propios.
- Equipo: Equipo normal; revisar dependencias. Python 3.10 o posterior, dos terminales y puerto local 9999 libre. La demostración no usa GPU.
**Repo:** https://github.com/a2aproject/A2A

**Instalación** [+]:

```
python __main__.py
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Enviar un mensaje de prueba desde un cliente local a un agente que confirma que lo recibió.; Consultar la tarjeta y el estado de un agente ficticio que genera un resumen de un catálogo.
**Evita si:** Si tu aplicación solo necesita ejecutar herramientas desde un cliente, empieza por un servidor MCP.
**Primera prueba propuesta:** Arranca el servidor Hello World y ejecuta el cliente del ejemplo en otra terminal.
**Qué comprobar:** El cliente muestra la tarjeta Hello World Agent y el resultado de la tarea con el texto enviado
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `adk-python`, `langgraph`, `fastmcp`

## `agent-desktop`
role=app · exec=local · setup=medium · mcp=True · prov=— · tags=infra,accessibility,accessibility-api,ai-agents,automation,cli,computer-use,computer-use-agent

**Qué es:** CLI y biblioteca que permiten a un agente leer el árbol de accesibilidad y operar aplicaciones de escritorio.
**Stack:** Node; permisos de accesibilidad del sistema; cliente de agente opcional
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. El CLI y MCP no necesitan un LLM propio; el agente que los controle usa su modelo o plan
- Claude Code: Herramienta MCP para el agente
- Codex: Herramienta MCP para el agente
- Antigravity: Herramienta MCP para el agente
- Modelos locales: La función básica no necesita un modelo. Ofrece skills portables y MCP stdio; algunas órdenes de teclas o botones mantenidos se rechazan hasta disponer de daemon de liberación
- Coste: Sin pago a un modelo en la ruta básica. El CLI y MCP no necesitan un LLM propio; el agente que los controle usa su modelo o plan
- Equipo: Preparación según la ruta elegida. Node; permisos de accesibilidad del sistema; cliente de agente opcional
**Repo:** https://github.com/vercel-labs/agent-desktop

**Instalación** [+]:

```
npm install -g agent-desktop
agent-desktop status                # platform, permissions, supported surfaces
agent-desktop permissions --guide   # macOS: walks you through the Accessibility grant
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Inspeccionar una app de escritorio propia; Preparar una prueba de interfaz
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Ejecuta status y permissions --guide y obtén una captura de una ventana de prueba sin pulsar controles
**Qué comprobar:** Puedes comprobar plataforma, permisos y referencias de accesibilidad
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `claude-code`, `codex`, `playwright-mcp`

## `agent-protocol`
role=directory · exec=local · setup=easy · mcp=False · prov=— · tags=agents,python

**Qué es:** Especificación de LangChain para exponer cualquier agente con una API estándar de ejecuciones, hilos y estado.
**Stack:** Navegador; nociones de HTTP
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. Leer la especificación no consume API de IA; una implementación y su alojamiento tienen costes propios
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. Es una especificación de API y no MCP ni un servidor instalable; los bloques Hurl ilustran peticiones y no son comandos de terminal normales
- Coste: Sin pago a un modelo en la ruta básica. Leer la especificación no consume API de IA; una implementación y su alojamiento tienen costes propios
- Equipo: Preparación según la ruta elegida. Navegador; nociones de HTTP
**Repo:** https://github.com/langchain-ai/agent-protocol

**Instalación** [?]:

```
Consultar el material original; elegir un ejemplo antes de instalar.
```

_Una referencia no se instala como un servicio único._

**Elige si:** Tu objetivo encaja con estos ejemplos: Diseñar una API de agentes; Comparar protocolos antes de implementar
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Lee las rutas threads y runs y dibuja cómo una aplicación inicia y consulta una ejecución
**Qué comprobar:** Puedes distinguir estado del hilo y ejecución del agente
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `langgraph`, `langgraphjs`, `deepagents`

## `agent-substrate`
role=platform · exec=local · setup=heavy · mcp=False · prov=—

**Qué es:** Aloja tareas con estado en Kubernetes y permite probar cómo se suspenden y reanudan dentro de entornos separados.
**Stack:** Go, go.mod
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La primera prueba no llama a un modelo de IA.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. La función descrita no depende de un modelo de IA.
- Coste: El coste depende del proveedor o la ruta. El ejemplo Counter no usa modelos, suscripciones de IA ni claves de proveedor. Kubernetes gestionado, almacenamiento y modelos de otras cargas se pagan aparte.
- Equipo: Preparación según la ruta elegida. Go, kubectl, Docker y un equipo capaz de ejecutar un clúster local de kind.
**Repo:** https://github.com/agent-substrate/substrate

**Instalación** [?]:

```
Seguir la instalación original: https://github.com/agent-substrate/substrate/blob/20778a6dbb01f13024642851bb592bf67c9fec05/docs/get-started/quickstart.md
```

_No se adivina el paquete ni se ejecuta un despliegue por el nombre del repo._

**Elige si:** Tu objetivo encaja con estos ejemplos: Comparar dos llamadas al contador de demostración.; Estudiar en un clúster de prueba qué datos se guardan cuando una tarea se suspende.
**Evita si:** no quieres mantener un servidor, sus copias de seguridad y sus actualizaciones
**Primera prueba propuesta:** Despliega el contador oficial sin cuentas de nube ni secretos reales y haz dos consultas mediante su proxy local.
**Qué comprobar:** El contador aumenta y responde de nuevo tras reanudar la tarea, con el estado de prueba conservado.
Revisión documental individual; instalación no ejecutada por Alexandría.

## `appwrite`
role=platform · exec=local · setup=medium · mcp=True · prov=— · tags=backend,self-hosted,docker,mcp

**Qué es:** Plataforma de backend abierta orientada a agentes y desarrolladores: autenticación, bases de datos, almacenamiento, funciones, mensajería, tiempo real y hosting, con MCP.
**Stack:** TypeScript, Cargo.toml, Dockerfile, composer.json, docker-compose.yml, package.json
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La función básica es software o material que no necesita llamar a un modelo de IA.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. La función básica no depende de un modelo de lenguaje. No se presenta como un asistente de IA autónomo.
- Coste: Sin pago a un modelo en la ruta básica. No exige consumo de un modelo en esa ruta. Revisar licencia, alojamiento, cuentas y servicios externos.
- Equipo: Equipo normal; revisar dependencias. Comprueba sistema operativo, memoria, disco y dependencias de la distribución elegida.
**Repo:** https://github.com/appwrite/appwrite

**Instalación** [+]:

```
docker run -it --rm --publish 127.0.0.1:20080:20080 --volume /var/run/docker.sock:/var/run/docker.sock --volume "$(pwd)"/appwrite:/usr/src/code/appwrite:rw --entrypoint="install" appwrite/appwrite:2.7.2
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: dar backend completo a una app web o móvil sin escribir servidor; dejar que un agente de código opere un proyecto de backend vía MCP
**Evita si:** no quieres mantener un servidor, sus copias de seguridad y sus actualizaciones
**Primera prueba propuesta:** Lanza Appwrite con el `docker run` del README, crea un proyecto y un usuario de prueba.
**Qué comprobar:** El panel muestra el proyecto con autenticación y base de datos listas.
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `claude-code`, `codex`, `coolify`
**Alternativas (elige una):** `supabase`

## `caddy`
role=platform · exec=local · setup=easy · mcp=False · prov=— · tags=web,go,self-hosted,server

**Qué es:** Servidor web y proxy inverso extensible con HTTPS automático por defecto, configurable con Caddyfile o JSON y API.
**Stack:** Go, go.mod
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La función básica es software o material que no necesita llamar a un modelo de IA.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. La función básica no depende de un modelo de lenguaje. No se presenta como un asistente de IA autónomo.
- Coste: Sin pago a un modelo en la ruta básica. No exige consumo de un modelo en esa ruta. Revisar licencia, alojamiento, cuentas y servicios externos.
- Equipo: Equipo normal; revisar dependencias. Comprueba sistema operativo, memoria, disco y dependencias de la distribución elegida.
**Repo:** https://github.com/caddyserver/caddy

**Instalación** [+]:

```
git clone "https://github.com/caddyserver/caddy.git"
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: publicar tus servicios autoalojados con HTTPS sin gestionar certificados; servir una web estática o hacer de proxy inverso con pocas líneas
**Evita si:** no quieres mantener un servidor, sus copias de seguridad y sus actualizaciones
**Primera prueba propuesta:** Instala Caddy y ejecuta `caddy reverse-proxy --from localhost:8443 --to localhost:8080` sobre un servicio local.
**Qué comprobar:** Caddy sirve el servicio por HTTPS con un certificado local automático.
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `coolify`, `uptime-kuma`, `headscale`, `frp`, `synapse`, `wg-easy`
**Alternativas (elige una):** `traefik`

## `casaos`
role=platform · exec=local · setup=heavy · mcp=False · prov=— · tags=infraestructura,server,go

**Qué es:** Entorno para administrar un servidor personal, instalar aplicaciones y organizar servicios y archivos domésticos.
**Stack:** Servidor Linux compatible; disco y red; respaldo del equipo antes de instalar
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. No necesita API de IA; equipo, discos y energía se pagan aparte
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. La instalación modifica el servidor y debe seguir requisitos del autor; las apps de su catálogo tienen condiciones independientes
- Coste: Sin pago a un modelo en la ruta básica. No necesita API de IA; equipo, discos y energía se pagan aparte
- Equipo: Preparación según la ruta elegida. Servidor Linux compatible; disco y red; respaldo del equipo antes de instalar
**Repo:** https://github.com/IceWhaleTech/CasaOS

**Instalación** [+]:

```
wget -qO- https://get.casaos.io | sudo bash
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Organizar servicios domésticos; Explorar un servidor personal
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Consulta compatibilidad y prueba el panel en un equipo de laboratorio antes de instalar apps
**Qué comprobar:** Puedes identificar almacenamiento y una app de prueba
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `nextcloud-server`, `adguardhome`, `activepieces`, `masterdnsvpn`
**Alternativas (elige una):** `coolify`

## `claude-task-master`
role=app · exec=hybrid · setup=medium · mcp=True · prov=— · tags=infra,agent,javascript

**Qué es:** Sistema de gestión de tareas con IA que prepara y organiza trabajo de desarrollo mediante CLI y servidor MCP.
**Stack:** Node; cliente MCP; proveedor o CLI Claude Code/Codex configurado; PRD ficticio
**Acceso y costes:**
- API de IA: API de IA opcional. Admite proveedores API y rutas por CLI Claude Code o Codex con sus cuentas; investigación y fallback pueden usar otros proveedores
- Claude Code: Integración documentada por el proyecto
- Codex: Integración documentada por el proyecto
- Antigravity: Herramienta MCP para el agente
- Modelos locales: Modelo local no documentado. Ofrece MCP estándar para el cliente y backends específicos para el modelo; un campo OLLAMA_API_KEY no basta para asegurar inferencia local sin comprobar la configuración
- Coste: El coste depende del proveedor o la ruta. Admite proveedores API y rutas por CLI Claude Code o Codex con sus cuentas; investigación y fallback pueden usar otros proveedores
- Equipo: Preparación según la ruta elegida. Node; cliente MCP; proveedor o CLI Claude Code/Codex configurado; PRD ficticio
**Repo:** https://github.com/eyaltoledano/claude-task-master

**Instalación** [+]:

```
claude mcp add taskmaster-ai -- npx -y task-master-ai
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Descomponer un proyecto web; Revisar orden y dependencias de tareas
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Convierte una especificación corta de prueba en tareas y revisa dependencias antes de ejecutarlas
**Qué comprobar:** Puedes rastrear cada tarea a un requisito
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `claude-code`, `codex`, `opencode`
**Alternativas (elige una):** `spec-kit`

## `composio`
role=platform · exec=cloud · setup=easy · mcp=True · prov=openai,anthropic,mcp · tags=agents,mcp,automation,typescript

**Qué es:** Plataforma de integraciones con autenticación gestionada para que tus agentes actúen en apps reales.
**Stack:** Cuenta Composio; CLI o SDK; cuenta externa de prueba
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La conexión no necesita un LLM propio en su ruta básica; Composio requiere autenticación y su servicio y apps externas tienen condiciones de uso
- Claude Code: Integración documentada por el proyecto
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. El CLI ofrece una superficie local para Claude Code; el SDK de Claude Agent no equivale a incluir créditos o plan de Claude Code
- Coste: Consumo de APIs o servicios. La conexión no necesita un LLM propio en su ruta básica; Composio requiere autenticación y su servicio y apps externas tienen condiciones de uso
- Equipo: Preparación según la ruta elegida. Cuenta Composio; CLI o SDK; cuenta externa de prueba
**Repo:** https://github.com/ComposioHQ/composio

**Instalación** [+]:

```
npm install @composio/core @composio/openai-agents @openai/agents
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Conectar un agente a un CRM; Explorar herramientas de consulta de un servicio
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Busca una herramienta de consulta y revisa sus permisos antes de enlazar una cuenta
**Qué comprobar:** Puedes identificar acción, aplicación y alcance de autorización
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `openai-agents-python`, `langgraph`, `mastra`, `claude-code`, `awesome-claude-skills`, `openbot`

## `computer-use-preview`
role=runtime · exec=cloud · setup=medium · mcp=False · prov=google · tags=browser,agents,python

**Qué es:** Implementación de referencia de Google para que Gemini vea la pantalla y opere interfaces web.
**Stack:** Python; navegador y dependencias; Gemini Developer API o Vertex AI; entorno de prueba
**Acceso y costes:**
- API de IA: API de IA necesaria. Requiere Gemini API o Vertex con sus credenciales y consumo; no lo cubre por defecto una suscripción de un agente de código
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: Modelo local no documentado. Es una implementación de referencia y no un servidor genérico que se instala automáticamente en Claude Code, Codex o Antigravity
- Coste: Consumo de APIs o servicios. Requiere Gemini API o Vertex con sus credenciales y consumo; no lo cubre por defecto una suscripción de un agente de código
- Equipo: Preparación según la ruta elegida. Python; navegador y dependencias; Gemini Developer API o Vertex AI; entorno de prueba
**Repo:** https://github.com/google-gemini/computer-use-preview

**Instalación** [+]:

```
git clone https://github.com/google-gemini/computer-use-preview.git
cd computer-use-preview

python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Estudiar automatización visual de navegador; Evaluar tareas de formularios ficticios
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Usa una página de prueba y solicita localizar un elemento sin cuentas personales ni acciones reales
**Qué comprobar:** Puedes comparar la captura y la acción propuesta
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `playwright`, `sandbox`, `e2b`
**Alternativas (elige una):** `browser-use`, `skyvern`

## `coolify`
role=platform · exec=local · setup=heavy · mcp=False · prov=— · tags=infraestructura,server,php

**Qué es:** Plataforma autoalojada para desplegar aplicaciones, sitios, bases de datos y otros servicios en servidores propios.
**Stack:** Servidor compatible; Docker; dominio opcional; aplicación de prueba
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. Self-host abierto requiere servidores y mantenimiento; Cloud es un servicio de pago separado
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. Un patrocinador que menciona Claude Code no acredita una integración del producto con ese agente
- Coste: El coste depende del proveedor o la ruta. Self-host abierto requiere servidores y mantenimiento; Cloud es un servicio de pago separado
- Equipo: Preparación según la ruta elegida. Servidor compatible; Docker; dominio opcional; aplicación de prueba
**Repo:** https://github.com/coollabsio/coolify

**Instalación** [+]:

```
curl -fsSL https://cdn.coollabs.io/coolify/install.sh | bash
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Alojar una demo web; Administrar despliegues en servidor propio
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Despliega una página estática de prueba y revisa logs antes de añadir bases de datos reales
**Qué comprobar:** Puedes abrir el sitio y reconocer su servicio y registros
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `supabase`, `activepieces`, `windmill`, `freedomain`
**Alternativas (elige una):** `casaos`, `dokploy`

## `dokploy`
role=platform · exec=local · setup=medium · mcp=False · prov=— · tags=self-hosted,paas,typescript,docker

**Qué es:** Plataforma como servicio autoalojada, alternativa a Vercel, Netlify y Heroku, para desplegar aplicaciones y bases de datos con Docker y Traefik.
**Stack:** TypeScript, Dockerfile, package.json
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La función básica es software o material que no necesita llamar a un modelo de IA.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. La función básica no depende de un modelo de lenguaje. No se presenta como un asistente de IA autónomo.
- Coste: Sin pago a un modelo en la ruta básica. No exige consumo de un modelo en esa ruta. Revisar licencia, alojamiento, cuentas y servicios externos.
- Equipo: Equipo normal; revisar dependencias. Comprueba sistema operativo, memoria, disco y dependencias de la distribución elegida.
**Repo:** https://github.com/Dokploy/dokploy

**Instalación** [+]:

```
curl -sSL https://dokploy.com/install.sh | bash
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: desplegar tus aplicaciones y bases de datos en un VPS propio con interfaz web; levantar con un clic plantillas como Plausible o Cal.com
**Evita si:** no quieres mantener un servidor, sus copias de seguridad y sus actualizaciones
**Primera prueba propuesta:** En un VPS de pruebas ejecuta el instalador oficial (`curl -sSL https://dokploy.com/install.sh | bash`) y despliega una aplicación de ejemplo.
**Qué comprobar:** La aplicación queda accesible a través de Traefik desde el panel.
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `traefik`, `uptime-kuma`, `supabase`
**Alternativas (elige una):** `coolify`

## `e2b`
role=platform · exec=cloud · setup=easy · mcp=False · prov=— · tags=agents,security,python

**Qué es:** Sandboxes aislados en la nube para que tus agentes ejecuten código y usen herramientas.
**Stack:** Node o Python; cuenta E2B y clave; presupuesto de sandbox
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. No necesita API de IA para crear el entorno pero sí clave del servicio E2B; cómputo y tiempo del sandbox se facturan según plan
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. Instalar el SDK no aloja todo E2B en tu equipo ni incluye un modelo de IA
- Coste: Consumo de APIs o servicios. No necesita API de IA para crear el entorno pero sí clave del servicio E2B; cómputo y tiempo del sandbox se facturan según plan
- Equipo: Preparación según la ruta elegida. Node o Python; cuenta E2B y clave; presupuesto de sandbox
**Repo:** https://github.com/e2b-dev/E2B

**Instalación** [+]:

```
npm i e2b
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Ejecutar código aislado de una app; Preparar un entorno temporal para un agente
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Crea un sandbox de prueba, ejecuta una operación de texto inocua y ciérralo
**Qué comprobar:** Puedes revisar resultado y ciclo de vida del sandbox
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `smolagents`, `open-swe`, `computer-use-preview`
**Alternativas (elige una):** `sandbox`

## `free-for-dev`
role=directory · exec=cloud · setup=easy · mcp=False · prov=— · tags=recursos,awesome-list,free-for-developers,html

**Qué es:** Directorio de servicios de infraestructura y desarrollo que ofrecen planes o niveles gratuitos.
**Stack:** Navegador; necesidad y presupuesto
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La lista no cobra API; los proveedores cambian sus cuotas y pueden pedir tarjeta o cobrar excesos
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. Es un directorio de servicios as-a-Service, no software autoalojado ni una garantía permanente de gratuidad
- Coste: Sin pago a un modelo en la ruta básica. La lista no cobra API; los proveedores cambian sus cuotas y pueden pedir tarjeta o cobrar excesos
- Equipo: Preparación según la ruta elegida. Navegador; necesidad y presupuesto
**Repo:** https://github.com/ripienaar/free-for-dev

**Instalación** [?]:

```
Consultar el material original; elegir un ejemplo antes de instalar.
```

_Una referencia no se instala como un servicio único._

**Elige si:** Tu objetivo encaja con estos ejemplos: Encontrar infraestructura para una demo; Comparar niveles gratuitos
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Elige un servicio de alojamiento y comprueba sus límites y condiciones en la web del proveedor antes de crear una cuenta
**Qué comprobar:** Puedes distinguir plan gratuito, cuotas y extras de pago
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `freedomain`, `supabase`, `coolify`, `masterdnsvpn`

## `freedomain`
role=directory · exec=cloud · setup=easy · mcp=False · prov=— · tags=recursos,digitalplat,dns,dns-tutorial,documentation,domain,domain-platform,domain-registration

**Qué es:** Recursos de registro de dominios y aprendizaje práctico de DNS publicados por DigitalPlat.
**Stack:** Navegador; nombre de dominio de prueba
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. El recurso describe opciones gratuitas sujetas a políticas, disponibilidad y elegibilidad; alojamiento no está incluido
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. No se instala un dominio con este README ni se promete disponibilidad o renovación perpetua de cualquier nombre
- Coste: Sin pago a un modelo en la ruta básica. El recurso describe opciones gratuitas sujetas a políticas, disponibilidad y elegibilidad; alojamiento no está incluido
- Equipo: Preparación según la ruta elegida. Navegador; nombre de dominio de prueba
**Repo:** https://github.com/DigitalPlatDev/FreeDomain

**Instalación** [?]:

```
Consultar el material original; elegir un ejemplo antes de instalar.
```

_Una referencia no se instala como un servicio único._

**Elige si:** quieres aprender qué registros DNS necesitas y cómo comprobar las condiciones de un dominio de prueba
**Evita si:** la continuidad del servicio exige garantías de disponibilidad, control y renovación del nombre
**Primera prueba propuesta:** Lee las condiciones de registro y dibuja registros DNS para un sitio ficticio sin cambiar dominios activos
**Qué comprobar:** Puedes distinguir registro, DNS y alojamiento
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `coolify`, `free-for-dev`, `masterdnsvpn`

## `frp`
role=app · exec=local · setup=medium · mcp=False · prov=— · tags=network,go,self-hosted,cli

**Qué es:** Proxy inverso rápido para exponer servidores locales detrás de NAT o cortafuegos a internet, con TCP, UDP, HTTP, HTTPS y modo P2P.
**Stack:** Go, go.mod
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La función básica es software o material que no necesita llamar a un modelo de IA.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. La función básica no depende de un modelo de lenguaje. No se presenta como un asistente de IA autónomo.
- Coste: Sin pago a un modelo en la ruta básica. No exige consumo de un modelo en esa ruta. Revisar licencia, alojamiento, cuentas y servicios externos.
- Equipo: Equipo normal; revisar dependencias. Comprueba sistema operativo, memoria, disco y dependencias de la distribución elegida.
**Repo:** https://github.com/fatedier/frp

**Instalación** [?]:

```
Seguir la instalación original: https://github.com/fatedier/frp/blob/dev/README.md
```

_No se adivina el paquete ni se ejecuta un despliegue por el nombre del repo._

**Elige si:** Tu objetivo encaja con estos ejemplos: acceder por SSH a un equipo de casa detrás de NAT; publicar temporalmente un servicio web local usando tu propio VPS
**Evita si:** necesitas una instalación sin cuentas ni dependencias adicionales
**Primera prueba propuesta:** En un VPS propio arranca frps y en tu equipo frpc con un proxy TCP para SSH, siguiendo el ejemplo del README.
**Qué comprobar:** Puedes conectar por SSH al equipo local a través del puerto del VPS.
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `caddy`, `uptime-kuma`, `home-assistant`

## `headscale`
role=platform · exec=local · setup=medium · mcp=False · prov=— · tags=network,go,self-hosted,vpn

**Qué es:** Implementación abierta y autoalojada del servidor de control de Tailscale para crear tu propia red privada WireGuard con los clientes oficiales.
**Stack:** Go, go.mod
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La función básica es software o material que no necesita llamar a un modelo de IA.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. La función básica no depende de un modelo de lenguaje. No se presenta como un asistente de IA autónomo.
- Coste: Sin pago a un modelo en la ruta básica. No exige consumo de un modelo en esa ruta. Revisar licencia, alojamiento, cuentas y servicios externos.
- Equipo: Equipo normal; revisar dependencias. Comprueba sistema operativo, memoria, disco y dependencias de la distribución elegida.
**Repo:** https://github.com/juanfont/headscale

**Instalación** [?]:

```
Seguir la instalación original: https://github.com/juanfont/headscale/blob/main/README.md
```

_No se adivina el paquete ni se ejecuta un despliegue por el nombre del repo._

**Elige si:** Tu objetivo encaja con estos ejemplos: conectar tus equipos y servidores en una red privada sin depender del servicio de Tailscale; dar acceso remoto a una red doméstica o de laboratorio
**Evita si:** no quieres mantener un servidor, sus copias de seguridad y sus actualizaciones
**Primera prueba propuesta:** Instala Headscale en un servidor siguiendo su documentación, crea un usuario y registra un cliente de Tailscale con `--login-server`.
**Qué comprobar:** El dispositivo aparece en `headscale nodes list` y alcanza a otros nodos.
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `caddy`, `grafana`, `uptime-kuma`
**Alternativas (elige una):** `netbird`

## `kiri`
role=app · exec=local · setup=medium · mcp=False · prov=—

**Qué es:** Ejecuta contenedores de desarrollo y permite verlos desde una aplicación de escritorio que crea su propio contexto de Docker.
**Stack:** Rust, Cargo.toml
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La primera prueba no llama a un modelo de IA.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. La función descrita no depende de un modelo de IA.
- Coste: El coste depende del proveedor o la ruta. Código Apache-2.0. El uso local no llama a ningún modelo; almacenamiento, hardware y opciones remotas se evalúan aparte.
- Equipo: Preparación según la ruta elegida. En Windows requiere WSL 2; en macOS, macOS 14 o posterior según el README; en Linux, la distribución indicada por el proyecto.
**Repo:** https://github.com/libracoder/kiri

**Instalación** [?]:

```
Seguir la instalación original: https://github.com/libracoder/kiri/releases/tag/v0.2.2
```

_No se adivina el paquete ni se ejecuta un despliegue por el nombre del repo._

**Elige si:** Tu objetivo encaja con estos ejemplos: Arrancar un contenedor de demostración sin montar carpetas personales.; Comprobar que un proyecto de ejemplo usa el contexto de Kiri en lugar del de Docker habitual.
**Evita si:** necesitas una instalación sin cuentas ni dependencias adicionales
**Primera prueba propuesta:** En un equipo o entorno de prueba, ejecuta un contenedor de imagen conocida, sin montar archivos del anfitrión ni activar túneles.
**Qué comprobar:** La salida del contenedor es visible y el contexto seleccionado sigue siendo el de Kiri.
Revisión documental individual; instalación no ejecutada por Alexandría.

## `libretranslate`
role=platform · exec=local · setup=medium · mcp=True · prov=local · tags=traducción,argos,autoalojado

**Qué es:** Traduce texto con una interfaz web y una API que puedes alojar en tu equipo usando modelos de traducción de Argos.
**Stack:** Python, docker-compose.yml, pyproject.toml
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La instancia propia no necesita clave de un proveedor de IA. El servicio alojado sí exige su propia clave para integrar la API.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: Modelos locales documentados. Argos ejecuta los modelos de traducción en la instancia; estos no son un chat ni un LLM de propósito general.
- Coste: El coste depende del proveedor o la ruta. Código AGPL-3.0 y consumo de tu equipo al autoalojar; alojamiento y API gestionada tienen condiciones propias.
- Equipo: Preparación según la ruta elegida. CPU y disco para modelos de idiomas. La aceleración CUDA es una opción distinta.
- Otras rutas: MCP oficial documentado para Claude y OpenCode. Revisa el endpoint: el ejemplo apunta al servicio alojado.
**Repo:** https://github.com/LibreTranslate/LibreTranslate

**Instalación** [+]:

```
pip install libretranslate
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Traducir un borrador de una ficha entre español e inglés sin enviarla a un proveedor de LLM.; Conectar una aplicación interna a una instancia de traducción administrada por tu equipo.
**Evita si:** no quieres mantener un servidor, sus copias de seguridad y sus actualizaciones
**Primera prueba propuesta:** Abre la interfaz de una instancia local, elige inglés a español y escribe «Good morning».
**Qué comprobar:** La interfaz muestra la traducción al español; el navegador sigue conectado a tu propia instancia.
Revisión documental individual; instalación no ejecutada por Alexandría.

## `masterdnsvpn`
role=app · exec=hybrid · setup=medium · mcp=False · prov=— · tags=redes,dns,dns-client,dns-proxy,dns-server,dns-tunnel,dns-tunneling,dnstt

**Qué es:** Implementación en Go de un túnel que transporta tráfico TCP mediante consultas y respuestas DNS.
**Stack:** Servidor y dominio propios; control DNS; cliente compatible; red de laboratorio
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. No usa IA; servidor, dominio y ancho de banda tienen costes propios
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. Es un túnel DNS con requisitos de red y no una app de IA; velocidad y resistencia a pérdida dependen de la red y de los resolvers
- Coste: Sin pago a un modelo en la ruta básica. No usa IA; servidor, dominio y ancho de banda tienen costes propios
- Equipo: Preparación según la ruta elegida. Servidor y dominio propios; control DNS; cliente compatible; red de laboratorio
**Repo:** https://github.com/masterking32/MasterDnsVPN

**Instalación** [+]:

```
docker run -d --name masterdnsvpn --restart unless-stopped -e DOMAIN=v.example.com -v $(pwd)/data:/data -p 53:53/tcp -p 53:53/udp ghcr.io/masterking32/masterdnsvpn:latest
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Estudiar transporte sobre DNS; Probar conectividad en un laboratorio
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Revisa la delegación DNS y prepara una prueba entre equipos propios antes de sustituir una conexión habitual
**Qué comprobar:** Puedes identificar servidor, resolver y túnel y comprobar conectividad básica
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `freedomain`, `free-for-dev`, `casaos`

## `nemoclaw`
role=platform · exec=hybrid · setup=heavy · mcp=False · prov=— · tags=agents,security,typescript

**Qué es:** Stack de referencia de NVIDIA para ejecutar agentes como OpenClaw o Hermes de forma más segura en sandboxes.
**Stack:** Plataforma compatible según prerequisites; OpenShell; agente y proveedor
**Acceso y costes:**
- API de IA: Depende de la ruta elegida. Infraestructura e inferencia gestionada tienen requisitos y costes propios; no incluye acceso universal gratuito
- Claude Code: Referencia para la herramienta; no es una integración
- Codex: Referencia para la herramienta; no es una integración
- Antigravity: Integración no documentada
- Modelos locales: Modelo local no documentado. El prompt para que Claude Code o Codex ayude a instalar es una guía de instalación asistida y no una integración runtime de sus planes
- Coste: El coste depende del proveedor o la ruta. Infraestructura e inferencia gestionada tienen requisitos y costes propios; no incluye acceso universal gratuito
- Equipo: Preparación según la ruta elegida. Plataforma compatible según prerequisites; OpenShell; agente y proveedor
**Repo:** https://github.com/NVIDIA/NemoClaw

**Instalación** [+]:

```
curl -fsSL https://www.nvidia.com/nemoclaw.sh | bash
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Estudiar aislamiento para OpenClaw; Comparar políticas de ejecución de agentes
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Lee los requisitos y prueba la política con una tarea de consulta en un entorno descartable
**Qué comprobar:** Puedes identificar los permisos de archivos, red e inferencia configurados
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `openclaw`, `hermes-agent`, `deepagents`, `nemotron`
**Alternativas (elige una):** `sandbox`

## `netbird`
role=platform · exec=local · setup=medium · mcp=False · prov=— · tags=network,go,self-hosted,vpn

**Qué es:** Red privada superpuesta basada en WireGuard con SSO, MFA y control de acceso granular, autoalojable o en la nube.
**Stack:** Go, go.mod
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La función básica es software o material que no necesita llamar a un modelo de IA.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. La función básica no depende de un modelo de lenguaje. No se presenta como un asistente de IA autónomo.
- Coste: Sin pago a un modelo en la ruta básica. No exige consumo de un modelo en esa ruta. Revisar licencia, alojamiento, cuentas y servicios externos.
- Equipo: Equipo normal; revisar dependencias. Comprueba sistema operativo, memoria, disco y dependencias de la distribución elegida.
**Repo:** https://github.com/netbirdio/netbird

**Instalación** [+]:

```
curl -fsSL https://pkgs.netbird.io/install.sh | sh
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: conectar servidores y equipos remotos sin abrir puertos; dar acceso a la red interna con SSO y políticas por grupo
**Evita si:** no quieres mantener un servidor, sus copias de seguridad y sus actualizaciones
**Primera prueba propuesta:** Sigue la guía de autoalojamiento rápido de NetBird en un VPS y conecta dos dispositivos con el cliente.
**Qué comprobar:** Ambos dispositivos aparecen en el panel y se alcanzan por la red privada.
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `grafana`, `uptime-kuma`, `coolify`
**Alternativas (elige una):** `headscale`

## `nodeterm`
role=app · exec=local · setup=medium · mcp=False · prov=— · tags=infra,adhd,agent-orchestration,ai-agents,canvas,claude-code,codex,coding-agents

**Qué es:** Gestor visual de terminales y sesiones de agentes sobre un lienzo de nodos con organización por proyecto.
**Stack:** macOS o Linux; tmux según ruta; CLI de agente autenticado
**Acceso y costes:**
- API de IA: API de IA opcional. El gestor usa cuentas de los agentes; dictado local Whisper y funciones AI opcionales tienen requisitos separados
- Claude Code: Integración documentada por el proyecto
- Codex: Integración documentada por el proyecto
- Antigravity: Integración documentada por el proyecto
- Modelos locales: Modelos locales documentados. Documenta Claude Code, Codex y Antigravity; la licencia BUSL-1.1 y sus límites no deben presentarse como MIT sin restricciones; local aquí incluye dictado, no todo agente
- Coste: El coste depende del proveedor o la ruta. El gestor usa cuentas de los agentes; dictado local Whisper y funciones AI opcionales tienen requisitos separados
- Equipo: Preparación según la ruta elegida. macOS o Linux; tmux según ruta; CLI de agente autenticado
**Repo:** https://github.com/eneskirca/nodeterm

**Instalación** [+]:

```
brew install --cask nodeterm
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Organizar varias sesiones de código; Asociar sesiones con worktrees
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Crea un terminal y un nodo de agente para explicar una carpeta de prueba
**Qué comprobar:** Puedes ver sesión, terminal y contexto de proyecto
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `claude-code`, `codex`, `opencode`

## `pangolin`
role=platform · exec=hybrid · setup=heavy · mcp=False · prov=—

**Qué es:** Controla qué personas pueden entrar a aplicaciones propias mediante un proxy y reglas de acceso administradas por tu equipo.
**Stack:** TypeScript, Dockerfile, Makefile, compose.yaml, package.json
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La primera prueba no llama a un modelo de IA.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. La función descrita no depende de un modelo de IA.
- Coste: El coste depende del proveedor o la ruta. Community Edition se puede autoalojar sin pagar una licencia comercial por esa edición; VPS, dominio y operación pueden costar. Cloud y Enterprise tienen condiciones aparte. El proxy de prueba no usa IA.
- Equipo: Preparación según la ruta elegida. Servidor Linux de prueba, Docker, configuración de DNS y TLS según la guía, y una cuenta inicial de administración.
**Repo:** https://github.com/fosrl/pangolin

**Instalación** [?]:

```
Seguir la instalación original: https://docs.pangolin.net/self-host/quick-install
```

_No se adivina el paquete ni se ejecuta un despliegue por el nombre del repo._

**Elige si:** Tu objetivo encaja con estos ejemplos: Comprobar el acceso de una cuenta de prueba a una web ficticia.; Comparar qué ven dos cuentas con roles distintos.
**Evita si:** no quieres mantener un servidor, sus copias de seguridad y sus actualizaciones
**Primera prueba propuesta:** Configura un recurso web de ejemplo con autenticación; prueba una cuenta autorizada y otra sin acceso.
**Qué comprobar:** La cuenta autorizada abre la web de ejemplo y a la otra se le deniega el acceso.
Revisión documental individual; instalación no ejecutada por Alexandría.

## `portainer`
role=platform · exec=local · setup=easy · mcp=False · prov=— · tags=containers,go,self-hosted,docker

**Qué es:** Interfaz web ligera para gestionar contenedores en Docker, Swarm, Podman, Kubernetes y ACI (Community Edition).
**Stack:** TypeScript, go.mod, package.json
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La función básica es software o material que no necesita llamar a un modelo de IA.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. La función básica no depende de un modelo de lenguaje. No se presenta como un asistente de IA autónomo.
- Coste: Sin pago a un modelo en la ruta básica. No exige consumo de un modelo en esa ruta. Revisar licencia, alojamiento, cuentas y servicios externos.
- Equipo: Equipo normal; revisar dependencias. Comprueba sistema operativo, memoria, disco y dependencias de la distribución elegida.
**Repo:** https://github.com/portainer/portainer

**Instalación** [?]:

```
Seguir la instalación original: https://github.com/portainer/portainer/blob/release/2.45/README.md
```

_No se adivina el paquete ni se ejecuta un despliegue por el nombre del repo._

**Elige si:** Tu objetivo encaja con estos ejemplos: administrar los contenedores de tu homelab desde el navegador; desplegar stacks de Docker Compose con interfaz gráfica
**Evita si:** no quieres mantener un servidor, sus copias de seguridad y sus actualizaciones
**Primera prueba propuesta:** Despliega Portainer CE con Docker según su guía, crea el usuario administrador y revisa los contenedores locales.
**Qué comprobar:** El panel lista los contenedores con su estado y registros.
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `traefik`, `uptime-kuma`, `wg-easy`

## `sandbox`
role=platform · exec=hybrid · setup=medium · mcp=True · prov=— · tags=agents,automation,python,docker

**Qué es:** Entorno sandbox para agentes que reúne navegador, terminal, archivos, VSCode, Jupyter y MCP en un mismo espacio aislado.
**Stack:** Docker; recursos para navegador; clave de acceso propia; cliente MCP opcional
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. El contenedor básico no necesita LLM; equipo, hosting y modelos del agente se pagan o configuran aparte
- Claude Code: Herramienta MCP para el agente
- Codex: Herramienta MCP para el agente
- Antigravity: Herramienta MCP para el agente
- Modelos locales: La función básica no necesita un modelo. Expone MCP en /mcp; sin SANDBOX_API_KEY los servicios quedan abiertos y el ejemplo usa seccomp unconfined, por lo que no es una garantía absoluta de aislamiento
- Coste: Sin pago a un modelo en la ruta básica. El contenedor básico no necesita LLM; equipo, hosting y modelos del agente se pagan o configuran aparte
- Equipo: Preparación según la ruta elegida. Docker; recursos para navegador; clave de acceso propia; cliente MCP opcional
**Repo:** https://github.com/agent-infra/sandbox

**Instalación** [+]:

```
# Recommended: Enable API Key authentication (protects all services: API, JupyterLab, VNC)
# - Supports three methods: X-AIO-API-Key header, Authorization: Bearer header, ?api_key= query parameter
# - Without SANDBOX_API_KEY, services remain open (backward compatible)
docker run --security-opt seccomp=unconfined --rm -it \
  -e SANDBOX_API_KEY=your-secret-key \
  -p 127.0.0.1:8080:8080 ghcr.io/agent-infra/sandbox:latest
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Probar herramientas de un agente en un contenedor; Consultar una interfaz de navegador aislada
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Arranca el contenedor limitado a loopback y consulta el contexto o una captura antes de ejecutar comandos
**Qué comprobar:** Puedes acceder al entorno autenticado y reconocer navegador, terminal y archivos
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `openhands`, `browser-use`, `deer-flow`, `computer-use-preview`
**Alternativas (elige una):** `nemoclaw`, `e2b`

## `screen-relay`
role=app · exec=local · setup=heavy · mcp=False · prov=—

**Qué es:** Muestra en el navegador un escritorio de prueba para ver una aplicación gráfica sin usar tu escritorio personal.
**Stack:** C++, Dockerfile, Makefile, package.json
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La primera prueba no llama a un modelo de IA.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. La función descrita no depende de un modelo de IA.
- Coste: El coste depende del proveedor o la ruta. El visor local no necesita un modelo; consume memoria y almacenamiento. Una máquina alquilada, Vercel Sandbox o un agente externo se pagan por separado.
- Equipo: Preparación según la ruta elegida. Docker en una máquina de prueba; Node.js 22 o posterior si eliges la CLI npm en vez de la ruta de contenedor.
**Repo:** https://github.com/vercel-labs/screen-relay

**Instalación** [?]:

```
Seguir la instalación original: https://github.com/vercel-labs/screen-relay/blob/47719f164a7b5230369c8219579da3d1d3d9733e/docs/content/docs/docker.mdx
```

_No se adivina el paquete ni se ejecuta un despliegue por el nombre del repo._

**Elige si:** Tu objetivo encaja con estos ejemplos: Mirar la interfaz de una aplicación de prueba en un escritorio vacío.; Capturar una ventana de demostración en un entorno separado.
**Evita si:** necesitas una instalación sin cuentas ni dependencias adicionales
**Primera prueba propuesta:** Abre el visor local con un escritorio vacío. No montes el directorio personal ni conectes cuentas reales.
**Qué comprobar:** El visor muestra el escritorio de prueba en el navegador y deja de estar disponible al cerrar el entorno.
Revisión documental individual; instalación no ejecutada por Alexandría.

## `shepherd`
role=library · exec=local · setup=medium · mcp=False · prov=— · tags=infra,framework,python

**Qué es:** Capa de ejecución que registra acciones y estado de un agente para permitir reproducir, bifurcar y revisar sus recorridos.
**Stack:** Python 3.11+; entorno compatible; Claude CLI solo para ejemplo con modelo
**Acceso y costes:**
- API de IA: API de IA opcional. El ejemplo offline no necesita API; el ejemplo Claude usa suscripción o clave API y el entorno consume recursos
- Claude Code: Integración documentada por el proyecto
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. La reversibilidad afecta al estado capturado por el runtime y no promete deshacer cualquier efecto externo; la demo offline no es un LLM local
- Coste: El coste depende del proveedor o la ruta. El ejemplo offline no necesita API; el ejemplo Claude usa suscripción o clave API y el entorno consume recursos
- Equipo: Preparación según la ruta elegida. Python 3.11+; entorno compatible; Claude CLI solo para ejemplo con modelo
**Repo:** https://github.com/shepherd-agents/shepherd

**Instalación** [+]:

```
pip install shepherd-ai
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Estudiar reproducción de ejecuciones; Comparar una traza con un resultado final
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Empieza por Offline Quickstart para observar una traza reversible sin llamar un modelo
**Qué comprobar:** Puedes inspeccionar estados y bifurcaciones de la demostración
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `claude-code`, `codex`, `opencode`

## `supabase`
role=platform · exec=local · setup=heavy · mcp=True · prov=— · tags=infraestructura,server,typescript

**Qué es:** Plataforma de desarrollo con PostgreSQL, autenticación, almacenamiento y otras funciones de backend para aplicaciones.
**Stack:** Proyecto de prueba o entorno local; cuenta para Cloud; cliente MCP opcional
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La base no exige LLM; Cloud, almacenamiento, cómputo y extras tienen planes y cuotas; self-host requiere infraestructura
- Claude Code: Herramienta MCP para el agente
- Codex: Herramienta MCP para el agente
- Antigravity: Herramienta MCP para el agente
- Modelos locales: La función básica no necesita un modelo. El MCP oficial sirve a clientes compatibles; funciones alojadas, locales y confirmaciones interactivas varían y no deben asumirse idénticas
- Coste: El coste depende del proveedor o la ruta. La base no exige LLM; Cloud, almacenamiento, cómputo y extras tienen planes y cuotas; self-host requiere infraestructura
- Equipo: Preparación según la ruta elegida. Proyecto de prueba o entorno local; cuenta para Cloud; cliente MCP opcional
**Repo:** https://github.com/supabase/supabase

**Instalación** [?]:

```
Seguir la instalación original: https://supabase.com/docs/guides/getting-started
```

_No se adivina el paquete ni se ejecuta un despliegue por el nombre del repo._

**Elige si:** Tu objetivo encaja con estos ejemplos: Preparar un backend para una web; Conectar un agente a un esquema de prueba
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Crea datos ficticios en un proyecto de desarrollo y consulta su estructura con permisos de solo lectura
**Qué comprobar:** Puedes comprobar tablas y acceso sin tocar datos de producción
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `pgvector`, `activepieces`, `coolify`
**Alternativas (elige una):** `appwrite`

## `tailcat`
role=app · exec=hybrid · setup=medium · mcp=False · prov=—

**Qué es:** Conecta dos equipos propios para el intercambio temporal de datos mediante un enlace cifrado entre los extremos.
**Stack:** Go, Makefile, go.mod
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La primera prueba no llama a un modelo de IA.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. La función descrita no depende de un modelo de IA.
- Coste: El coste depende del proveedor o la ruta. Código BSD-3-Clause y sin IA. El proyecto describe relés DERP gratuitos con límites; un relé propio requiere infraestructura.
- Equipo: Preparación según la ruta elegida. Dos equipos propios, una distribución compatible y conectividad entre los extremos o a través del relé.
**Repo:** https://github.com/tailscale/tailcat

**Instalación** [?]:

```
Seguir la instalación original: https://github.com/tailscale/tailcat/blob/15ab9e68bfc6534a61797d7af28cedd42b54a3a5/INSTALL.md
```

_No se adivina el paquete ni se ejecuta un despliegue por el nombre del repo._

**Elige si:** Tu objetivo encaja con estos ejemplos: Enviar una línea de texto ficticio entre dos equipos propios.; Comprobar si un laboratorio de red local consigue una conexión directa o vía relé.
**Evita si:** necesitas una instalación sin cuentas ni dependencias adicionales
**Primera prueba propuesta:** Elige solo el ejemplo de texto entre terminales; cierra ambas instancias tras recibir la línea.
**Qué comprobar:** La misma línea aparece en la otra terminal sin exponer directorios ni servicios.
Revisión documental individual; instalación no ejecutada por Alexandría.

## `traefik`
role=platform · exec=local · setup=medium · mcp=False · prov=— · tags=network,go,self-hosted,server

**Qué es:** Proxy inverso y balanceador de carga dinámico para contenedores y microservicios que se configura automáticamente desde Docker, Kubernetes y otros.
**Stack:** Go, Dockerfile, go.mod
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La función básica es software o material que no necesita llamar a un modelo de IA.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. La función básica no depende de un modelo de lenguaje. No se presenta como un asistente de IA autónomo.
- Coste: Sin pago a un modelo en la ruta básica. No exige consumo de un modelo en esa ruta. Revisar licencia, alojamiento, cuentas y servicios externos.
- Equipo: Equipo normal; revisar dependencias. Comprueba sistema operativo, memoria, disco y dependencias de la distribución elegida.
**Repo:** https://github.com/traefik/traefik

**Instalación** [+]:

```
git clone https://github.com/traefik/traefik
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: publicar contenedores Docker con dominios y HTTPS mediante etiquetas; balancear tráfico entre servicios en Kubernetes
**Evita si:** no quieres mantener un servidor, sus copias de seguridad y sus actualizaciones
**Primera prueba propuesta:** Arranca Traefik con Docker y el proveedor de Docker activado, y lanza un contenedor whoami con etiquetas de ruta.
**Qué comprobar:** El servicio responde en el dominio configurado sin reiniciar Traefik.
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `coolify`, `dokploy`, `crowdsec`, `grafana`, `portainer`, `coraza`
**Alternativas (elige una):** `caddy`

## `uptime-kuma`
role=platform · exec=local · setup=easy · mcp=False · prov=— · tags=monitoring,self-hosted,javascript,docker

**Qué es:** Monitor de disponibilidad autoalojado: comprueba webs y servicios, envía alertas por decenas de servicios de notificación y publica páginas de estado.
**Stack:** JavaScript, compose.yaml, package.json
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La función básica es software o material que no necesita llamar a un modelo de IA.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. La función básica no depende de un modelo de lenguaje. No se presenta como un asistente de IA autónomo.
- Coste: Sin pago a un modelo en la ruta básica. No exige consumo de un modelo en esa ruta. Revisar licencia, alojamiento, cuentas y servicios externos.
- Equipo: Equipo normal; revisar dependencias. Comprueba sistema operativo, memoria, disco y dependencias de la distribución elegida.
**Repo:** https://github.com/louislam/uptime-kuma

**Instalación** [+]:

```
docker run -d --restart=always -p 3001:3001 -v uptime-kuma:/app/data --name uptime-kuma louislam/uptime-kuma:2
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** quieres vigilar la disponibilidad de tus servicios desde un panel que tú administras
**Evita si:** necesitas un servicio gestionado o tu política exige una versión con corrección identificada para el aviso vigente
**Primera prueba propuesta:** Arranca Uptime Kuma con el `docker run` del README, añade un monitor HTTP para una web propia y configura una notificación.
**Qué comprobar:** El panel muestra el monitor en verde y el historial de tiempos de respuesta.
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `grafana`, `coolify`, `caddy`

## `wg-easy`
role=platform · exec=local · setup=easy · mcp=False · prov=— · tags=network,self-hosted,docker,vpn

**Qué es:** Ejecuta una VPN WireGuard con interfaz web para gestionar clientes, códigos QR, estadísticas y 2FA.
**Stack:** TypeScript, Dockerfile, docker-compose.yml, package.json
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La función básica es software o material que no necesita llamar a un modelo de IA.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. La función básica no depende de un modelo de lenguaje. No se presenta como un asistente de IA autónomo.
- Coste: Sin pago a un modelo en la ruta básica. No exige consumo de un modelo en esa ruta. Revisar licencia, alojamiento, cuentas y servicios externos.
- Equipo: Equipo normal; revisar dependencias. Comprueba sistema operativo, memoria, disco y dependencias de la distribución elegida.
**Repo:** https://github.com/wg-easy/wg-easy

**Instalación** [+]:

```
sudo docker compose up / down
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: montar una VPN para acceder a tu red de casa desde el móvil; gestionar clientes de WireGuard sin editar archivos a mano
**Evita si:** no quieres mantener un servidor, sus copias de seguridad y sus actualizaciones
**Primera prueba propuesta:** Despliega wg-easy con Docker Compose según su documentación, crea un cliente y escanea el QR con la app de WireGuard.
**Qué comprobar:** El cliente se conecta y aparece activo en el panel.
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `grafana`, `caddy`, `pi-hole`, `portainer`
