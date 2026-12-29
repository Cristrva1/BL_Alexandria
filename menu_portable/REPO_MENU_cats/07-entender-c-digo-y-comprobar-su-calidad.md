# 7. Entender código y comprobar su calidad — detalle de repos

> Abre este archivo SOLO si tienes finalistas en esta categoría.
> Cada entrada: desc, stack, instalación, choose/avoid, combina/compite.

## `apscheduler`
role=library · exec=local · setup=medium · mcp=False · prov=—

**Qué es:** Programa funciones Python para un horario, un intervalo o una fecha concreta dentro de una aplicación propia.
**Stack:** Python, docker-compose.yml, pyproject.toml
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La primera prueba descrita no llama a un modelo generativo ni exige una clave de IA.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. La función básica no depende de un modelo de lenguaje. No se presenta como un asistente de IA autónomo.
- Coste: Sin pago a un modelo en la ruta básica. Sin pago a un modelo en esta ruta; los recursos, cuentas externas o despliegue elegidos pueden tener costes.
- Equipo: Equipo normal; revisar dependencias. Python y una versión estable 3.x conforme a su guía.
**Repo:** https://github.com/agronholm/apscheduler

**Instalación** [?]:

```
Seguir la instalación original: https://apscheduler.readthedocs.io/en/3.x/userguide.html
```

_No se adivina el paquete ni se ejecuta un despliegue por el nombre del repo._

**Elige si:** tu aplicación sigue en ejecución y necesita activar una función a una hora concreta
**Evita si:** necesitas repartir los trabajos entre procesos que consumen una cola
**Primera prueba propuesta:** Sigue la guía 3.x y programa una función de prueba que imprima la hora.
**Qué comprobar:** El registro muestra dos horas consecutivas separadas por el intervalo elegido, con el almacén en memoria.
Revisión documental individual; instalación no ejecutada por Alexandría.

## `ast-grep`
role=app · exec=local · setup=easy · mcp=False · prov=— · tags=code,security,rust

**Qué es:** CLI en Rust para búsqueda estructural, lint y reescritura de código usando patrones que parecen código.
**Stack:** Node y npm para esta ruta; archivos de prueba
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. No necesita modelo ni API; solo recursos locales
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. Empieza por búsqueda; revisa el diff de una reescritura antes de aplicarla al proyecto entero
- Coste: Sin pago a un modelo en la ruta básica. No necesita modelo ni API; solo recursos locales
- Equipo: Preparación según la ruta elegida. Node y npm para esta ruta; archivos de prueba
**Repo:** https://github.com/ast-grep/ast-grep

**Instalación** [+]:

```
npm install --global @ast-grep/cli
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Migrar llamadas de una API; Aplicar reglas de lint personalizadas
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Busca una llamada por su estructura y revisa los resultados antes de reescribir
**Qué comprobar:** Encuentras la expresión aunque varíe el espaciado
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `tree-sitter`, `claude-code`, `aider`
**Alternativas (elige una):** `semgrep`

## `biome`
role=app · exec=local · setup=easy · mcp=False · prov=— · tags=code,javascript,typescript,rust

**Qué es:** Formateador y linter en un solo binario para JavaScript, TypeScript, JSX, JSON, CSS, GraphQL y más, usable por CLI y LSP.
**Stack:** Rust, Cargo.toml, package.json
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La función básica es software o material que no necesita llamar a un modelo de IA.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. La función básica no depende de un modelo de lenguaje. No se presenta como un asistente de IA autónomo.
- Coste: Sin pago a un modelo en la ruta básica. No exige consumo de un modelo en esa ruta. Revisar licencia, alojamiento, cuentas y servicios externos.
- Equipo: Equipo normal; revisar dependencias. Comprueba sistema operativo, memoria, disco y dependencias de la distribución elegida.
**Repo:** https://github.com/biomejs/biome

**Instalación** [+]:

```
npm install --save-dev --save-exact @biomejs/biome
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: sustituir ESLint y Prettier en un proyecto web por una sola herramienta; formatear y revisar el código que genera un agente antes de abrir un PR
**Evita si:** necesitas una instalación sin cuentas ni dependencias adicionales
**Primera prueba propuesta:** Instala `@biomejs/biome` como dependencia de desarrollo y ejecuta `npx @biomejs/biome check --write`.
**Qué comprobar:** Biome formatea y corrige los archivos y lista los problemas restantes.
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `pre-commit`, `tailwindcss`, `claude-code`, `knip`

## `bun`
role=runtime · exec=local · setup=easy · mcp=False · prov=— · tags=JavaScript,TypeScript,pruebas unitarias,formato,lint,runtime

**Qué es:** Ejecuta JavaScript y TypeScript y reúne pruebas, análisis de código, formato y revisión de tipos en una misma herramienta de terminal.
**Stack:** Rust, Cargo.toml, package.json
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. El ejecutable funciona sin clave de IA. Instalar dependencias de un proyecto puede requerir red y, para registros privados, sus propias credenciales.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. Las comprobaciones se ejecutan en el equipo sin un modelo.
- Coste: Sin pago a un modelo en la ruta básica. El binario y el primer ejercicio son gratuitos. El alojamiento, los registros privados y otros servicios tienen condiciones propias.
- Equipo: Equipo normal; revisar dependencias. Windows, macOS o Linux en las arquitecturas admitidas. El ZIP para Windows no exige Node.js para el ejercicio.
**Repo:** https://github.com/oven-sh/bun

**Instalación** [+]:

```
bun test
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Probar que un cálculo de totales con datos inventados devuelve el mismo importe antes y después de un cambio.; Comprobar el formato de un proyecto web en una rama de prueba sin reescribir los archivos.
**Evita si:** Conserva tu entorno actual si dependes de una extensión o regla sin equivalente comprobado en Bun.
**Primera prueba propuesta:** Crea una prueba mínima con la guía oficial y ejecuta bun test desde la carpeta del ejemplo.
**Qué comprobar:** La prueba pasa con el resultado correcto. Con un resultado esperado incorrecto, falla e indica la diferencia
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `playwright`, `knip`, `pre-commit`

## `cli`
role=app · exec=cloud · setup=easy · mcp=False · prov=— · tags=code,go

**Qué es:** CLI oficial de GitHub para trabajar con PRs, issues, Actions y repos desde la terminal.
**Stack:** Binario gh oficial; cuenta GitHub para operaciones autenticadas
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. No usa modelo; GitHub y acciones de la cuenta conservan sus límites y costes
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. Instala gh antes de instalar su skill opcional; los comandos que escriben o publican afectan la cuenta autenticada
- Coste: Sin pago a un modelo en la ruta básica. No usa modelo; GitHub y acciones de la cuenta conservan sus límites y costes
- Equipo: Preparación según la ruta elegida. Binario gh oficial; cuenta GitHub para operaciones autenticadas
**Repo:** https://github.com/cli/cli

**Instalación** [+]:

```
git clone https://github.com/cli/cli.git gh-cli
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Consultar issues desde terminal; Revisar ejecuciones de Actions
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Autentica tu cuenta y consulta el estado de una pull request de un repositorio de prueba
**Qué comprobar:** Ves el estado que coincide con la interfaz de GitHub
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `claude-code`, `github-mcp-server`, `activepieces`, `antigravity-awesome-skills`, `awesome-copilot`

