# 10. Dashboards, analítica y mapas — detalle de repos

> Abre este archivo SOLO si tienes finalistas en esta categoría.
> Cada entrada: desc, stack, instalación, choose/avoid, combina/compite.

## `auto-ontology`
role=platform · exec=hybrid · setup=heavy · mcp=True · prov=— · tags=ontología,text-to-sql,capa semántica,mcp,postgres

**Qué es:** Redacta una ontología de negocio a partir de tus bases de datos y la ofrece a agentes por MCP, CLI y API para responder preguntas con su SQL.
**Stack:** Python, Dockerfile, Makefile, docker-compose.yml, pyproject.toml
**Acceso y costes:**
- API de IA: Depende de la ruta elegida. Necesita cuatro modelos (razonamiento, rápido, embeddings y reordenación). Por defecto usa la clave de build.nvidia.com; también acepta NIM autoalojado o cualquier endpoint compatible con OpenAI que admita salida estructurada.
- Claude Code: Herramienta MCP para el agente
- Codex: Herramienta MCP para el agente
- Antigravity: Integración no documentada
- Modelos locales: Modelos locales documentados. Puedes apuntar cada rol a modelos propios con <ROLE>_ENDPOINT, <ROLE>_API_KEY y <ROLE>_MODEL. Usa el mismo modelo de embeddings para la ingesta y las consultas.
- Coste: El coste depende del proveedor o la ruta. El código es Apache-2.0. build.nvidia.com anuncia inferencia gratuita con sus modelos, sujeta a límites de uso; revisa sus condiciones. Los endpoints propios consumen tu hardware o tu proveedor.
- Equipo: Preparación según la ruta elegida. Docker con Compose v2, uv y una base de datos de prueba. Con modelos remotos funciona sin GPU local.
**Repo:** https://github.com/NVIDIA/auto-ontology

**Instalación** [+]:

```
docker compose up -d --build
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Dar a un agente definiciones comunes de ingresos, clientes y pedidos antes de que escriba SQL; Comprobar si una pregunta de negocio se puede responder con los datos disponibles antes de calcularla
**Evita si:** Solo necesitas un panel de gráficos o no puedes mantener una pila Docker con varios servicios y puertos expuestos.
**Primera prueba propuesta:** Con la base de ejemplo Wide World Importers cargada, pregunta en Chat por los ingresos de USB food flash drive - sushi roll en Pennsylvania en junio de 2015
**Qué comprobar:** La respuesta indica 588,80 dólares a partir de 3 líneas de factura y muestra la consulta SQL que la produjo
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `claude-code`, `codex`, `mcp-inspector`, `vllm`, `litellm`
**Alternativas (elige una):** `wrenai`

## `awesome-bigdata`
role=directory · exec=cloud · setup=easy · mcp=False · prov=— · tags=data

**Qué es:** Directorio curado de frameworks, bases de datos y herramientas de big data, organizado por categorías para descubrir el ecosistema de datos a escala.
**Stack:** Navegador; problema de datos definido
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. El directorio no usa API; cada proyecto o servicio tiene coste, licencia y requisitos propios
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. No se instala la colección entera ni se hereda la compatibilidad de sus enlaces
- Coste: Sin pago a un modelo en la ruta básica. El directorio no usa API; cada proyecto o servicio tiene coste, licencia y requisitos propios
- Equipo: Preparación según la ruta elegida. Navegador; problema de datos definido
**Repo:** https://github.com/oxnr/awesome-bigdata

**Instalación** [?]:

```
Consultar el material original; elegir un ejemplo antes de instalar.
```

_Una referencia no se instala como un servicio único._

**Elige si:** Tu objetivo encaja con estos ejemplos: Explorar el ecosistema de datos; Comparar motores antes de montar infraestructura
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Busca una herramienta de streaming y otra de almacenamiento y compara qué función resuelve cada una
**Qué comprobar:** Puedes elegir candidatos complementarios
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `awesome-dataviz`, `duckdb`, `hudi`

## `awesome-dataviz`
role=directory · exec=cloud · setup=easy · mcp=False · prov=— · tags=automation,dataviz,javascript

**Qué es:** Directorio curado de herramientas, librerías y recursos de visualización de datos recopilados por la comunidad.
**Stack:** Navegador; tipo de gráfico y framework objetivo
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La lista se consulta sin API; herramientas y servicios enlazados tienen condiciones propias
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. El directorio reúne opciones; no se instala completo ni verifica automáticamente la calidad de cada enlace
- Coste: Sin pago a un modelo en la ruta básica. La lista se consulta sin API; herramientas y servicios enlazados tienen condiciones propias
- Equipo: Preparación según la ruta elegida. Navegador; tipo de gráfico y framework objetivo
**Repo:** https://github.com/hal9ai/awesome-dataviz

**Instalación** [?]:

```
Consultar el material original; elegir un ejemplo antes de instalar.
```

_Una referencia no se instala como un servicio único._

**Elige si:** Tu objetivo encaja con estos ejemplos: Encontrar una biblioteca de mapas; Comparar gráficos para React y JavaScript
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Selecciona dos bibliotecas de un mismo tipo y compara licencia, accesibilidad y formato de datos
**Qué comprobar:** Tienes candidatos con documentación original y requisitos identificados
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `echarts`, `d3`, `awesome-bigdata`

## `chart-js`
role=library · exec=local · setup=easy · mcp=False · prov=— · tags=dataviz,javascript

**Qué es:** Librería JavaScript para dibujar gráficos en canvas dentro de una página o aplicación web.
**Stack:** JavaScript; canvas; gestor npm o script distribuido
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. No requiere modelo ni API; servicios de datos son independientes
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. El canvas necesita tamaño y alternativa textual adecuados para comunicar los datos a todos los usuarios
- Coste: Sin pago a un modelo en la ruta básica. No requiere modelo ni API; servicios de datos son independientes
- Equipo: Preparación según la ruta elegida. JavaScript; canvas; gestor npm o script distribuido
**Repo:** https://github.com/chartjs/Chart.js

**Instalación** [+]:

```
npm install chart.js
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Añadir gráficos a una página sencilla; Comparar resultados por periodo
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Muestra un gráfico con tres categorías y cambia un valor
**Qué comprobar:** El gráfico se actualiza y conserva etiquetas y leyenda
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `tailwindcss`, `duckdb`, `supabase`
**Alternativas (elige una):** `echarts`, `recharts`

## `d3`
role=library · exec=local · setup=medium · mcp=False · prov=— · tags=dataviz,javascript

