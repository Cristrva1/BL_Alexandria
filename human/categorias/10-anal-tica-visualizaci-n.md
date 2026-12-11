[Inicio](../README.md) · [Rutas por objetivo](../rutas.md) · [Acceso y costes](../acceso.md)

# Dashboards, analítica y mapas

Analítica web, BI, gráficos y herramientas geoespaciales. Medir visitas, consultar un negocio y procesar fotografías para crear mapas requieren piezas diferentes.

36 repos · 6 secciones

## Puntos de partida

Opciones editoriales para empezar a comparar. Elige por tu objetivo y acceso; no por las estrellas.

| Repo | Qué hace | Acceso básico |
|---|---|---|
| [Umami](../fichas/umami.md) | Analítica web y de producto respetuosa con la privacidad, sin cookies, alternativa a Google Analytics. | Sin clave propia de API de IA en la ruta básica |
| [Apache Superset](../fichas/superset.md) | Plataforma de exploración y visualización de datos de Apache, alternativa abierta a Tableau. | Sin clave propia de API de IA en la ruta básica |
| [WrenAI](../fichas/wrenai.md) | BI generativo: convierte preguntas en SQL fiable a través de una capa semántica gobernada. | Depende de la ruta elegida |
| [Recharts](../fichas/recharts.md) | Librería de gráficos para React construida con D3, declarativa y componible. | Sin clave propia de API de IA en la ruta básica |

## Secciones