## `codebase-memory-mcp`
role=runtime · exec=local · setup=easy · mcp=True · prov=mcp · tags=code,mcp,memory

**Qué es:** Motor local de inteligencia de código que conecta código, docs e infraestructura en un grafo persistente para agentes.
**Stack:** Binario para tu sistema; repositorio de prueba; Node 22+ solo para compilar CBM Lens
**Acceso y costes:**
- API de IA: API de IA opcional. La extracción y embeddings locales no requieren API; consultar un modelo u otros proveedores puede añadir consumo
- Claude Code: Integración documentada por el proyecto
- Codex: Integración documentada por el proyecto
- Antigravity: Integración documentada por el proyecto
- Modelos locales: Modelos locales documentados. Las funciones de hooks y actividad varían por cliente; los binarios ya compilados no necesitan Node para ejecutar Lens
- Coste: El coste depende del proveedor o la ruta. La extracción y embeddings locales no requieren API; consultar un modelo u otros proveedores puede añadir consumo
- Equipo: Preparación según la ruta elegida. Binario para tu sistema; repositorio de prueba; Node 22+ solo para compilar CBM Lens
**Repo:** https://github.com/DeusData/codebase-memory-mcp

**Instalación** [+]:

```
curl -fsSL https://raw.githubusercontent.com/DeusData/codebase-memory-mcp/main/install.sh | bash
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Navegar dependencias de código; Seleccionar pruebas afectadas por un cambio
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Indexa un proyecto pequeño y consulta el impacto de cambiar una función
**Qué comprobar:** Puedes abrir las referencias y relaciones del grafo
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `claude-code`, `repomix`, `codex`
**Alternativas (elige una):** `codegraph`, `serena`, `graphify`

## `codegraph`
role=runtime · exec=local · setup=easy · mcp=False · prov=— · tags=code,typescript

**Qué es:** CLI que indexa tu código en local para que los asistentes de IA entiendan estructura y flujo sin leer cada archivo.
**Stack:** Instalador oficial o Node y npm; repositorio de prueba
**Acceso y costes:**
- API de IA: API de IA opcional. El índice básico es local sin API; embeddings opcionales y el agente pueden consumir recursos o servicios según configuración
- Claude Code: Integración documentada por el proyecto
- Codex: Integración documentada por el proyecto
- Antigravity: Integración documentada por el proyecto
- Modelos locales: Modelos locales documentados. La compatibilidad con los tres clientes está documentada; comprueba indexación y sincronización antes de confiar en el mapa
- Coste: El coste depende del proveedor o la ruta. El índice básico es local sin API; embeddings opcionales y el agente pueden consumir recursos o servicios según configuración
- Equipo: Preparación según la ruta elegida. Instalador oficial o Node y npm; repositorio de prueba
**Repo:** https://github.com/colbymchenry/codegraph

**Instalación** [+]:

```
npm i -g @colbymchenry/codegraph
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Preparar una refactorización; Encontrar rutas de ejecución de un proyecto
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Indexa una carpeta y consulta quién llama a una función conocida
**Qué comprobar:** Los resultados identifican definiciones y relaciones comprobables
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `claude-code`, `codex`, `headroom`, `floorplan`
**Alternativas (elige una):** `codebase-memory-mcp`, `serena`, `graphify`, `spannercg`

## `dependency-cruiser`
role=app · exec=local · setup=medium · mcp=False · prov=— · tags=javascript,typescript,arquitectura,dependencias

**Qué es:** Dibuja dependencias entre módulos de JavaScript o TypeScript y comprueba reglas de arquitectura como evitar ciclos entre archivos.
**Stack:** JavaScript, Makefile, package.json
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. El ejercicio funciona sin clave de API.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. La ruta básica funciona en el equipo sin cargar un modelo de IA.
- Coste: Sin pago a un modelo en la ruta básica. Licencia MIT. El análisis de archivos se realiza en tu equipo sin pago obligatorio.
- Equipo: Equipo normal; revisar dependencias. La versión 18.9.1 declara Node 22, Node 24 o desde Node 26. Primera prueba sin GPU.
**Repo:** https://github.com/sverweij/dependency-cruiser

**Instalación** [+]:

```
npm install --save-dev dependency-cruiser
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Detectar un ciclo sencillo en un módulo JavaScript de prueba.; Comprobar que los archivos de una capa de interfaz conserven las dependencias que permite el diseño.
**Evita si:** Para identificar archivos que ya no forman parte del proyecto, elige una herramienta de análisis de uso como Knip.
**Primera prueba propuesta:** Analiza dos archivos ficticios que se importan entre sí con la regla no-circular. Elimina una de las importaciones y vuelve a analizar.
**Qué comprobar:** El primer informe señala un ciclo y el segundo se queda sin infracciones.
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `graphify`, `vitest`, `pre-commit`

## `floorplan`
role=skill · exec=local · setup=medium · mcp=False · prov=— · tags=codigo,skill,javascript

**Qué es:** Herramienta para que Claude o Codex genere un mapa interactivo y explicado de las partes y relaciones de un proyecto.
**Stack:** Claude Code o Codex con plugins; proyecto pequeño de prueba
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La generación usa el agente anfitrión; el HTML resultante se consulta sin un modelo en ejecución
- Claude Code: Dentro del agente: skills o instrucciones
- Codex: Dentro del agente: skills o instrucciones
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. El mapa offline no implica generación con IA local; el README cambió y esta ficha conserva la nueva versión de fuente
- Coste: Consumo del agente que ya utilizas. La generación usa el agente anfitrión; el HTML resultante se consulta sin un modelo en ejecución
- Equipo: Preparación según la ruta elegida. Claude Code o Codex con plugins; proyecto pequeño de prueba
**Repo:** https://github.com/haydenschmitty/floorplan

**Instalación** [+]:

```
claude plugin marketplace add haydenschmitty/floorplan
claude plugin install floorplan@floorplan
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Explicar la arquitectura a alguien nuevo; Encontrar dónde se inicia una petición de la interfaz
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Pide un mapa de una app mínima y abre un enlace entre una pantalla y su endpoint
**Qué comprobar:** Puedes contrastar nombres legibles, archivos y conexiones del mapa
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `claude-code`, `codex`, `codegraph`