**Qué es:** Librería JavaScript para visualizaciones de datos a medida con SVG, Canvas y HTML.
**Stack:** JavaScript; HTML/SVG o Canvas; datos de prueba
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. No necesita IA; datos, alojamiento y mapas externos pueden tener costes
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. Ofrece piezas de bajo nivel; exige más programación que una biblioteca de gráficos ya montados
- Coste: Sin pago a un modelo en la ruta básica. No necesita IA; datos, alojamiento y mapas externos pueden tener costes
- Equipo: Preparación según la ruta elegida. JavaScript; HTML/SVG o Canvas; datos de prueba
**Repo:** https://github.com/d3/d3

**Instalación** [+]:

```
yarn add d3
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Diseñar una visualización a medida; Explorar relaciones entre datos con interacción
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Construye un gráfico de barras de tres categorías con escala y ejes explícitos
**Qué comprobar:** Cada barra y etiqueta corresponde a su valor
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `recharts`, `awesome-dataviz`, `marimo`
**Alternativas (elige una):** `echarts`

## `data-analyst-roadmap`
role=directory · exec=local · setup=easy · mcp=False · prov=— · tags=recursos,blogs,businessintelligence,courses,data,dataanalysis,dataanalyst,excel

**Qué es:** Hoja de ruta para aprender análisis de datos, con tecnologías, capacidades y orientación de carrera.
**Stack:** Navegador; tiempo de estudio; una tabla pequeña de práctica
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. Leer la hoja de ruta no necesita API; cursos y herramientas enlazados pueden ser de pago
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. Es una ruta basada en experiencia del autor, no una garantía de empleo ni un programa que debas completar entero
- Coste: Sin pago a un modelo en la ruta básica. Leer la hoja de ruta no necesita API; cursos y herramientas enlazados pueden ser de pago
- Equipo: Preparación según la ruta elegida. Navegador; tiempo de estudio; una tabla pequeña de práctica
**Repo:** https://github.com/mtahiraslan/data-analyst-roadmap

**Instalación** [?]:

```
Consultar el material original; elegir un ejemplo antes de instalar.
```

_Una referencia no se instala como un servicio único._

**Elige si:** Tu objetivo encaja con estos ejemplos: Organizar un plan inicial de estudio; Identificar conocimientos para un primer proyecto
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Elige SQL o una hoja de cálculo y resuelve una pregunta con una tabla ficticia
**Qué comprobar:** Puedes explicar dato de entrada, cálculo y resultado
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `duckdb`, `marimo`, `metabase`

## `deck.gl`
role=library · exec=local · setup=easy · mcp=False · prov=— · tags=dataviz,typescript,library,maps

**Qué es:** Framework de visualización en WebGL2/WebGPU para grandes conjuntos de datos, con capas apilables sobre mapas y vistas 3D.
**Stack:** TypeScript, package.json
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La función básica es software o material que no necesita llamar a un modelo de IA.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. La función básica no depende de un modelo de lenguaje. No se presenta como un asistente de IA autónomo.
- Coste: Sin pago a un modelo en la ruta básica. No exige consumo de un modelo en esa ruta. Revisar licencia, alojamiento, cuentas y servicios externos.
- Equipo: Equipo normal; revisar dependencias. Comprueba sistema operativo, memoria, disco y dependencias de la distribución elegida.
**Repo:** https://github.com/visgl/deck.gl

**Instalación** [+]:

```
npm install deck.gl
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: visualizar millones de puntos geográficos con interacción fluida; crear mapas 3D de densidad o rutas en una web o cuaderno
**Evita si:** buscas una aplicación lista y no quieres preparar un proyecto de código
**Primera prueba propuesta:** Instala `npm install deck.gl` o `pip install pydeck` y dibuja una capa de puntos con datos de ejemplo.
**Qué comprobar:** El mapa muestra los puntos y permite seleccionar uno con el ratón.
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `maplibre`, `kepler.gl`, `superset`, `jupyterlab`, `panel`

## `echarts`
role=library · exec=local · setup=medium · mcp=False · prov=— · tags=dataviz,typescript

**Qué es:** Librería de visualización potente para gráficos y dashboards web (proyecto Apache), con decenas de tipos de gráfico y soporte de grandes volúmenes de datos.
**Stack:** JavaScript; contenedor con tamaño; datos
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La biblioteca Apache-2.0 no requiere IA; datos y mapas externos conservan sus condiciones
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. npm install del README prepara el desarrollo del repositorio; sigue el handbook para integrar ECharts en tu app
- Coste: Sin pago a un modelo en la ruta básica. La biblioteca Apache-2.0 no requiere IA; datos y mapas externos conservan sus condiciones
- Equipo: Preparación según la ruta elegida. JavaScript; contenedor con tamaño; datos
**Repo:** https://github.com/apache/echarts

**Instalación** [+]:

```
npm install echarts --save
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Construir un dashboard interactivo; Combinar mapa y estadísticas en una web
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Crea una serie de ventas y añade una segunda para comparar
**Qué comprobar:** La leyenda distingue ambas series y el tooltip muestra valores correctos
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `metabase`, `superset`, `heroui`, `ant-design`, `awesome-dataviz`, `dash`
**Alternativas (elige una):** `d3`, `chart-js`, `recharts`

## `evidence`
role=app · exec=local · setup=easy · mcp=False · prov=— · tags=dataviz,analytics,typescript,app

**Qué es:** BI como código: informes y visualizaciones interactivas escritos en SQL y Markdown, autoalojables o publicados en Evidence Studio.
**Stack:** TypeScript, package.json
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La función básica es software o material que no necesita llamar a un modelo de IA.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. La función básica no depende de un modelo de lenguaje. No se presenta como un asistente de IA autónomo.
- Coste: Sin pago a un modelo en la ruta básica. No exige consumo de un modelo en esa ruta. Revisar licencia, alojamiento, cuentas y servicios externos.
- Equipo: Equipo normal; revisar dependencias. Comprueba sistema operativo, memoria, disco y dependencias de la distribución elegida.
**Repo:** https://github.com/evidence-dev/evidence

**Instalación** [+]:

```
curl -fsSL https://evidence.studio/install.sh | sh
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: publicar informes de negocio versionados en git; generar dashboards con SQL que un agente de código puede editar
**Evita si:** necesitas una instalación sin cuentas ni dependencias adicionales
**Primera prueba propuesta:** Instala Evidence con el script del README, crea un proyecto de ejemplo y abre el servidor local.
**Qué comprobar:** Ves un informe con gráficos generados a partir de las consultas SQL del Markdown.
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `duckdb`, `claude-code`, `supabase`

## `globalbuildingatlas`
role=directory · exec=local · setup=heavy · mcp=False · prov=— · tags=datos,python