- [Analítica web y de producto](#analítica-web-y-de-producto) — 4 repos
- [BI, dashboards y chat con datos](#bi-dashboards-y-chat-con-datos) — 7 repos
- [Librerías de gráficos](#librerías-de-gráficos) — 6 repos
- [Recursos y casos de uso](#recursos-y-casos-de-uso) — 3 repos
- [Inteligencia de fuentes abiertas y mapas](#inteligencia-de-fuentes-abiertas-y-mapas) — 7 repos
- [Datos geoespaciales, fotogrametría y mapas](#datos-geoespaciales-fotogrametría-y-mapas) — 9 repos

## Analítica web y de producto

| Repo | Para qué sirve | Elígelo si… | API de IA |
|---|---|---|---|
| [Umami](../fichas/umami.md) | Analítica web y de producto respetuosa con la privacidad, sin cookies, alternativa a Google Analytics. | Tu objetivo encaja con estos ejemplos: Medir visitas de una web; Comparar campañas mediante eventos propios | Sin clave propia de API de IA en la ruta básica |
| [posthog](../fichas/posthog.md) | Plataforma de product analytics y eventos para entender el comportamiento de usuarios, con funnels, session replay y feature flags en una sola suite. | Tu objetivo encaja con estos ejemplos: Entender abandono en un flujo de registro; Revisar errores y sesiones de una app | API de IA opcional |
| [Plausible Analytics](../fichas/plausible.md) | Analítica web ligera, sin cookies y centrada en la privacidad, en la nube o auto-hospedada. | Tu objetivo encaja con estos ejemplos: Medir una web de contenido; Comparar conversiones de una landing | Sin clave propia de API de IA en la ruta básica |
| [Matomo](../fichas/matomo.md) | Alternativa open source a Google Analytics con control total de los datos. | Tu objetivo encaja con estos ejemplos: Gestionar analítica en servidor propio; Crear informes de comportamiento de una web | Sin clave propia de API de IA en la ruta básica |

## BI, dashboards y chat con datos

| Repo | Para qué sirve | Elígelo si… | API de IA |
|---|---|---|---|
| [Apache Superset](../fichas/superset.md) | Plataforma de exploración y visualización de datos de Apache, alternativa abierta a Tableau. | Tu objetivo encaja con estos ejemplos: Explorar métricas de una base SQL; Compartir un dashboard interno | Sin clave propia de API de IA en la ruta básica |
| [WrenAI](../fichas/wrenai.md) | BI generativo: convierte preguntas en SQL fiable a través de una capa semántica gobernada. | Tu objetivo encaja con estos ejemplos: Definir ingresos de forma consistente; Crear dashboards desde preguntas de negocio | Depende de la ruta elegida |
| [Grafana](../fichas/grafana.md) | Plataforma de visualización y observabilidad para métricas, logs y trazas de múltiples fuentes. | Tu objetivo encaja con estos ejemplos: Observar consumo de un servicio; Compartir métricas de una operación | Sin clave propia de API de IA en la ruta básica |
| [metabase](../fichas/metabase.md) | Herramienta de dashboards y BI para explorar métricas de negocio conectando directamente a tus bases de datos sin escribir SQL. | Tu objetivo encaja con estos ejemplos: Explorar ventas sin escribir cada consulta SQL; Compartir un informe operativo | Sin clave propia de API de IA en la ruta básica |
| [Redash](../fichas/redash.md) | Herramienta para consultar cualquier fuente de datos con SQL, visualizar y compartir dashboards. | Tu objetivo encaja con estos ejemplos: Compartir consultas de negocio; Crear dashboards a partir de fuentes SQL | Sin clave propia de API de IA en la ruta básica |
| [NVIDIA Auto Ontology](../fichas/auto-ontology.md) | Redacta una ontología de negocio a partir de tus bases de datos y la ofrece a agentes por MCP, CLI y API para responder preguntas con su SQL. | Tu objetivo encaja con estos ejemplos: Dar a un agente definiciones comunes de ingresos, clientes y pedidos antes de que escriba SQL; Comprobar si una pregunta de negocio se puede responder con los datos disponibles antes de calcularla | Depende de la ruta elegida |
| [Evidence](../fichas/evidence.md) | BI como código: informes y visualizaciones interactivas escritos en SQL y Markdown, autoalojables o publicados en Evidence Studio. | Tu objetivo encaja con estos ejemplos: publicar informes de negocio versionados en git; generar dashboards con SQL que un agente de código puede editar | Sin clave propia de API de IA en la ruta básica |

## Librerías de gráficos

| Repo | Para qué sirve | Elígelo si… | API de IA |
|---|---|---|---|
| [Recharts](../fichas/recharts.md) | Librería de gráficos para React construida con D3, declarativa y componible. | Tu objetivo encaja con estos ejemplos: Visualizar una serie de ventas; Comparar categorías en un dashboard React | Sin clave propia de API de IA en la ruta básica |
| [D3.js](../fichas/d3.md) | Librería JavaScript para visualizaciones de datos a medida con SVG, Canvas y HTML. | Tu objetivo encaja con estos ejemplos: Diseñar una visualización a medida; Explorar relaciones entre datos con interacción | Sin clave propia de API de IA en la ruta básica |
| [Chart.js](../fichas/chart-js.md) | Librería JavaScript para dibujar gráficos en canvas dentro de una página o aplicación web. | Tu objetivo encaja con estos ejemplos: Añadir gráficos a una página sencilla; Comparar resultados por periodo | Sin clave propia de API de IA en la ruta básica |
| [echarts](../fichas/echarts.md) | Librería de visualización potente para gráficos y dashboards web (proyecto Apache), con decenas de tipos de gráfico y soporte de grandes volúmenes de datos. | Tu objetivo encaja con estos ejemplos: Construir un dashboard interactivo; Combinar mapa y estadísticas en una web | Sin clave propia de API de IA en la ruta básica |
| [Lightweight Charts](../fichas/lightweight-charts.md) | Dibuja series de precios, velas y volúmenes interactivos en un navegador a partir de datos que tú preparas para tu gráfico. | Tu objetivo encaja con estos ejemplos: Mostrar tres cierres ficticios en un panel educativo.; Dibujar velas inventadas junto a una serie de volumen para enseñar qué representa cada dato. | Sin clave propia de API de IA en la ruta básica |
| [uPlot](../fichas/uplot.md) | Biblioteca compacta de gráficos de series temporales en JavaScript, orientada a renderizar datos con Canvas y controles programables. | Tu objetivo encaja con estos ejemplos: Mostrar métricas temporales de un sensor; Comparar rendimiento de gráficas con tus propios datos | Sin clave propia de API de IA en la ruta básica |

## Recursos y casos de uso

| Repo | Para qué sirve | Elígelo si… | API de IA |
|---|---|---|---|
| [awesome-bigdata](../fichas/awesome-bigdata.md) | Directorio curado de frameworks, bases de datos y herramientas de big data, organizado por categorías para descubrir el ecosistema de datos a escala. | Tu objetivo encaja con estos ejemplos: Explorar el ecosistema de datos; Comparar motores antes de montar infraestructura | Sin clave propia de API de IA en la ruta básica |
| [awesome-dataviz](../fichas/awesome-dataviz.md) | Directorio curado de herramientas, librerías y recursos de visualización de datos recopilados por la comunidad. | Tu objetivo encaja con estos ejemplos: Encontrar una biblioteca de mapas; Comparar gráficos para React y JavaScript | Sin clave propia de API de IA en la ruta básica |
| [data-analyst-roadmap](../fichas/data-analyst-roadmap.md) | Hoja de ruta para aprender análisis de datos, con tecnologías, capacidades y orientación de carrera. | Tu objetivo encaja con estos ejemplos: Organizar un plan inicial de estudio; Identificar conocimientos para un primer proyecto | Sin clave propia de API de IA en la ruta básica |

## Inteligencia de fuentes abiertas y mapas

| Repo | Para qué sirve | Elígelo si… | API de IA |
|---|---|---|---|
| [Sherlock](../fichas/sherlock.md) | CLI OSINT que busca un nombre de usuario en más de 400 redes sociales y sitios para localizar cuentas asociadas. | Tu objetivo encaja con estos ejemplos: comprobar dónde está registrado un nombre de usuario propio o de tu marca; iniciar una investigación OSINT autorizada a partir de un alias | Sin clave propia de API de IA en la ruta básica |
| [gods-eye-view](../fichas/gods-eye-view.md) | Visualizador geoespacial en un globo 3D que reúne fuentes abiertas para explorar información espacial en el navegador. | Tu objetivo encaja con estos ejemplos: Explorar información geoespacial pública; Consultar el globo desde un agente MCP | API de IA opcional |
| [Maigret](../fichas/maigret.md) | Recopila un dossier sobre una persona a partir de un nombre de usuario comprobando miles de sitios y extrayendo datos públicos de los perfiles. | Tu objetivo encaja con estos ejemplos: auditar la huella pública de un alias propio; investigaciones OSINT autorizadas que requieren un informe consolidado | Sin clave propia de API de IA en la ruta básica |
| [theHarvester](../fichas/theharvester.md) | Herramienta OSINT de reconocimiento que reúne correos, subdominios, IP y nombres de un dominio desde buscadores, certificados y fuentes públicas. | Tu objetivo encaja con estos ejemplos: inventariar la superficie expuesta de tu propio dominio; fase inicial de reconocimiento en una auditoría de seguridad autorizada | Sin clave propia de API de IA en la ruta básica |
| [osiris](../fichas/osiris.md) | Panel OSINT que combina mapas, noticias, vuelos, sismos y otras fuentes públicas de eventos globales. | Tu objetivo encaja con estos ejemplos: Explorar noticias por ubicación; Comparar eventos públicos en un globo | API de IA opcional |
| [Recon-ng](../fichas/recon-ng.md) | Framework modular de reconocimiento web OSINT con espacios de trabajo, base de datos y módulos al estilo de Metasploit. | Tu objetivo encaja con estos ejemplos: organizar un reconocimiento OSINT autorizado en espacios de trabajo reproducibles; automatizar consultas a varias fuentes con módulos y claves de API | Sin clave propia de API de IA en la ruta básica |
| [Pythia](../fichas/pythia.md) | Plataforma local que reúne fuentes de actualidad y genera escenarios con motores de inteligencia y predicción. | Tu objetivo encaja con estos ejemplos: Resumir fuentes públicas con un LLM local; Comparar escenarios sobre un conjunto de eventos | Sin clave propia de API de IA en la ruta básica |

## Datos geoespaciales, fotogrametría y mapas

| Repo | Para qué sirve | Elígelo si… | API de IA |
|---|---|---|---|
| [Leaflet](../fichas/leaflet.md) | Biblioteca JavaScript ligera para mapas web interactivos: unos 40 kB, capas de teselas, marcadores, GeoJSON y un ecosistema enorme de plugins. | Tu objetivo encaja con estos ejemplos: añadir un mapa con marcadores y popups a una web; publicar datos GeoJSON propios sobre un mapa base de OpenStreetMap | Sin clave propia de API de IA en la ruta básica |
| [QGIS](../fichas/qgis.md) | Sistema de información geográfica libre y multiplataforma: gestión de datos espaciales, cartografía, análisis, Python y QGIS Server. | Tu objetivo encaja con estos ejemplos: preparar y analizar capas geográficas para un estudio o mapa impreso; publicar servicios de mapas WMS/WFS con QGIS Server | Sin clave propia de API de IA en la ruta básica |
| [deck.gl](../fichas/deck-gl.md) | Framework de visualización en WebGL2/WebGPU para grandes conjuntos de datos, con capas apilables sobre mapas y vistas 3D. | Tu objetivo encaja con estos ejemplos: visualizar millones de puntos geográficos con interacción fluida; crear mapas 3D de densidad o rutas en una web o cuaderno | Sin clave propia de API de IA en la ruta básica |
| [MapLibre GL JS](../fichas/maplibre.md) | Biblioteca abierta de mapas vectoriales interactivos en el navegador con renderizado GPU, nacida como fork de Mapbox GL JS antes de su cambio de licencia. | Tu objetivo encaja con estos ejemplos: publicar mapas vectoriales con estilo propio sin depender de un proveedor; crear mapas 3D con edificios y terreno en una web | Sin clave propia de API de IA en la ruta básica |
| [kepler.gl](../fichas/kepler-gl.md) | Herramienta web de exploración visual de grandes datos geográficos sin código, también usable como componente React y widget de Jupyter. | Tu objetivo encaja con estos ejemplos: explorar millones de viajes o eventos geolocalizados en el navegador; incrustar un explorador de mapas en una aplicación React o en un cuaderno | Sin clave propia de API de IA en la ruta básica |
| [ODM](../fichas/odm.md) | Herramientas para convertir fotografías aéreas en mapas, nubes de puntos, modelos 3D y modelos de elevación. | Tu objetivo encaja con estos ejemplos: Crear un mapa a partir de fotos de dron; Producir una nube de puntos para inspección | Sin clave propia de API de IA en la ruta básica |
| [WebODM](../fichas/webodm.md) | Interfaz para procesar fotografías aéreas y obtener mapas y modelos con el ecosistema de OpenDroneMap. | Tu objetivo encaja con estos ejemplos: Procesar imágenes de dron desde una interfaz; Comparar resultados de dos vuelos de práctica | Sin clave propia de API de IA en la ruta básica |
| [Natural Earth Vector](../fichas/natural-earth-vector.md) | Descarga capas vectoriales de dominio público para crear mapas de países, fronteras y rasgos geográficos a escala mundial. | Tu objetivo encaja con estos ejemplos: Preparar la capa de países de un mapa de referencia a escala mundial.; Crear una lámina educativa y resaltar México sin partir de una captura de pantalla. | Sin clave propia de API de IA en la ruta básica |
| [GlobalBuildingAtlas](../fichas/globalbuildingatlas.md) | Dataset global y código de procesamiento de edificios con polígonos, alturas y modelos tridimensionales LoD1. | Tu objetivo encaja con estos ejemplos: Explorar edificios en un GIS; Preparar una escena urbana de prueba | Sin clave propia de API de IA en la ruta básica |

## Recetas relacionadas

- [Marketing de agencia](../playbooks/marketing-de-agencia.md) — Operar campañas, contenido y email a escala con agentes y herramientas propias.
- [Web app moderna con IA](../playbooks/web-app-moderna-con-ia.md) — Construir un frontend pulido con chat o funciones de IA integradas.
- [Analítica de producto con IA](../playbooks/analitica-con-ia.md) — Medir el uso de tu producto y responder preguntas de negocio en lenguaje natural.

[Comparar alternativas](../comparativas/README.md) · [Cómo empezar](../instalar.md)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