## `fzf`
role=app · exec=local · setup=easy · mcp=False · prov=— · tags=cli,go,terminal

**Qué es:** Buscador difuso de línea de comandos y kit de interfaces de terminal para seleccionar archivos, historial o cualquier lista de forma interactiva.
**Stack:** Go, Dockerfile, Gemfile, go.mod
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La función básica es software o material que no necesita llamar a un modelo de IA.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. La función básica no depende de un modelo de lenguaje. No se presenta como un asistente de IA autónomo.
- Coste: Sin pago a un modelo en la ruta básica. No exige consumo de un modelo en esa ruta. Revisar licencia, alojamiento, cuentas y servicios externos.
- Equipo: Equipo normal; revisar dependencias. Comprueba sistema operativo, memoria, disco y dependencias de la distribución elegida.
**Repo:** https://github.com/junegunn/fzf

**Instalación** [+]:

```
brew install fzf
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: buscar archivos y comandos del historial al instante en la terminal; construir menús interactivos en scripts de shell
**Evita si:** necesitas una instalación sin cuentas ni dependencias adicionales
**Primera prueba propuesta:** Instala fzf, activa la integración de tu shell y pulsa CTRL-T para elegir un archivo.
**Qué comprobar:** El selector filtra miles de archivos al escribir y pega la ruta elegida en la línea de comandos.
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `ripgrep`, `claude-code`, `codex`

## `gitleaks`
role=app · exec=local · setup=easy · mcp=False · prov=— · tags=security,go,cli,code

**Qué es:** Detector de secretos (contraseñas, claves de API, tokens) en repositorios git, archivos y stdin, usable como hook o acción de CI.
**Stack:** Go, Dockerfile, go.mod
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La función básica es software o material que no necesita llamar a un modelo de IA.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. La función básica no depende de un modelo de lenguaje. No se presenta como un asistente de IA autónomo.
- Coste: Sin pago a un modelo en la ruta básica. No exige consumo de un modelo en esa ruta. Revisar licencia, alojamiento, cuentas y servicios externos.
- Equipo: Equipo normal; revisar dependencias. Comprueba sistema operativo, memoria, disco y dependencias de la distribución elegida.
**Repo:** https://github.com/gitleaks/gitleaks

**Instalación** [+]:

```
brew install gitleaks
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: revisar el historial de un repositorio antes de hacerlo público; bloquear commits que contengan claves con un hook pre-commit
**Evita si:** necesitas una instalación sin cuentas ni dependencias adicionales
**Primera prueba propuesta:** Instala Gitleaks y ejecútalo sobre un repositorio de prueba con una clave falsa en un commit.
**Qué comprobar:** El informe señala el archivo, la línea y el commit de la clave falsa.
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `pre-commit`, `semgrep`, `claude-code`
**Alternativas (elige una):** `trufflehog`

## `gitnexus`
role=app · exec=hybrid · setup=easy · mcp=False · prov=— · tags=code,typescript

**Qué es:** Explora flujos de ejecución y previsualiza renombrados semánticos con el índice de GitNexus. El visor web se conecta al servidor del CLI.
**Stack:** Node 22.18+ en 22.x o 24.11+; repositorio de prueba
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. El análisis no exige modelo; la licencia PolyForm Noncommercial limita uso comercial y ofrece licencia aparte
- Claude Code: Dentro del agente: skills o instrucciones
- Codex: Dentro del agente: skills o instrucciones
- Antigravity: Dentro del agente: skills o instrucciones
- Modelos locales: La función básica no necesita un modelo. El setup detecta los tres clientes; no confundas poder instalarlo con tener permiso de uso comercial
- Coste: El coste depende del proveedor o la ruta. El análisis no exige modelo; la licencia PolyForm Noncommercial limita uso comercial y ofrece licencia aparte
- Equipo: Preparación según la ruta elegida. Node 22.18+ en 22.x o 24.11+; repositorio de prueba
**Repo:** https://github.com/abhigyanpatwari/GitNexus

**Instalación** [+]:

```
# Run from your repository root
npx gitnexus analyze

# Connect your editors once
npx gitnexus setup
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Necesitas seguir un flujo de ejecución en el visor y revisar un renombrado semántico sobre el mismo índice.
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Analiza una app pequeña y consulta el recorrido entre un endpoint y su función
**Qué comprobar:** El mapa permite localizar los archivos reales y sus conexiones
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `claude-code`, `opencode`, `codex`

## `graphify`
role=runtime · exec=hybrid · setup=medium · mcp=False · prov=— · tags=code,python

**Qué es:** Permite consultar símbolos y relaciones de una base de código desde distintos agentes. El análisis de código es determinista y local; documentos, PDFs, imágenes y video requieren la ruta semántica y sus dependencias. Ofrece adaptadores documentados para Claude Code, Codex y Antigravity.
**Stack:** Python 3.10+; uv o pipx; carpeta de código
**Acceso y costes:**
- API de IA: API de IA opcional. El código se analiza con AST sin LLM; documentos y medios usan el agente, API o backend local configurado
- Claude Code: Dentro del agente: skills o instrucciones
- Codex: Dentro del agente: skills o instrucciones
- Antigravity: Dentro del agente: skills o instrucciones
- Modelos locales: Modelos locales documentados. El paquete es graphifyy; el soporte Antigravity es explícito; la extracción semántica y la de código no tienen los mismos costes
- Coste: El coste depende del proveedor o la ruta. El código se analiza con AST sin LLM; documentos y medios usan el agente, API o backend local configurado
- Equipo: Preparación según la ruta elegida. Python 3.10+; uv o pipx; carpeta de código
**Repo:** https://github.com/Graphify-Labs/graphify

**Instalación** [+]:

```
uv tool install graphifyy      # install the CLI (or: pipx install graphifyy)
graphify install               # detects your assistant and registers the skill
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Explorar impacto de un cambio; Relacionar documentación y estructura de código
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Indexa primero solo código y consulta qué funciones dependen de un módulo
**Qué comprobar:** Cada relación se puede contrastar con un archivo o símbolo
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `claude-code`, `tree-sitter`, `ollama`, `graphrag`, `dependency-cruiser`, `knowledge-compiler`
**Alternativas (elige una):** `codegraph`, `serena`, `codebase-memory-mcp`

## `hishel`
role=library · exec=local · setup=medium · mcp=False · prov=—