**Qué es:** Dataset global y código de procesamiento de edificios con polígonos, alturas y modelos tridimensionales LoD1.
**Stack:** Navegador o GIS; espacio de descarga; zona pequeña; licencia de la capa
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. No usa API de IA para consultar datos; descarga, almacenamiento y procesamiento tienen costes
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. GBA.ODbLPolygon usa ODbL, mientras otras capas de polígonos, LoD1 y alturas usan CC BY-NC 4.0; no toda la colección permite el mismo uso comercial
- Coste: Sin pago a un modelo en la ruta básica. No usa API de IA para consultar datos; descarga, almacenamiento y procesamiento tienen costes
- Equipo: Preparación según la ruta elegida. Navegador o GIS; espacio de descarga; zona pequeña; licencia de la capa
**Repo:** https://github.com/zhu-xlab/GlobalBuildingAtlas

**Instalación** [?]:

```
Consultar el material original; elegir un ejemplo antes de instalar.
```

_Una referencia no se instala como un servicio único._

**Elige si:** Tu objetivo encaja con estos ejemplos: Explorar edificios en un GIS; Preparar una escena urbana de prueba
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Selecciona una zona y distingue polígonos, alturas y LoD1 antes de descargar una capa
**Qué comprobar:** Puedes identificar formato, licencia y escala del dato
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `three.js`, `duckdb`, `3dviz-pro-max`

## `gods-eye-view`
role=app · exec=local · setup=medium · mcp=True · prov=— · tags=osint,app,javascript

**Qué es:** Visualizador geoespacial en un globo 3D que reúne fuentes abiertas para explorar información espacial en el navegador.
**Stack:** Node y npm; WebGL; claves opcionales para datos o voz; app local para MCP
**Acceso y costes:**
- API de IA: API de IA opcional. El mapa inicial no necesita claves; Cesium, Google, voz y otros servicios tienen cupos y precios; OAuth de voz es experimental
- Claude Code: Herramienta MCP para el agente
- Codex: Herramienta MCP para el agente
- Antigravity: Herramienta MCP para el agente
- Modelos locales: La función básica no necesita un modelo. MCP de Claude y Codex sí está documentado; reutilizar sesión OAuth para voz es otra función experimental y no acredita un contrato Realtime cubierto por tu plan
- Coste: El coste depende del proveedor o la ruta. El mapa inicial no necesita claves; Cesium, Google, voz y otros servicios tienen cupos y precios; OAuth de voz es experimental
- Equipo: Preparación según la ruta elegida. Node y npm; WebGL; claves opcionales para datos o voz; app local para MCP
**Repo:** https://github.com/bilawalsidhu/gods-eye-view

**Instalación** [+]:

```
git clone https://github.com/bilawalsidhu/gods-eye-view.git
cd gods-eye-view
npm ci
npm run doctor
npm run dev
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Explorar información geoespacial pública; Consultar el globo desde un agente MCP
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Abre una capa pública y contrasta un objeto del globo con su fuente y hora de actualización
**Qué comprobar:** Puedes identificar qué datos son reales, simulados o no disponibles
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `claude-code`, `hermes-agent`, `pythia`
**Alternativas (elige una):** `osiris`

## `grafana`
role=platform · exec=local · setup=easy · mcp=False · prov=— · tags=observability,dataviz,typescript,docker

**Qué es:** Plataforma de visualización y observabilidad para métricas, logs y trazas de múltiples fuentes.
**Stack:** Servidor o cuenta Cloud; fuente de métricas; permisos de consulta
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. El dashboard básico no usa LLM; Cloud, Enterprise, almacenamiento y fuentes tienen planes y consumo propios
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. Grafana visualiza fuentes existentes; no recopila automáticamente todos los datos de tus sistemas
- Coste: El coste depende del proveedor o la ruta. El dashboard básico no usa LLM; Cloud, Enterprise, almacenamiento y fuentes tienen planes y consumo propios
- Equipo: Preparación según la ruta elegida. Servidor o cuenta Cloud; fuente de métricas; permisos de consulta
**Repo:** https://github.com/grafana/grafana

**Instalación** [?]:

```
Seguir la instalación original: https://grafana.com/docs/grafana/latest/setup-grafana/installation/
```

_No se adivina el paquete ni se ejecuta un despliegue por el nombre del repo._

**Elige si:** Tu objetivo encaja con estos ejemplos: Observar consumo de un servicio; Compartir métricas de una operación
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Conecta una fuente de prueba y grafica una métrica con un rango temporal explícito
**Qué comprobar:** El panel coincide con la consulta y cambia al ajustar el periodo
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `langfuse`, `supabase`, `umami`

## `kepler.gl`
role=app · exec=local · setup=easy · mcp=False · prov=— · tags=dataviz,typescript,app,maps

**Qué es:** Herramienta web de exploración visual de grandes datos geográficos sin código, también usable como componente React y widget de Jupyter.
**Stack:** TypeScript, package.json
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La función básica es software o material que no necesita llamar a un modelo de IA.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. La función básica no depende de un modelo de lenguaje. No se presenta como un asistente de IA autónomo.
- Coste: Sin pago a un modelo en la ruta básica. No exige consumo de un modelo en esa ruta. Revisar licencia, alojamiento, cuentas y servicios externos.
- Equipo: Equipo normal; revisar dependencias. Comprueba sistema operativo, memoria, disco y dependencias de la distribución elegida.
**Repo:** https://github.com/keplergl/kepler.gl

**Instalación** [+]:

```
npm install --save @kepler.gl/components maplibre-gl
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: explorar millones de viajes o eventos geolocalizados en el navegador; incrustar un explorador de mapas en una aplicación React o en un cuaderno
**Evita si:** necesitas una instalación sin cuentas ni dependencias adicionales
**Primera prueba propuesta:** Abre la demo de kepler.gl y carga un CSV con columnas de latitud y longitud.
**Qué comprobar:** El mapa crea capas automáticamente y permite filtrar por tiempo.
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `deck.gl`, `maplibre`, `jupyterlab`, `claude-code`

## `leaflet`
role=library · exec=local · setup=easy · mcp=False · prov=— · tags=dataviz,javascript,library,maps

**Qué es:** Biblioteca JavaScript ligera para mapas web interactivos: unos 40 kB, capas de teselas, marcadores, GeoJSON y un ecosistema enorme de plugins.
**Stack:** JavaScript, package.json
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La función básica es software o material que no necesita llamar a un modelo de IA.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. La función básica no depende de un modelo de lenguaje. No se presenta como un asistente de IA autónomo.
- Coste: Sin pago a un modelo en la ruta básica. No exige consumo de un modelo en esa ruta. Revisar licencia, alojamiento, cuentas y servicios externos.
- Equipo: Equipo normal; revisar dependencias. Comprueba sistema operativo, memoria, disco y dependencias de la distribución elegida.
**Repo:** https://github.com/Leaflet/Leaflet

**Instalación** [+]:

```
npm install leaflet@beta
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: añadir un mapa con marcadores y popups a una web; publicar datos GeoJSON propios sobre un mapa base de OpenStreetMap
**Evita si:** buscas una aplicación lista y no quieres preparar un proyecto de código
**Primera prueba propuesta:** Crea una página HTML con Leaflet desde CDN, un mapa de OpenStreetMap y un marcador.
**Qué comprobar:** El mapa se desplaza y amplía y el marcador muestra su popup al hacer clic.
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `webodm`, `qgis`, `claude-code`, `nicegui`, `natural-earth-vector`
**Alternativas (elige una):** `maplibre`

## `lightweight-charts`
role=library · exec=local · setup=medium · mcp=False · prov=— · tags=gráficos financieros,javascript,series temporales

**Qué es:** Dibuja series de precios, velas y volúmenes interactivos en un navegador a partir de datos que tú preparas para tu gráfico.
**Stack:** TypeScript, package.json
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La primera prueba prescinde de claves de API de IA.
- Claude Code: Referencia para la herramienta; no es una integración
- Codex: Referencia para la herramienta; no es una integración
- Antigravity: Referencia para la herramienta; no es una integración
- Modelos locales: La función básica no necesita un modelo. El ejercicio básico funciona sin cargar un modelo de IA.
- Coste: Sin pago a un modelo en la ruta básica. Apache-2.0 con atribución. La demo y la librería son gratuitas. Las fuentes externas de datos tienen sus propias condiciones.
- Equipo: Equipo normal; revisar dependencias. Un navegador moderno basta para la demo. Para integrar usa un proyecto JavaScript y npm.
**Repo:** https://github.com/tradingview/lightweight-charts

**Instalación** [?]:

```
Seguir la instalación original: https://tradingview.github.io/lightweight-charts/docs
```

_No se adivina el paquete ni se ejecuta un despliegue por el nombre del repo._

**Elige si:** Tu objetivo encaja con estos ejemplos: Mostrar tres cierres ficticios en un panel educativo.; Dibujar velas inventadas junto a una serie de volumen para enseñar qué representa cada dato.
**Evita si:** buscas una aplicación lista y no quieres preparar un proyecto de código
**Primera prueba propuesta:** Abre el ejemplo de línea y pasa el cursor por tres fechas distintas.
**Qué comprobar:** El cursor muestra un valor diferente al recorrer los puntos del gráfico.
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `duckdb`, `pandas`, `playwright`

## `maigret`
role=app · exec=local · setup=easy · mcp=False · prov=— · tags=osint,python,cli,security

**Qué es:** Recopila un dossier sobre una persona a partir de un nombre de usuario comprobando miles de sitios y extrayendo datos públicos de los perfiles.
**Stack:** Python, Dockerfile, pyproject.toml
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La función básica es software o material que no necesita llamar a un modelo de IA.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. La función básica no depende de un modelo de lenguaje. No se presenta como un asistente de IA autónomo.
- Coste: Sin pago a un modelo en la ruta básica. No exige consumo de un modelo en esa ruta. Revisar licencia, alojamiento, cuentas y servicios externos.
- Equipo: Equipo normal; revisar dependencias. Comprueba sistema operativo, memoria, disco y dependencias de la distribución elegida.
**Repo:** https://github.com/soxoj/maigret

**Instalación** [+]:

```
pip install maigret
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: auditar la huella pública de un alias propio; investigaciones OSINT autorizadas que requieren un informe consolidado
**Evita si:** necesitas una instalación sin cuentas ni dependencias adicionales
**Primera prueba propuesta:** Instala con `pip install maigret` (Python 3.10+) y busca un alias propio con salida HTML.
**Qué comprobar:** Se genera un informe HTML con los perfiles encontrados y los datos extraídos.
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `theharvester`, `claude-code`, `duckdb`
**Alternativas (elige una):** `sherlock`

## `maplibre`
role=library · exec=local · setup=easy · mcp=False · prov=— · tags=dataviz,typescript,library,maps

**Qué es:** Biblioteca abierta de mapas vectoriales interactivos en el navegador con renderizado GPU, nacida como fork de Mapbox GL JS antes de su cambio de licencia.
**Stack:** TypeScript, docker-compose.yml, package.json
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La función básica es software o material que no necesita llamar a un modelo de IA.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. La función básica no depende de un modelo de lenguaje. No se presenta como un asistente de IA autónomo.
- Coste: Sin pago a un modelo en la ruta básica. No exige consumo de un modelo en esa ruta. Revisar licencia, alojamiento, cuentas y servicios externos.
- Equipo: Equipo normal; revisar dependencias. Comprueba sistema operativo, memoria, disco y dependencias de la distribución elegida.
**Repo:** https://github.com/maplibre/maplibre-gl-js

**Instalación** [?]:

```
Seguir la instalación original: https://github.com/maplibre/maplibre-gl-js/blob/main/README.md
```

_No se adivina el paquete ni se ejecuta un despliegue por el nombre del repo._

**Elige si:** Tu objetivo encaja con estos ejemplos: publicar mapas vectoriales con estilo propio sin depender de un proveedor; crear mapas 3D con edificios y terreno en una web
**Evita si:** buscas una aplicación lista y no quieres preparar un proyecto de código
**Primera prueba propuesta:** Crea una página con MapLibre desde unpkg y el estilo de demostración de MapLibre.
**Qué comprobar:** El mapa vectorial se carga, rota e inclina con el ratón.
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `deck.gl`, `kepler.gl`, `qgis`, `natural-earth-vector`
**Alternativas (elige una):** `leaflet`

## `matomo`
role=platform · exec=local · setup=medium · mcp=False · prov=— · tags=analytics,php

**Qué es:** Alternativa open source a Google Analytics con control total de los datos.
**Stack:** Servidor PHP y MySQL compatibles; web de prueba; configuración de privacidad
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. El núcleo no requiere IA; Cloud, infraestructura y plugins premium tienen condiciones propias
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. Ajusta seguimiento y privacidad a tu implementación; instalar Matomo no configura automáticamente todas las políticas del sitio
- Coste: El coste depende del proveedor o la ruta. El núcleo no requiere IA; Cloud, infraestructura y plugins premium tienen condiciones propias
- Equipo: Preparación según la ruta elegida. Servidor PHP y MySQL compatibles; web de prueba; configuración de privacidad
**Repo:** https://github.com/matomo-org/matomo

**Instalación** [+]:

```
git clone https://github.com/matomo-org/matomo .
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Gestionar analítica en servidor propio; Crear informes de comportamiento de una web
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Añade seguimiento a una página propia y verifica una visita y un objetivo ficticio
**Qué comprobar:** El informe identifica las acciones de la visita de prueba
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `metabase`, `grafana`, `activepieces`
**Alternativas (elige una):** `umami`, `plausible`

## `metabase`
role=platform · exec=hybrid · setup=medium · mcp=False · prov=— · tags=analytics,dataviz,docker

**Qué es:** Herramienta de dashboards y BI para explorar métricas de negocio conectando directamente a tus bases de datos sin escribir SQL.
**Stack:** Ruta Docker o Java según guía; base de prueba; usuario de lectura
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La edición abierta usa AGPL; ediciones comerciales y Cloud tienen precios; el BI básico no exige LLM
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. El repositorio contiene varias ediciones; revisa qué funciones de permisos y embedding incluye tu ruta
- Coste: El coste depende del proveedor o la ruta. La edición abierta usa AGPL; ediciones comerciales y Cloud tienen precios; el BI básico no exige LLM
- Equipo: Preparación según la ruta elegida. Ruta Docker o Java según guía; base de prueba; usuario de lectura
**Repo:** https://github.com/metabase/metabase

**Instalación** [+]:

```
npm install -g @metabase/cli
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Explorar ventas sin escribir cada consulta SQL; Compartir un informe operativo
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Crea una pregunta de suma por categoría usando los datos de ejemplo
**Qué comprobar:** El resultado coincide con las filas y puedes guardarlo en un dashboard
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `duckdb`, `posthog`, `echarts`
**Alternativas (elige una):** `superset`, `redash`

## `natural-earth-vector`
role=directory · exec=local · setup=easy · mcp=False · prov=— · tags=cartografía,geojson,mapas,datos abiertos

**Qué es:** Descarga capas vectoriales de dominio público para crear mapas de países, fronteras y rasgos geográficos a escala mundial.
**Stack:** HTML, Dockerfile, Makefile
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. El ejercicio funciona sin clave de API.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. La ruta básica funciona en el equipo sin cargar un modelo de IA.
- Coste: Sin pago a un modelo en la ruta básica. Los datos de Natural Earth se publican en el dominio público. La descarga no requiere pago.
- Equipo: Equipo normal; revisar dependencias. Un navegador para descargar y un editor o visor compatible con GeoJSON.
**Repo:** https://github.com/nvkelso/natural-earth-vector

**Instalación** [?]:

```
Consultar el material original; elegir un ejemplo antes de instalar.
```

_Una referencia no se instala como un servicio único._

**Elige si:** Tu objetivo encaja con estos ejemplos: Preparar la capa de países de un mapa de referencia a escala mundial.; Crear una lámina educativa y resaltar México sin partir de una captura de pantalla.
**Evita si:** Si buscas una interfaz para dibujar o publicar mapas, abre los datos en un visor o biblioteca cartográfica.
**Primera prueba propuesta:** Descarga la capa GeoJSON de países y busca ADM0_A3 con valor MEX.
**Qué comprobar:** Encuentras una sola entidad con nombre Mexico y geometría vectorial.
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `qgis`, `leaflet`, `maplibre`

## `odm`
role=app · exec=local · setup=medium · mcp=False · prov=— · tags=geoespacial,app,python

**Qué es:** Herramientas para convertir fotografías aéreas en mapas, nubes de puntos, modelos 3D y modelos de elevación.
**Stack:** Docker; fotografías aéreas propias con solapamiento; RAM y disco según lote
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. No requiere API de IA; capturar imágenes y procesarlas consume equipo, tiempo y almacenamiento
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. El ejemplo Windows necesita sustituir la ruta del dataset y su carpeta de proyecto; el resultado depende de la calidad de las tomas
- Coste: Sin pago a un modelo en la ruta básica. No requiere API de IA; capturar imágenes y procesarlas consume equipo, tiempo y almacenamiento
- Equipo: Preparación según la ruta elegida. Docker; fotografías aéreas propias con solapamiento; RAM y disco según lote
**Repo:** https://github.com/OpenDroneMap/ODM

**Instalación** [+]:

```
# Windows
docker run -ti --rm -v c:/Users/youruser/datasets:/datasets opendronemap/odm --project-path /datasets project
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Crear un mapa a partir de fotos de dron; Producir una nube de puntos para inspección
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Procesa un lote pequeño de imágenes de prueba y abre la ortofoto y nube de puntos
**Qué comprobar:** Puedes inspeccionar alineación, cobertura y errores visibles
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `blender`, `three.js`, `marimo`

## `osiris`
role=app · exec=hybrid · setup=medium · mcp=True · prov=— · tags=osint,typescript

**Qué es:** Panel OSINT que combina mapas, noticias, vuelos, sismos y otras fuentes públicas de eventos globales.
**Stack:** Node y npm; conexión a fuentes públicas; claves opcionales para capas extra
**Acceso y costes:**
- API de IA: API de IA opcional. Parte del panel funciona sin claves; capas, proveedores y funciones AI pueden tener costes o límites; el equipo renderiza el globo
- Claude Code: Herramienta MCP para el agente
- Codex: Herramienta MCP para el agente
- Antigravity: Herramienta MCP para el agente
- Modelos locales: Modelo local no documentado. La etiqueta tiempo real no garantiza latencia ni precisión de todas las fuentes; el MCP expone acciones y debe configurarse aparte
- Coste: El coste depende del proveedor o la ruta. Parte del panel funciona sin claves; capas, proveedores y funciones AI pueden tener costes o límites; el equipo renderiza el globo
- Equipo: Preparación según la ruta elegida. Node y npm; conexión a fuentes públicas; claves opcionales para capas extra
**Repo:** https://github.com/simplifaisoul/osiris

**Instalación** [+]:

```
git clone https://github.com/simplifaisoul/osiris.git
cd osiris
npm install
npm run dev
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Explorar noticias por ubicación; Comparar eventos públicos en un globo
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Activa una capa pública y contrasta un evento con la fuente original y su fecha
**Qué comprobar:** Puedes identificar origen y actualización del evento en el mapa
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `pythia`, `hermes-agent`, `claude-code`
**Alternativas (elige una):** `gods-eye-view`

## `plausible`
role=platform · exec=hybrid · setup=medium · mcp=False · prov=— · tags=analytics,docker

**Qué es:** Analítica web ligera, sin cookies y centrada en la privacidad, en la nube o auto-hospedada.
**Stack:** Cuenta Cloud o servidor CE; web propia para el script
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. Cloud cobra suscripción; Community Edition requiere infraestructura; la analítica básica no necesita LLM
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. Para self-hosting sigue el repositorio Community Edition enlazado, no asumas que clonar analytics completa el despliegue
- Coste: El coste depende del proveedor o la ruta. Cloud cobra suscripción; Community Edition requiere infraestructura; la analítica básica no necesita LLM
- Equipo: Preparación según la ruta elegida. Cuenta Cloud o servidor CE; web propia para el script
**Repo:** https://github.com/plausible/analytics