**Qué es:** Añade caché a peticiones HTTP de Python con políticas de expiración y adaptadores de almacenamiento reutilizables.
**Stack:** Python, package.json, pyproject.toml
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La primera prueba descrita no llama a un modelo generativo ni exige una clave de IA.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. La función básica no depende de un modelo de lenguaje. No se presenta como un asistente de IA autónomo.
- Coste: Sin pago a un modelo en la ruta básica. Sin pago a un modelo en esta ruta; los recursos, cuentas externas o despliegue elegidos pueden tener costes.
- Equipo: Equipo normal; revisar dependencias. Python y el cliente HTTP soportado por el adaptador elegido.
**Repo:** https://github.com/karpetrosyan/hishel

**Instalación** [?]:

```
Seguir la instalación original: https://hishel.com
```

_No se adivina el paquete ni se ejecuta un despliegue por el nombre del repo._

**Elige si:** quieres comprobar cómo responde tu cliente HTTP a distintas políticas de caché
**Evita si:** el cliente que utilizas carece de un adaptador compatible
**Primera prueba propuesta:** Empieza con la caché vacía y la política SpecificationPolicy. Haz dos consultas GET seguidas a cada una de dos rutas públicas de ejemplo que devuelvan HTTP 200. Configura la primera con Cache-Control: max-age=60 y la segunda con Cache-Control: no-store.
**Qué comprobar:** En menos de un minuto, el servidor registra una petición a la primera ruta y dos a la segunda. La política de cada respuesta explica la diferencia.
Revisión documental individual; instalación no ejecutada por Alexandría.

## `knip`
role=app · exec=local · setup=easy · mcp=False · prov=— · tags=javascript,typescript,dependencias,código sin uso

**Qué es:** Señala archivos, dependencias y exportaciones sin uso en proyectos JavaScript o TypeScript para revisar qué se puede retirar.
**Stack:** TypeScript, package.json
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. El ejercicio funciona sin clave de API.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. La ruta básica funciona en el equipo sin cargar un modelo de IA.
- Coste: Sin pago a un modelo en la ruta básica. Licencia ISC. La revisión local funciona sin cuenta o servicio de pago.
- Equipo: Equipo normal; revisar dependencias. Knip 6.55.0 declara Node ^20.19.0 o >=22.12.0. La primera prueba usa archivos pequeños.
**Repo:** https://github.com/webpro-nl/knip

**Instalación** [+]:

```
npm run knip
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Encontrar un archivo auxiliar que quedó sin uso en una aplicación de ejemplo.; Revisar una dependencia tras sustituir la función que la utilizaba.
**Evita si:** Si necesitas verificar si una función devuelve el valor correcto, usa una prueba de comportamiento.
**Primera prueba propuesta:** Analiza una carpeta con dos archivos JavaScript. Deja el auxiliar sin importar y repite después de utilizarlo desde la entrada.
**Qué comprobar:** Knip señala el auxiliar en la primera ejecución y deja de señalarlo en la segunda.
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `biome`, `vitest`, `pre-commit`, `bun`

## `lazygit`
role=app · exec=local · setup=easy · mcp=False · prov=— · tags=cli,go,git,terminal

**Qué es:** Interfaz de terminal sencilla para git: preparar fragmentos o líneas, rebase interactivo, cherry-pick y gestión de ramas con atajos.
**Stack:** Go, Dockerfile, go.mod
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La función básica es software o material que no necesita llamar a un modelo de IA.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. La función básica no depende de un modelo de lenguaje. No se presenta como un asistente de IA autónomo.
- Coste: Sin pago a un modelo en la ruta básica. No exige consumo de un modelo en esa ruta. Revisar licencia, alojamiento, cuentas y servicios externos.
- Equipo: Equipo normal; revisar dependencias. Comprueba sistema operativo, memoria, disco y dependencias de la distribución elegida.
**Repo:** https://github.com/jesseduffield/lazygit

**Instalación** [+]:

```
brew install lazygit
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: revisar y preparar por partes los cambios que hizo un agente antes de confirmarlos; hacer rebases interactivos y deshacer operaciones sin recordar comandos
**Evita si:** necesitas una instalación sin cuentas ni dependencias adicionales
**Primera prueba propuesta:** Instala lazygit y ábrelo en un repositorio de prueba con cambios sin confirmar.
**Qué comprobar:** Puedes preparar una sola línea y crear el commit desde la interfaz.
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `claude-code`, `codex`, `aider`

## `lighthouse`
role=app · exec=local · setup=easy · mcp=False · prov=— · tags=rendimiento web,accesibilidad,chrome,seo técnico

**Qué es:** Analiza una página web y genera un informe con comprobaciones de rendimiento, accesibilidad y prácticas para mejorarla.
**Stack:** JavaScript, package.json
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La primera prueba funciona sin cuenta ni clave de API.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. La función básica se ejecuta en el equipo sin un modelo de IA.
- Coste: Sin pago a un modelo en la ruta básica. Apache-2.0. La auditoría local con Chrome DevTools o la CLI no requiere pago ni cuenta.
- Equipo: Equipo normal; revisar dependencias. Chrome actualizado para DevTools. Para la CLI 13.7.0, Node 22.19 o posterior y un navegador Chrome o Chromium compatible.
**Repo:** https://github.com/GoogleChrome/lighthouse

**Instalación** [?]:

```
Seguir la instalación original: https://developer.chrome.com/docs/lighthouse/overview/
```

_No se adivina el paquete ni se ejecuta un despliegue por el nombre del repo._

**Elige si:** Tu objetivo encaja con estos ejemplos: Revisar si los botones de una página de prueba tienen nombre accesible.; Medir si una imagen optimizada cambia el rendimiento del mismo sitio.
**Evita si:** Para comprobar un proceso completo de varias pantallas o simular tráfico simultáneo, elige una herramienta de pruebas de navegador o de carga.
**Primera prueba propuesta:** Analiza una página local con un botón vacío y vuelve a analizarla después de añadir el texto Guardar.
**Qué comprobar:** La comprobación del nombre del botón falla al principio y se aprueba después del cambio.
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `chrome-devtools-mcp`, `playwright`, `pillow`

## `npkill`
role=app · exec=local · setup=easy · mcp=False · prov=—

**Qué es:** Muestra cuánto espacio ocupan carpetas generadas por herramientas de desarrollo y permite revisarlas antes de eliminar residuos.
**Stack:** TypeScript, package.json
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La primera prueba descrita no llama a un modelo generativo ni exige una clave de IA.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. La función básica no depende de un modelo de lenguaje. No se presenta como un asistente de IA autónomo.
- Coste: Sin pago a un modelo en la ruta básica. Sin pago a un modelo en esta ruta; los recursos, cuentas externas o despliegue elegidos pueden tener costes.
- Equipo: Equipo normal; revisar dependencias. Node.js/npm para la distribución oficial y una carpeta de prueba sin datos importantes.
**Repo:** https://github.com/voidcosmos/npkill