**Instalación** [?]:

```
Seguir la instalación original: https://github.com/plausible/community-edition/
```

_No se adivina el paquete ni se ejecuta un despliegue por el nombre del repo._

**Elige si:** Tu objetivo encaja con estos ejemplos: Medir una web de contenido; Comparar conversiones de una landing
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Mide una visita y un objetivo de prueba sin añadir datos personales al evento
**Qué comprobar:** El panel muestra el sitio, la visita y el objetivo
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `activepieces`, `grafana`, `supabase`
**Alternativas (elige una):** `umami`, `matomo`

## `posthog`
role=platform · exec=hybrid · setup=heavy · mcp=True · prov=— · tags=analytics,python,docker

**Qué es:** Plataforma de product analytics y eventos para entender el comportamiento de usuarios, con funnels, session replay y feature flags en una sola suite.
**Stack:** Cuenta y región de datos; SDK o snippet; cliente MCP opcional
**Acceso y costes:**
- API de IA: API de IA opcional. Cada producto tiene cupos y precios; AI y servicios adicionales pueden consumir créditos; el MCP no paga esos consumos con el plan del agente
- Claude Code: Herramienta MCP para el agente
- Codex: Herramienta MCP para el agente
- Antigravity: Herramienta MCP para el agente
- Modelos locales: La función básica no necesita un modelo. El MCP remoto documenta Claude Code y Codex y enruta por región; empieza consultando datos antes de permitir cambios
- Coste: El coste depende del proveedor o la ruta. Cada producto tiene cupos y precios; AI y servicios adicionales pueden consumir créditos; el MCP no paga esos consumos con el plan del agente
- Equipo: Preparación según la ruta elegida. Cuenta y región de datos; SDK o snippet; cliente MCP opcional
**Repo:** https://github.com/PostHog/posthog

**Instalación** [+]:

```
npx -y @posthog/wizard@latest
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Entender abandono en un flujo de registro; Revisar errores y sesiones de una app
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Registra un evento ficticio y construye un embudo de dos pasos en un proyecto de prueba
**Qué comprobar:** Puedes ver cada evento y cómo se calcula el embudo
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `claude-code`, `activepieces`, `metabase`, `claude-seo`, `marketingskills`, `mautic`

## `pythia`
role=platform · exec=local · setup=heavy · mcp=True · prov=— · tags=osint,typescript

**Qué es:** Plataforma local que reúne fuentes de actualidad y genera escenarios con motores de inteligencia y predicción.
**Stack:** Ollama con modelo descargado; Python y uv; checkout Osiris; dependencias del script
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. El autor ofrece feeds sin claves y modelo local; eso consume hardware y depende de disponibilidad de fuentes
- Claude Code: Herramienta MCP para el agente
- Codex: Herramienta MCP para el agente
- Antigravity: Herramienta MCP para el agente
- Modelos locales: Modelos locales documentados. Las predicciones son resultados generados y no probabilidades verificadas; MCP stdio permite consultar el motor desde los clientes
- Coste: Sin pago a un modelo en la ruta básica. El autor ofrece feeds sin claves y modelo local; eso consume hardware y depende de disponibilidad de fuentes
- Equipo: Preparación según la ruta elegida. Ollama con modelo descargado; Python y uv; checkout Osiris; dependencias del script
**Repo:** https://github.com/jangles-byte/Pythia

**Instalación** [+]:

```
git clone https://github.com/jangles-byte/Pythia && cd Pythia
cp .env.example .env          # sensible defaults — no keys needed
./run-all.sh                  # starts Osiris + the engine and opens the UI
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Resumir fuentes públicas con un LLM local; Comparar escenarios sobre un conjunto de eventos
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Consulta un resumen del estado observado y separa los eventos de los escenarios generados
**Qué comprobar:** Cada evento tiene origen y los escenarios se identifican como hipótesis
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `osiris`, `mirofish`, `ollama`, `claude-code`, `gods-eye-view`

## `qgis`
role=app · exec=local · setup=easy · mcp=False · prov=— · tags=dataviz,cpp,app,maps

**Qué es:** Sistema de información geográfica libre y multiplataforma: gestión de datos espaciales, cartografía, análisis, Python y QGIS Server.
**Stack:** C++, CMakeLists.txt, requirements.txt
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La función básica es software o material que no necesita llamar a un modelo de IA.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. La función básica no depende de un modelo de lenguaje. No se presenta como un asistente de IA autónomo.
- Coste: Sin pago a un modelo en la ruta básica. No exige consumo de un modelo en esa ruta. Revisar licencia, alojamiento, cuentas y servicios externos.
- Equipo: Equipo normal; revisar dependencias. Comprueba sistema operativo, memoria, disco y dependencias de la distribución elegida.
**Repo:** https://github.com/qgis/QGIS

**Instalación** [+]:

```
git clone https://github.com/qgis/QGIS.git
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: preparar y analizar capas geográficas para un estudio o mapa impreso; publicar servicios de mapas WMS/WFS con QGIS Server
**Evita si:** necesitas una instalación sin cuentas ni dependencias adicionales
**Primera prueba propuesta:** Instala QGIS, carga una capa GeoJSON y un mapa base, y exporta un mapa en PDF.
**Qué comprobar:** El PDF contiene el mapa con la capa estilizada, leyenda y escala.
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `leaflet`, `maplibre`, `webodm`, `duckdb`, `natural-earth-vector`

## `recharts`
role=library · exec=local · setup=easy · mcp=False · prov=— · tags=dataviz,react,typescript

**Qué es:** Librería de gráficos para React construida con D3, declarativa y componible.
**Stack:** React; Node; react-is compatible; datos de prueba
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. No usa modelo ni API; la fuente de datos se presupuesta aparte
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. El signo $ del ejemplo es un indicador de terminal y no parte del comando; ajusta react-is a la versión de React
- Coste: Sin pago a un modelo en la ruta básica. No usa modelo ni API; la fuente de datos se presupuesta aparte
- Equipo: Preparación según la ruta elegida. React; Node; react-is compatible; datos de prueba
**Repo:** https://github.com/recharts/recharts

**Instalación** [+]:

```
# latest stable
npm install recharts react-is
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Visualizar una serie de ventas; Comparar categorías en un dashboard React
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Dibuja una línea con cinco valores y comprueba etiquetas y tooltip
**Qué comprobar:** Los puntos corresponden a los datos y el gráfico cabe en móvil
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `ui`, `d3`, `tailwindcss`, `mui`, `mantine`
**Alternativas (elige una):** `chart-js`, `echarts`

## `recon-ng`
role=app · exec=local · setup=medium · mcp=False · prov=— · tags=osint,python,security,cli

**Qué es:** Framework modular de reconocimiento web OSINT con espacios de trabajo, base de datos y módulos al estilo de Metasploit.
**Stack:** Python, Dockerfile, docker-compose.yml
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La función básica es software o material que no necesita llamar a un modelo de IA.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. La función básica no depende de un modelo de lenguaje. No se presenta como un asistente de IA autónomo.
- Coste: Sin pago a un modelo en la ruta básica. No exige consumo de un modelo en esa ruta. Revisar licencia, alojamiento, cuentas y servicios externos.
- Equipo: Equipo normal; revisar dependencias. Comprueba sistema operativo, memoria, disco y dependencias de la distribución elegida.
**Repo:** https://github.com/lanmaster53/recon-ng

**Instalación** [?]:

```
Seguir la instalación original: https://github.com/lanmaster53/recon-ng/blob/master/README.md
```

_No se adivina el paquete ni se ejecuta un despliegue por el nombre del repo._

**Elige si:** Tu objetivo encaja con estos ejemplos: organizar un reconocimiento OSINT autorizado en espacios de trabajo reproducibles; automatizar consultas a varias fuentes con módulos y claves de API
**Evita si:** necesitas una instalación sin cuentas ni dependencias adicionales
**Primera prueba propuesta:** Instala las dependencias del README, crea un espacio de trabajo e instala un módulo pasivo del marketplace.
**Qué comprobar:** El módulo se ejecuta y sus resultados aparecen en la tabla correspondiente del espacio de trabajo.
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `theharvester`, `duckdb`, `claude-code`

## `redash`
role=platform · exec=local · setup=medium · mcp=False · prov=— · tags=analytics,dataviz,typescript

**Qué es:** Herramienta para consultar cualquier fuente de datos con SQL, visualizar y compartir dashboards.
**Stack:** Servidor según guía; fuente de datos; SQL básico
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. No requiere modelo; servidor, fuentes y ejecución de consultas pueden costar
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. La facilidad de consumir un dashboard no elimina la necesidad de preparar consultas y conexiones correctas
- Coste: Sin pago a un modelo en la ruta básica. No requiere modelo; servidor, fuentes y ejecución de consultas pueden costar
- Equipo: Preparación según la ruta elegida. Servidor según guía; fuente de datos; SQL básico
**Repo:** https://github.com/getredash/redash

**Instalación** [+]:

```
docker-compose up -d
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Compartir consultas de negocio; Crear dashboards a partir de fuentes SQL
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Ejecuta una consulta sobre una tabla ficticia y conviértela en una gráfica
**Qué comprobar:** Puedes revisar consulta, filas y visualización del mismo resultado
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `duckdb`, `supabase`, `activepieces`
**Alternativas (elige una):** `metabase`, `superset`

## `sherlock`
role=app · exec=local · setup=easy · mcp=False · prov=— · tags=osint,python,cli,security

**Qué es:** CLI OSINT que busca un nombre de usuario en más de 400 redes sociales y sitios para localizar cuentas asociadas.
**Stack:** Python, Dockerfile, pyproject.toml
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La función básica es software o material que no necesita llamar a un modelo de IA.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. La función básica no depende de un modelo de lenguaje. No se presenta como un asistente de IA autónomo.
- Coste: Sin pago a un modelo en la ruta básica. No exige consumo de un modelo en esa ruta. Revisar licencia, alojamiento, cuentas y servicios externos.
- Equipo: Equipo normal; revisar dependencias. Comprueba sistema operativo, memoria, disco y dependencias de la distribución elegida.
**Repo:** https://github.com/sherlock-project/sherlock

**Instalación** [+]:

```
pipx install sherlock-project
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: comprobar dónde está registrado un nombre de usuario propio o de tu marca; iniciar una investigación OSINT autorizada a partir de un alias
**Evita si:** necesitas una instalación sin cuentas ni dependencias adicionales
**Primera prueba propuesta:** Instala con `pipx install sherlock-project` y busca un nombre de usuario propio.
**Qué comprobar:** La salida lista las URL de los perfiles encontrados y guarda un archivo de resultados.
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `theharvester`, `claude-code`, `duckdb`
**Alternativas (elige una):** `maigret`

## `superset`
role=platform · exec=local · setup=medium · mcp=False · prov=— · tags=analytics,dataviz,python,docker

**Qué es:** Plataforma de exploración y visualización de datos de Apache, alternativa abierta a Tableau.
**Stack:** Entorno del quickstart; motor SQL; driver de conexión; datos ficticios
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. El BI básico no necesita modelo; servidor, base y consultas pueden generar gasto
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. Instala el driver de la base elegida y usa credenciales de lectura para la primera prueba
- Coste: Sin pago a un modelo en la ruta básica. El BI básico no necesita modelo; servidor, base y consultas pueden generar gasto
- Equipo: Preparación según la ruta elegida. Entorno del quickstart; motor SQL; driver de conexión; datos ficticios
**Repo:** https://github.com/apache/superset

**Instalación** [+]:

```
docker compose -f docker-compose-image-tag.yml up
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Explorar métricas de una base SQL; Compartir un dashboard interno
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Conecta una tabla de ventas ficticias y crea un gráfico por mes
**Qué comprobar:** El gráfico coincide con una suma SQL verificable
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `duckdb`, `wrenai`, `echarts`, `hudi`, `kestra`, `deck.gl`
**Alternativas (elige una):** `metabase`, `redash`

## `theharvester`
role=app · exec=local · setup=easy · mcp=False · prov=— · tags=osint,python,security,cli

**Qué es:** Herramienta OSINT de reconocimiento que reúne correos, subdominios, IP y nombres de un dominio desde buscadores, certificados y fuentes públicas.
**Stack:** Python, Dockerfile, docker-compose.yml, pyproject.toml
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La función básica es software o material que no necesita llamar a un modelo de IA.
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. La función básica no depende de un modelo de lenguaje. No se presenta como un asistente de IA autónomo.
- Coste: Sin pago a un modelo en la ruta básica. No exige consumo de un modelo en esa ruta. Revisar licencia, alojamiento, cuentas y servicios externos.
- Equipo: Equipo normal; revisar dependencias. Comprueba sistema operativo, memoria, disco y dependencias de la distribución elegida.
**Repo:** https://github.com/laramies/theHarvester

**Instalación** [+]:

```
docker compose up --build -d
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: inventariar la superficie expuesta de tu propio dominio; fase inicial de reconocimiento en una auditoría de seguridad autorizada
**Evita si:** necesitas una instalación sin cuentas ni dependencias adicionales
**Primera prueba propuesta:** Clona el repositorio, ejecuta `uv sync` y lanza la búsqueda de ejemplo con las fuentes pasivas crtsh y certspotter sobre un dominio propio.
**Qué comprobar:** La terminal informa del resultado de cada fuente y lista subdominios encontrados.
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `sherlock`, `maigret`, `katana`, `recon-ng`