**Instalación** [?]:

```
Seguir la instalación original: https://npkill.js.org
```

_No se adivina el paquete ni se ejecuta un despliegue por el nombre del repo._

**Elige si:** quieres revisar qué carpetas de dependencias ocupan más espacio en un proyecto de prueba
**Evita si:** necesitas recuperar archivos eliminados o no puedes verificar qué rutas son prescindibles
**Primera prueba propuesta:** Usa el modo documentado de simulación dentro de la carpeta de prueba, sin confirmar eliminaciones.
**Qué comprobar:** La simulación muestra las rutas y tamaños de las carpetas candidatas, y los archivos de prueba siguen en su sitio.
Revisión documental individual; instalación no ejecutada por Alexandría.

## `open-code-review`
role=skill · exec=hybrid · setup=medium · mcp=False · prov=—

**Qué es:** Revisa cambios de código con reglas y un informe guiado, usando su propio proveedor de IA o el asistente de programación que ya tienes.
**Stack:** Go, Makefile, go.mod, package.json
**Acceso y costes:**
- API de IA: API de IA opcional. El modo delegado usa el acceso de tu asistente. El modo nativo permite elegir un proveedor alojado o un servidor local compatible.
- Claude Code: Dentro del agente: skills o instrucciones
- Codex: Dentro del agente: skills o instrucciones
- Antigravity: Integración no documentada
- Modelos locales: Modelos locales documentados. En el modo nativo, el proyecto documenta Ollama en el equipo como proveedor personalizado compatible con la interfaz de OpenAI. Confirma el modelo y revisa qué otras etapas consultan servicios externos.
- Coste: El coste depende del proveedor o la ruta. El modo delegado consume los recursos de tu asistente. El coste del modo nativo depende del proveedor o servidor elegido.
- Equipo: Preparación según la ruta elegida. Git 2.41 o superior, la CLI ocr y un cliente apropiado para la ruta delegada.
**Repo:** https://github.com/alibaba/open-code-review

**Instalación** [?]:

```
Seguir la instalación original: https://github.com/alibaba/open-code-review/blob/284ff013f0705ae6cac4c8dfbffa2f2551886d56/skills/open-code-review-delegate/SKILL.md
```

_No se adivina el paquete ni se ejecuta un despliegue por el nombre del repo._

**Elige si:** Tu objetivo encaja con estos ejemplos: Revisar condiciones de error en un cambio de ejemplo.; Preparar una lista de comprobaciones para una PR de un proyecto propio.
**Evita si:** no usas un agente compatible con skills
**Primera prueba propuesta:** Pide que revise un cambio ficticio de un proyecto propio, sin permitir escrituras ni cargar un repositorio de origen desconocido.
**Qué comprobar:** El informe nombra archivos, hallazgos y comprobaciones sin modificar el proyecto de ejemplo.
Revisión documental individual; instalación no ejecutada por Alexandría.

## `openai-python`
role=library · exec=cloud · setup=easy · mcp=False · prov=— · tags=code,python

**Qué es:** SDK oficial de OpenAI para Python, tipado, con chat, embeddings, imágenes, audio y Responses API.
**Stack:** Python 3.10+; entorno virtual; clave de proyecto API
**Acceso y costes:**
- API de IA: API de IA necesaria. La ruta OpenAI usa API y facturación de plataforma; la suscripción de Codex o ChatGPT no debe suponerse crédito para este SDK
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: Modelo local no documentado. Es un cliente oficial de API, no un plugin de Codex; base_url configurable no confirma todas las funciones de servidores locales
- Coste: Consumo de APIs o servicios. La ruta OpenAI usa API y facturación de plataforma; la suscripción de Codex o ChatGPT no debe suponerse crédito para este SDK
- Equipo: Preparación según la ruta elegida. Python 3.10+; entorno virtual; clave de proyecto API
**Repo:** https://github.com/openai/openai-python

**Instalación** [+]:

```
# install from PyPI
pip install openai
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Integrar respuestas de IA en una app Python; Procesar audio o imágenes desde código
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Envía una petición breve de ejemplo y revisa respuesta y uso informado
**Qué comprobar:** Obtienes la salida del endpoint y puedes localizar el consumo del proyecto
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `litellm`, `vllm`, `langchain`, `openai-agents-python`, `openai-cookbook`

## `pake`
role=app · exec=local · setup=medium · mcp=False · prov=— · tags=apps de escritorio,tauri,empaquetar web,cli

**Qué es:** Convierte una página web o una carpeta con tu web estática en una app de escritorio ligera para macOS, Windows o Linux con un solo comando.
**Stack:** Rust, Dockerfile, package.json
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. No necesita clave de API. Al empaquetar una URL descarga el icono del sitio, y la app resultante carga esa web.
- Claude Code: Integración documentada por el proyecto
- Codex: Integración documentada por el proyecto
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. Empaquetar no usa modelos de IA.
- Coste: Sin pago a un modelo en la ruta básica. CLI GPL-3.0 gratuita. La app gráfica de pake.run cobra a partir de la tercera app y no es necesaria.
- Equipo: Preparación según la ruta elegida. Node.js 22.12 o posterior, Rust 1.85 o posterior y herramientas de compilación del sistema. La primera compilación descarga dependencias.
**Repo:** https://github.com/tw93/Pake

**Instalación** [?]:

```
Seguir la instalación original: https://github.com/tw93/Pake/blob/main/README.md
```

_No se adivina el paquete ni se ejecuta un despliegue por el nombre del repo._

**Elige si:** Tu objetivo encaja con estos ejemplos: Convertir una página de inicio propia en una app con icono y ventana propios; Empaquetar la carpeta dist de una presentación o herramienta web estática para usarla sin abrir el navegador
**Evita si:** no quieres instalar Node.js, Rust y herramientas de compilación, o necesitas que la app acceda a funciones del sistema más allá de mostrar la web.
**Primera prueba propuesta:** Crea hola.html con un título y un párrafo propios y ejecuta pake ./hola.html --name HolaPake
**Qué comprobar:** En la carpeta aparece un instalador (.dmg, .msi, .deb o AppImage). Instálalo y abre HolaPake: la ventana muestra tu título y tu párrafo
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `slidev`, `tailwindcss`, `excalidraw`

## `pre-commit`
role=app · exec=local · setup=easy · mcp=False · prov=— · tags=code,python,cli,git

**Qué es:** Framework para gestionar y ejecutar hooks de git multilenguaje antes de cada commit: linters, formateadores y escáneres declarados en YAML.
**Stack:** Python, setup.py
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La función básica es software o material que no necesita llamar a un modelo de IA.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. La función básica no depende de un modelo de lenguaje. No se presenta como un asistente de IA autónomo.
- Coste: Sin pago a un modelo en la ruta básica. No exige consumo de un modelo en esa ruta. Revisar licencia, alojamiento, cuentas y servicios externos.
- Equipo: Equipo normal; revisar dependencias. Comprueba sistema operativo, memoria, disco y dependencias de la distribución elegida.
**Repo:** https://github.com/pre-commit/pre-commit

**Instalación** [?]:

```
Seguir la instalación original: https://github.com/pre-commit/pre-commit/blob/main/README.md
```

_No se adivina el paquete ni se ejecuta un despliegue por el nombre del repo._

**Elige si:** Tu objetivo encaja con estos ejemplos: obligar a pasar formato, lint y escaneo de secretos antes de cada commit; aplicar las mismas comprobaciones en local y en CI
**Evita si:** necesitas una instalación sin cuentas ni dependencias adicionales
**Primera prueba propuesta:** Instala pre-commit, crea un .pre-commit-config.yaml con un hook de formato y ejecuta `pre-commit run --all-files`.
**Qué comprobar:** El hook se instala solo y formatea o señala los archivos del repositorio.
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `ruff`, `gitleaks`, `trufflehog`, `biome`, `semgrep`, `trivy`

## `pybreaker`
role=library · exec=local · setup=medium · mcp=False · prov=—

**Qué es:** Protege una integración Python con un interruptor que pausa llamadas tras varios fallos y después permite comprobar si volvió el servicio.
**Stack:** Python, pyproject.toml
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La primera prueba descrita no llama a un modelo generativo ni exige una clave de IA.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. La función básica no depende de un modelo de lenguaje. No se presenta como un asistente de IA autónomo.
- Coste: Sin pago a un modelo en la ruta básica. Sin pago a un modelo en esta ruta; los recursos, cuentas externas o despliegue elegidos pueden tener costes.
- Equipo: Equipo normal; revisar dependencias. Un entorno Python con una función ficticia que pueda fallar.
**Repo:** https://github.com/danielfm/pybreaker

**Instalación** [?]:

```
Seguir la instalación original: https://github.com/danielfm/pybreaker/blob/2b0b965fcfc7705ca9a776c614ea6cb3ec3fe783/README.rst
```

_No se adivina el paquete ni se ejecuta un despliegue por el nombre del repo._

**Elige si:** una dependencia falla repetidamente y necesitas dejar de llamarla por un tiempo
**Evita si:** buscas definir por sí solo los tiempos de espera y los reintentos de cada solicitud
**Primera prueba propuesta:** Configura un ejemplo con una función local que falle repetidamente.
**Qué comprobar:** El contador de llamadas a la función deja de aumentar durante la pausa y vuelve a cambiar al intentar la recuperación.
Revisión documental individual; instalación no ejecutada por Alexandría.

## `repomix`
role=app · exec=local · setup=easy · mcp=True · prov=— · tags=code,coding-agent,typescript

**Qué es:** Empaqueta un repositorio entero en un solo archivo listo para pasarlo a un LLM.
**Stack:** Node.js; repositorio de prueba; filtros de inclusión
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. Empaquetar no usa modelo; enviarlo a un agente consume su contexto y presupuesto
- Claude Code: Herramienta MCP para el agente
- Codex: Herramienta MCP para el agente
- Antigravity: Herramienta MCP para el agente
- Modelos locales: La función básica no necesita un modelo. Ofrece MCP stdio y plugins o skills; revisa secretos y archivos excluidos aunque el paquete incluya un detector
- Coste: Sin pago a un modelo en la ruta básica. Empaquetar no usa modelo; enviarlo a un agente consume su contexto y presupuesto
- Equipo: Preparación según la ruta elegida. Node.js; repositorio de prueba; filtros de inclusión
**Repo:** https://github.com/yamadashy/repomix

**Instalación** [+]:

```
npx repomix@latest
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Preparar contexto de código para una consulta; Compartir una muestra reproducible de un proyecto
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Empaqueta una carpeta pequeña y abre el resultado antes de entregarlo a una IA
**Qué comprobar:** Puedes comprobar archivos incluidos, tamaño y exclusiones
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `claude-code`, `tree-sitter`, `markitdown`, `codebase-memory-mcp`, `spannercg`

## `requests-cache`
role=library · exec=local · setup=medium · mcp=False · prov=—

**Qué es:** Guarda respuestas de solicitudes Python para reutilizarlas cuando sean válidas y reducir viajes repetidos a un servicio HTTP.
**Stack:** Python, docker-compose.yml, pyproject.toml
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La primera prueba descrita no llama a un modelo generativo ni exige una clave de IA.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. La función básica no depende de un modelo de lenguaje. No se presenta como un asistente de IA autónomo.
- Coste: Sin pago a un modelo en la ruta básica. Sin pago a un modelo en esta ruta; los recursos, cuentas externas o despliegue elegidos pueden tener costes.
- Equipo: Equipo normal; revisar dependencias. Python y una aplicación que use requests; SQLite disponible para un ejemplo local.
**Repo:** https://github.com/requests-cache/requests-cache

**Instalación** [?]:

```
Seguir la instalación original: https://requests-cache.readthedocs.io/
```

_No se adivina el paquete ni se ejecuta un despliegue por el nombre del repo._

**Elige si:** tu programa ya usa Requests y quieres reducir descargas repetidas con una sesión de caché local
**Evita si:** cada lectura necesita consultar de nuevo al servidor aunque la copia local siga vigente
**Primera prueba propuesta:** Crea una CachedSession con la caché vacía. Pide dos veces la misma página de ejemplo que devuelve HTTP 200 y consulta from_cache en cada respuesta.
**Qué comprobar:** La primera respuesta indica from_cache=False y la segunda, from_cache=True. Así identificas la copia local desde tu programa en Python.
Revisión documental individual; instalación no ejecutada por Alexandría.

## `ripgrep`
role=app · exec=local · setup=easy · mcp=False · prov=— · tags=cli,rust,code,search

**Qué es:** Búsqueda recursiva de texto por expresiones regulares muy rápida que respeta .gitignore y omite archivos ocultos y binarios.
**Stack:** Rust, Cargo.toml
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La función básica es software o material que no necesita llamar a un modelo de IA.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. La función básica no depende de un modelo de lenguaje. No se presenta como un asistente de IA autónomo.
- Coste: Sin pago a un modelo en la ruta básica. No exige consumo de un modelo en esa ruta. Revisar licencia, alojamiento, cuentas y servicios externos.
- Equipo: Equipo normal; revisar dependencias. Comprueba sistema operativo, memoria, disco y dependencias de la distribución elegida.
**Repo:** https://github.com/BurntSushi/ripgrep