## `umami`
role=platform · exec=local · setup=easy · mcp=False · prov=— · tags=analytics,typescript,docker

**Qué es:** Analítica web y de producto respetuosa con la privacidad, sin cookies, alternativa a Google Analytics.
**Stack:** Node >=20.19; pnpm; PostgreSQL >=12.14; configuración .env
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. La analítica básica no exige IA; hosting, base de datos y Umami Cloud pueden costar
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. Configura DATABASE_URL y APP_SECRET antes de build; cambia la contraseña inicial cuando lo solicite
- Coste: El coste depende del proveedor o la ruta. La analítica básica no exige IA; hosting, base de datos y Umami Cloud pueden costar
- Equipo: Preparación según la ruta elegida. Node >=20.19; pnpm; PostgreSQL >=12.14; configuración .env
**Repo:** https://github.com/umami-software/umami

**Instalación** [+]:

```
git clone https://github.com/umami-software/umami.git
cd umami
pnpm install
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Medir visitas de una web; Comparar campañas mediante eventos propios
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Añade el script a una página propia de prueba y genera un evento ficticio
**Qué comprobar:** El panel recibe la visita y el evento del sitio correcto
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `metabase`, `grafana`, `activepieces`
**Alternativas (elige una):** `plausible`, `matomo`

## `uplot`
role=library · exec=local · setup=easy · mcp=False · prov=— · tags=dataviz,javascript

**Qué es:** Permite visualizar series temporales, líneas, áreas y otros formatos en una página. Su rendimiento depende del volumen, configuración, navegador y equipo; conviene medirlo con una muestra representativa.
**Stack:** JavaScript; datos temporales ordenados; estilos y build distribuidos
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. No usa modelo ni servicios por defecto; los datos y el alojamiento son aparte
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. Las cifras de rapidez del autor dependen de datos, navegador y equipo; no se garantiza rendimiento sin penalización
- Coste: Sin pago a un modelo en la ruta básica. No usa modelo ni servicios por defecto; los datos y el alojamiento son aparte
- Equipo: Preparación según la ruta elegida. JavaScript; datos temporales ordenados; estilos y build distribuidos
**Repo:** https://github.com/leeoniya/uPlot

**Instalación** [?]:

```
Seguir la instalación original: https://github.com/leeoniya/uPlot/blob/master/README.md
```

_No se adivina el paquete ni se ejecuta un despliegue por el nombre del repo._

**Elige si:** Tu objetivo encaja con estos ejemplos: Mostrar métricas temporales de un sensor; Comparar rendimiento de gráficas con tus propios datos
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Grafica una serie de cien puntos y comprueba tiempos y escala
**Qué comprobar:** El cursor y los valores corresponden a los datos originales
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `grafana`, `swr`, `duckdb`

## `webodm`
role=platform · exec=local · setup=heavy · mcp=False · prov=— · tags=geoespacial,server,python

**Qué es:** Interfaz para procesar fotografías aéreas y obtener mapas y modelos con el ecosistema de OpenDroneMap.
**Stack:** Instalador oficial o Docker; RAM y disco según fotografías; dataset de prueba
**Acceso y costes:**
- API de IA: Sin clave propia de API de IA en la ruta básica. Los instaladores oficiales actuales se anuncian gratuitos; hardware, soporte o servicios externos pueden costar
- Claude Code: Integración no documentada
- Codex: Integración no documentada
- Antigravity: Integración no documentada
- Modelos locales: La función básica no necesita un modelo. El autor distingue los instaladores actuales de productos cobrados por terceros; no extrapoles tutoriales antiguos sin comprobar el origen
- Coste: El coste depende del proveedor o la ruta. Los instaladores oficiales actuales se anuncian gratuitos; hardware, soporte o servicios externos pueden costar
- Equipo: Preparación según la ruta elegida. Instalador oficial o Docker; RAM y disco según fotografías; dataset de prueba
**Repo:** https://github.com/WebODM/WebODM

**Instalación** [+]:

```
git clone https://github.com/WebODM/WebODM --config core.autocrlf=input --depth 1
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Procesar imágenes de dron desde una interfaz; Comparar resultados de dos vuelos de práctica
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Carga un conjunto pequeño de fotos propias y revisa el informe de procesamiento
**Qué comprobar:** Puedes abrir ortofoto, nube y reporte de calidad del mismo trabajo
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `blender`, `three.js`, `marimo`, `leaflet`, `qgis`

## `wrenai`
role=platform · exec=hybrid · setup=medium · mcp=False · prov=openai,local · tags=analytics,data,agents,python

**Qué es:** BI generativo: convierte preguntas en SQL fiable a través de una capa semántica gobernada.
**Stack:** Python; Node para skills; base o muestra jaffle_shop; agente
**Acceso y costes:**
- API de IA: Depende de la ruta elegida. La skill usa el agente; conectores, bases, modelos opcionales y servicios gestionados pueden costar según ruta
- Claude Code: Dentro del agente: skills o instrucciones
- Codex: Dentro del agente: skills o instrucciones
- Antigravity: Dentro del agente: skills o instrucciones
- Modelos locales: Modelo local no documentado. La capa semántica no garantiza SQL correcto sin definiciones y revisión; la guía actual usa CLI más skills, no solo una app de chat
- Coste: El coste depende del proveedor o la ruta. La skill usa el agente; conectores, bases, modelos opcionales y servicios gestionados pueden costar según ruta
- Equipo: Preparación según la ruta elegida. Python; Node para skills; base o muestra jaffle_shop; agente
**Repo:** https://github.com/Canner/WrenAI

**Instalación** [+]:

```
pip install wrenai

npx skills add Canner/WrenAI
```

_Comando documentado en la fuente revisada; no equivale a una prueba de instalación._

**Elige si:** Tu objetivo encaja con estos ejemplos: Definir ingresos de forma consistente; Crear dashboards desde preguntas de negocio
**Evita si:** Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo
**Primera prueba propuesta:** Pide usar la muestra jaffle_shop y explica una métrica antes de generar su consulta
**Qué comprobar:** Puedes revisar definición, SQL y resultado sobre la muestra
Revisión documental individual; instalación no ejecutada por Alexandría.
**Combina con:** `claude-code`, `duckdb`, `langchain`, `superset`
**Alternativas (elige una):** `auto-ontology`