**Instalación** [+]:

```
brew install ripgrep
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: localizar todas las apariciones de una función en un repositorio grande; buscar texto en miles de archivos de logs o notas en segundos
**Evita si:** necesitas una instalación sin cuentas ni dependencias adicionales
**Primera prueba propuesta:** Instala ripgrep y ejecuta `rg` con un patrón en un repositorio.
**Qué comprobar:** Obtienes las coincidencias con archivo y línea, sin resultados de carpetas ignoradas.
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `fzf`, `claude-code`, `opencode`

## `ruff`
role=app · exec=local · setup=easy · mcp=False · prov=— · tags=code,python,rust,cli

**Qué es:** Linter y formateador de Python escrito en Rust, compatible con Flake8, isort y Black, con más de 900 reglas según su README.
**Stack:** Rust, Cargo.toml, Dockerfile, pyproject.toml
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La función básica es software o material que no necesita llamar a un modelo de IA.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. La función básica no depende de un modelo de lenguaje. No se presenta como un asistente de IA autónomo.
- Coste: Sin pago a un modelo en la ruta básica. No exige consumo de un modelo en esa ruta. Revisar licencia, alojamiento, cuentas y servicios externos.
- Equipo: Equipo normal; revisar dependencias. Comprueba sistema operativo, memoria, disco y dependencias de la distribución elegida.
**Repo:** https://github.com/astral-sh/ruff

**Instalación** [+]:

```
pip install ruff
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: sustituir Flake8, isort y Black por una sola herramienta en un proyecto; revisar y corregir el código que genera un agente antes de cada commit
**Evita si:** necesitas una instalación sin cuentas ni dependencias adicionales
**Primera prueba propuesta:** Ejecuta `uvx ruff check` y `uvx ruff format` en un proyecto Python de prueba.
**Qué comprobar:** Ruff informa de los problemas en segundos y el formateo deja un diff limpio.
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `pre-commit`, `sonarqube`, `claude-code`

## `sonarqube`
role=platform · exec=local · setup=medium · mcp=False · prov=— · tags=code,java,security,docker

**Qué es:** Plataforma de inspección continua de calidad y seguridad del código: análisis estático de bugs, vulnerabilidades y mantenibilidad en muchos lenguajes.
**Stack:** Java, build.gradle
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La función básica es software o material que no necesita llamar a un modelo de IA.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. La función básica no depende de un modelo de lenguaje. No se presenta como un asistente de IA autónomo.
- Coste: Sin pago a un modelo en la ruta básica. No exige consumo de un modelo en esa ruta. Revisar licencia, alojamiento, cuentas y servicios externos.
- Equipo: Equipo normal; revisar dependencias. Comprueba sistema operativo, memoria, disco y dependencias de la distribución elegida.
**Repo:** https://github.com/SonarSource/sonarqube

**Instalación** [?]:

```
Seguir la instalación original: https://github.com/SonarSource/sonarqube/blob/master/README.md
```

_No se adivina el paquete ni se ejecuta un despliegue por el nombre del repo._

**Elige si:** Tu objetivo encaja con estos ejemplos: vigilar la calidad y seguridad de un repositorio en cada PR; revisar el código generado por IA con reglas consistentes antes de fusionarlo
**Evita si:** no quieres mantener un servidor, sus copias de seguridad y sus actualizaciones
**Primera prueba propuesta:** Arranca la imagen Docker oficial, crea un proyecto y analiza un repositorio pequeño con el escáner.
**Qué comprobar:** El panel muestra problemas, puntos críticos y la puerta de calidad del proyecto.
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `ruff`, `claude-code`, `coolify`, `vitest`
**Alternativas (elige una):** `semgrep`

## `spannercg`
role=library · exec=local · setup=heavy · mcp=True · prov=— · tags=grafo de código,indexación,Spanner Omni,MCP

**Qué es:** Crea un grafo de funciones y referencias del código que varios agentes pueden consultar. Tiene una ruta de pruebas local con Spanner Omni.
**Stack:** TypeScript, package.json
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La prueba por CLI con Spanner Omni local no necesita proyecto Cloud, clave de API de IA ni credenciales de Google Cloud.
- Claude Code: Herramienta MCP para el agente
- Codex: Herramienta MCP para el agente
- Antigravity: Herramienta MCP para el agente
- Modelos locales: La función básica no necesita un modelo. La base y el índice pueden quedarse en tu máquina. La consulta inicial de CLI no ejecuta un modelo. Un agente conectado puede usar un proveedor aparte.
- Coste: El coste depende del proveedor o la ruta. SpannerCG es MIT. Google ofrece Spanner Omni Developer sin coste para experimentos no comerciales y fuera de producción. Spanner en la nube y Omni comercial tienen condiciones y costes propios.
- Equipo: Preparación según la ruta elegida. La guía local usa Docker y Node.js 22.16 o posterior. El ejemplo utiliza cuatro núcleos virtuales y Google recomienda unos 16 GB de RAM para esa configuración. Comprueba los requisitos de tu sistema.
**Repo:** https://github.com/cloudspannerecosystem/spannercg

**Instalación** [+]:

```
npm i -g @google-cloud/spannercg
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Indexar un proyecto ficticio de dos archivos y localizar qué función llama a otra.; Evaluar si dos agentes de un equipo podrían consultar las relaciones del mismo código sin reconstruir un índice por persona.
**Evita si:** buscas una aplicación lista y no quieres preparar un proyecto de código
**Primera prueba propuesta:** Indexa un repositorio ficticio de dos archivos en una instancia local de Spanner Omni Developer.
**Qué comprobar:** La CLI lista el repositorio y el panel permite buscar los nombres que añadiste.
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `repomix`, `claude-code`, `codex`
**Alternativas (elige una):** `codegraph`

## `swe-bench`
role=library · exec=local · setup=heavy · mcp=False · prov=— · tags=evaluation,coding-agent,python

**Qué es:** Benchmark para evaluar si los modelos resuelven issues reales de GitHub.
**Stack:** Python; Docker para evaluación; predicciones y tareas elegidas
**Acceso y costes:**
- API de IA: API de IA opcional. El harness no necesita llamar un modelo para evaluar predicciones; generar parches y levantar contenedores sí puede consumir modelos y cómputo
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. El benchmark no demuestra que un agente resuelva cualquier issue real; usa el conjunto y la versión de tareas correspondientes
- Coste: El coste depende del proveedor o la ruta. El harness no necesita llamar un modelo para evaluar predicciones; generar parches y levantar contenedores sí puede consumir modelos y cómputo
- Equipo: Preparación según la ruta elegida. Python; Docker para evaluación; predicciones y tareas elegidas
**Repo:** https://github.com/SWE-bench/SWE-bench

**Instalación** [+]:

```
git clone git@github.com:SWE-bench/SWE-bench.git
cd SWE-bench
pip install -e .
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Comparar soluciones a issues reproducibles; Estudiar evaluación de agentes de programación
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Evalúa una predicción ya preparada sobre una tarea pequeña antes de generar nuevas soluciones
**Qué comprobar:** El informe muestra si las pruebas del entorno aceptan el parche
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `openhands`, `aider`, `codex`

## `tla-ts`
role=library · exec=local · setup=medium · mcp=False · prov=— · tags=TypeScript,TLA+,estados,calidad

**Qué es:** Convierte ejemplos de TypeScript o JavaScript a TLA+ para comprobar reglas de estado, como que un contador se mantenga en un rango.
**Stack:** TLA, package.json
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La primera prueba y la comprobación con la CLI no requieren una clave de IA.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. La traducción y la comprobación de estados no requieren un modelo de IA.
- Coste: Sin pago a un modelo en la ruta básica. La demostración es pública. La licencia basada en MIT exige autorización previa para ciertos usos de entrenamiento o evaluación de IA y para ofrecer el software como servicio comercial.
- Equipo: Equipo normal; revisar dependencias. Navegador para la demostración. Node.js y npm para la ruta local. El repositorio fija Node 26.13.1 en la revisión de código consultada.
**Repo:** https://github.com/aidenybai/tla-ts

**Instalación** [+]:

```
npx tla counter.ts
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Ver cómo las acciones de sumar y quitar una reacción se representan en un modelo de estados.; Modelar una cola ficticia y comprobar una regla que limita su tamaño en escenarios pequeños.
**Evita si:** buscas una aplicación lista y no quieres preparar un proyecto de código
**Primera prueba propuesta:** Abre el ejemplo de Playground y busca neverNegative en los dos paneles.
**Qué comprobar:** El panel TypeScript muestra la condición original y el panel TLA+ muestra el código generado para esa condición.
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `spec-kit`, `vitest`, `e2e`

## `tree-sitter`
role=library · exec=local · setup=medium · mcp=False · prov=— · tags=code,rust

**Qué es:** Sistema de parsing incremental para herramientas de programación, base de editores y agentes de código.
**Stack:** Herramientas y binding del lenguaje elegido; gramática
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. No requiere IA ni servicios; compilar gramáticas puede necesitar herramientas nativas
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. Es infraestructura de parsing; no contesta por sí sola preguntas sobre arquitectura o intención del código
- Coste: Sin pago a un modelo en la ruta básica. No requiere IA ni servicios; compilar gramáticas puede necesitar herramientas nativas
- Equipo: Preparación según la ruta elegida. Herramientas y binding del lenguaje elegido; gramática
**Repo:** https://github.com/tree-sitter/tree-sitter

**Instalación** [?]:

```
Seguir la instalación original: https://tree-sitter.github.io/tree-sitter/
```

_No se adivina el paquete ni se ejecuta un despliegue por el nombre del repo._

**Elige si:** Tu objetivo encaja con estos ejemplos: Construir un analizador de código; Extraer símbolos para una herramienta de edición
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Analiza un archivo mínimo y observa cómo cambia el árbol tras editar una función
**Qué comprobar:** El árbol refleja el cambio sin interpretar semánticamente todo el programa
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `ast-grep`, `aider`, `repomix`, `graphify`

## `trufflehog`
role=app · exec=local · setup=easy · mcp=False · prov=— · tags=security,go,cli,code

**Qué es:** Busca, clasifica, verifica y analiza credenciales filtradas en git, chats, wikis, logs, almacenes de objetos y sistemas de archivos.
**Stack:** Go, Dockerfile, go.mod
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La función básica es software o material que no necesita llamar a un modelo de IA.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. La función básica no depende de un modelo de lenguaje. No se presenta como un asistente de IA autónomo.
- Coste: Sin pago a un modelo en la ruta básica. No exige consumo de un modelo en esa ruta. Revisar licencia, alojamiento, cuentas y servicios externos.
- Equipo: Equipo normal; revisar dependencias. Comprueba sistema operativo, memoria, disco y dependencias de la distribución elegida.
**Repo:** https://github.com/trufflesecurity/trufflehog

**Instalación** [+]:

```
brew install trufflehog
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: auditar los repositorios de una organización en busca de claves activas; revisar buckets o logs exportados antes de compartirlos
**Evita si:** necesitas una instalación sin cuentas ni dependencias adicionales
**Primera prueba propuesta:** Ejecuta la imagen Docker contra el repositorio de pruebas trufflesecurity/test_keys como indica el README.
**Qué comprobar:** El informe muestra las claves encontradas y si están verificadas.
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `pre-commit`, `semgrep`, `claude-code`
**Alternativas (elige una):** `gitleaks`

## `vitest`
role=library · exec=local · setup=easy · mcp=False · prov=— · tags=javascript,typescript,pruebas unitarias,vite

**Qué es:** Ejecuta pruebas de JavaScript y TypeScript para comprobar que una función de tu proyecto devuelve el resultado esperado.
**Stack:** TypeScript, package.json
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La primera prueba funciona sin cuenta ni clave de API.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. La función básica se ejecuta en el equipo sin un modelo de IA.
- Coste: Sin pago a un modelo en la ruta básica. MIT. La ejecución local de las pruebas no requiere suscripción o servicio de pago.
- Equipo: Equipo normal; revisar dependencias. La versión 5.1.2 admite Node ^22.12.0, ^24.0.0 o >=26.0.0. Las pruebas de funciones no requieren Chrome ni GPU.
**Repo:** https://github.com/vitest-dev/vitest

**Instalación** [+]:

```
npm install -D vitest
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Probar el cálculo de un total usando valores de ejemplo.; Verificar que una función devuelva cero al recibir una lista vacía.
**Evita si:** Para recorrer pantallas, botones y navegación en un navegador, usa una prueba de extremo a extremo con Playwright.
**Primera prueba propuesta:** Ejecuta dos pruebas de una suma ficticia, una con valores y otra con una lista vacía. Cambia una expectativa para comprobar el fallo.
**Qué comprobar:** Primero pasan las dos pruebas. Después falla la expectativa incorrecta y aparece la diferencia entre 6 y 5.
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `playwright`, `semgrep`, `sonarqube`, `knip`, `dependency-cruiser`, `tla-ts`
