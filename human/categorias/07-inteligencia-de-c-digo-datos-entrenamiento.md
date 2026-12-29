[Inicio](../README.md) · [Rutas por objetivo](../rutas.md) · [Acceso y costes](../acceso.md)

# Entender código y comprobar su calidad

Índices de código, análisis, calidad, benchmarks y herramientas de desarrollo. Empieza por comprender el proyecto y después elige qué comprobaciones necesitas.

34 repos · 3 secciones

## Puntos de partida

Opciones editoriales para empezar a comparar. Elige por tu objetivo y acceso; no por las estrellas.

| Repo | Qué hace | Acceso básico |
|---|---|---|
| [Repomix](../fichas/repomix.md) | Empaqueta un repositorio entero en un solo archivo listo para pasarlo a un LLM. | Sin clave propia de API de IA en la ruta básica |
| [ast-grep](../fichas/ast-grep.md) | CLI en Rust para búsqueda estructural, lint y reescritura de código usando patrones que parecen código. | Sin clave propia de API de IA en la ruta básica |
| [GitHub CLI](../fichas/cli.md) | CLI oficial de GitHub para trabajar con PRs, issues, Actions y repos desde la terminal. | Sin clave propia de API de IA en la ruta básica |

## Secciones

- [Entender y empaquetar código para agentes](#entender-y-empaquetar-código-para-agentes) — 8 repos
- [Calidad, seguridad y benchmarks de código](#calidad-seguridad-y-benchmarks-de-código) — 15 repos
- [CLIs y SDKs de desarrollo](#clis-y-sdks-de-desarrollo) — 11 repos

## Entender y empaquetar código para agentes

| Repo | Para qué sirve | Elígelo si… | API de IA |
|---|---|---|---|
| [Repomix](../fichas/repomix.md) | Empaqueta un repositorio entero en un solo archivo listo para pasarlo a un LLM. | Tu objetivo encaja con estos ejemplos: Preparar contexto de código para una consulta; Compartir una muestra reproducible de un proyecto | Sin clave propia de API de IA en la ruta básica |
| [graphify](../fichas/graphify.md) | CLI y skill que convierten código y documentos en un grafo consultable; el código se analiza localmente con AST y la extracción semántica tiene rutas separadas. | Tu objetivo encaja con estos ejemplos: Explorar impacto de un cambio; Relacionar documentación y estructura de código | API de IA opcional |
| [codegraph](../fichas/codegraph.md) | CLI que indexa tu código en local para que los asistentes de IA entiendan estructura y flujo sin leer cada archivo. | Tu objetivo encaja con estos ejemplos: Preparar una refactorización; Encontrar rutas de ejecución de un proyecto | API de IA opcional |
| [codebase-memory-mcp](../fichas/codebase-memory-mcp.md) | Motor local de inteligencia de código que conecta código, docs e infraestructura en un grafo persistente para agentes. | Tu objetivo encaja con estos ejemplos: Navegar dependencias de código; Seleccionar pruebas afectadas por un cambio | API de IA opcional |
| [GitNexus](../fichas/gitnexus.md) | Explora flujos de ejecución y previsualiza renombrados semánticos con el índice de GitNexus. El visor web se conecta al servidor del CLI. | Necesitas seguir un flujo de ejecución en el visor y revisar un renombrado semántico sobre el mismo índice. | Sin clave propia de API de IA en la ruta básica |
| [tree-sitter](../fichas/tree-sitter.md) | Sistema de parsing incremental para herramientas de programación, base de editores y agentes de código. | Tu objetivo encaja con estos ejemplos: Construir un analizador de código; Extraer símbolos para una herramienta de edición | Sin clave propia de API de IA en la ruta básica |
| [floorplan](../fichas/floorplan.md) | Herramienta para que Claude o Codex genere un mapa interactivo y explicado de las partes y relaciones de un proyecto. | Tu objetivo encaja con estos ejemplos: Explicar la arquitectura a alguien nuevo; Encontrar dónde se inicia una petición de la interfaz | Sin clave propia de API de IA en la ruta básica |
| [Spanner Code Graph](../fichas/spannercg.md) | Crea un grafo de funciones y referencias del código que varios agentes pueden consultar. Tiene una ruta de pruebas local con Spanner Omni. | Tu objetivo encaja con estos ejemplos: Indexar un proyecto ficticio de dos archivos y localizar qué función llama a otra.; Evaluar si dos agentes de un equipo podrían consultar las relaciones del mismo código sin reconstruir un índice por persona. | Sin clave propia de API de IA en la ruta básica |

## Calidad, seguridad y benchmarks de código

| Repo | Para qué sirve | Elígelo si… | API de IA |
|---|---|---|---|
| [ast-grep](../fichas/ast-grep.md) | CLI en Rust para búsqueda estructural, lint y reescritura de código usando patrones que parecen código. | Tu objetivo encaja con estos ejemplos: Migrar llamadas de una API; Aplicar reglas de lint personalizadas | Sin clave propia de API de IA en la ruta básica |
| [Bun](../fichas/bun.md) | Ejecuta JavaScript y TypeScript y reúne pruebas, análisis de código, formato y revisión de tipos en una misma herramienta de terminal. | Tu objetivo encaja con estos ejemplos: Probar que un cálculo de totales con datos inventados devuelve el mismo importe antes y después de un cambio.; Comprobar el formato de un proyecto web en una rama de prueba sin reescribir los archivos. | Sin clave propia de API de IA en la ruta básica |
| [Open Code Review](../fichas/open-code-review.md) | Revisa cambios de código con reglas y un informe guiado, usando su propio proveedor de IA o el asistente de programación que ya tienes. | Tu objetivo encaja con estos ejemplos: Revisar condiciones de error en un cambio de ejemplo.; Preparar una lista de comprobaciones para una PR de un proyecto propio. | API de IA opcional |
| [Ruff](../fichas/ruff.md) | Linter y formateador de Python escrito en Rust, compatible con Flake8, isort y Black, con más de 900 reglas según su README. | Tu objetivo encaja con estos ejemplos: sustituir Flake8, isort y Black por una sola herramienta en un proyecto; revisar y corregir el código que genera un agente antes de cada commit | Sin clave propia de API de IA en la ruta básica |
| [Lighthouse](../fichas/lighthouse.md) | Analiza una página web y genera un informe con comprobaciones de rendimiento, accesibilidad y prácticas para mejorarla. | Tu objetivo encaja con estos ejemplos: Revisar si los botones de una página de prueba tienen nombre accesible.; Medir si una imagen optimizada cambia el rendimiento del mismo sitio. | Sin clave propia de API de IA en la ruta básica |
| [Gitleaks](../fichas/gitleaks.md) | Detector de secretos (contraseñas, claves de API, tokens) en repositorios git, archivos y stdin, usable como hook o acción de CI. | Tu objetivo encaja con estos ejemplos: revisar el historial de un repositorio antes de hacerlo público; bloquear commits que contengan claves con un hook pre-commit | Sin clave propia de API de IA en la ruta básica |
| [TruffleHog](../fichas/trufflehog.md) | Busca, clasifica, verifica y analiza credenciales filtradas en git, chats, wikis, logs, almacenes de objetos y sistemas de archivos. | Tu objetivo encaja con estos ejemplos: auditar los repositorios de una organización en busca de claves activas; revisar buckets o logs exportados antes de compartirlos | Sin clave propia de API de IA en la ruta básica |
| [Biome](../fichas/biome.md) | Formateador y linter en un solo binario para JavaScript, TypeScript, JSX, JSON, CSS, GraphQL y más, usable por CLI y LSP. | Tu objetivo encaja con estos ejemplos: sustituir ESLint y Prettier en un proyecto web por una sola herramienta; formatear y revisar el código que genera un agente antes de abrir un PR | Sin clave propia de API de IA en la ruta básica |
| [Vitest](../fichas/vitest.md) | Ejecuta pruebas de JavaScript y TypeScript para comprobar que una función de tu proyecto devuelve el resultado esperado. | Tu objetivo encaja con estos ejemplos: Probar el cálculo de un total usando valores de ejemplo.; Verificar que una función devuelva cero al recibir una lista vacía. | Sin clave propia de API de IA en la ruta básica |
| [pre-commit](../fichas/pre-commit.md) | Framework para gestionar y ejecutar hooks de git multilenguaje antes de cada commit: linters, formateadores y escáneres declarados en YAML. | Tu objetivo encaja con estos ejemplos: obligar a pasar formato, lint y escaneo de secretos antes de cada commit; aplicar las mismas comprobaciones en local y en CI | Sin clave propia de API de IA en la ruta básica |
| [Knip](../fichas/knip.md) | Señala archivos, dependencias y exportaciones sin uso en proyectos JavaScript o TypeScript para revisar qué se puede retirar. | Tu objetivo encaja con estos ejemplos: Encontrar un archivo auxiliar que quedó sin uso en una aplicación de ejemplo.; Revisar una dependencia tras sustituir la función que la utilizaba. | Sin clave propia de API de IA en la ruta básica |
| [SonarQube Community Build](../fichas/sonarqube.md) | Plataforma de inspección continua de calidad y seguridad del código: análisis estático de bugs, vulnerabilidades y mantenibilidad en muchos lenguajes. | Tu objetivo encaja con estos ejemplos: vigilar la calidad y seguridad de un repositorio en cada PR; revisar el código generado por IA con reglas consistentes antes de fusionarlo | Sin clave propia de API de IA en la ruta básica |
| [dependency-cruiser](../fichas/dependency-cruiser.md) | Dibuja dependencias entre módulos de JavaScript o TypeScript y comprueba reglas de arquitectura como evitar ciclos entre archivos. | Tu objetivo encaja con estos ejemplos: Detectar un ciclo sencillo en un módulo JavaScript de prueba.; Comprobar que los archivos de una capa de interfaz conserven las dependencias que permite el diseño. | Sin clave propia de API de IA en la ruta básica |
| [SWE-bench](../fichas/swe-bench.md) | Benchmark para evaluar si los modelos resuelven issues reales de GitHub. | Tu objetivo encaja con estos ejemplos: Comparar soluciones a issues reproducibles; Estudiar evaluación de agentes de programación | API de IA opcional |
| [TLA-ts](../fichas/tla-ts.md) | Convierte ejemplos de TypeScript o JavaScript a TLA+ para comprobar reglas de estado, como que un contador se mantenga en un rango. | Tu objetivo encaja con estos ejemplos: Ver cómo las acciones de sumar y quitar una reacción se representan en un modelo de estados.; Modelar una cola ficticia y comprobar una regla que limita su tamaño en escenarios pequeños. | Sin clave propia de API de IA en la ruta básica |

## CLIs y SDKs de desarrollo

| Repo | Para qué sirve | Elígelo si… | API de IA |
|---|---|---|---|
| [GitHub CLI](../fichas/cli.md) | CLI oficial de GitHub para trabajar con PRs, issues, Actions y repos desde la terminal. | Tu objetivo encaja con estos ejemplos: Consultar issues desde terminal; Revisar ejecuciones de Actions | Sin clave propia de API de IA en la ruta básica |
| [fzf](../fichas/fzf.md) | Buscador difuso de línea de comandos y kit de interfaces de terminal para seleccionar archivos, historial o cualquier lista de forma interactiva. | Tu objetivo encaja con estos ejemplos: buscar archivos y comandos del historial al instante en la terminal; construir menús interactivos en scripts de shell | Sin clave propia de API de IA en la ruta básica |
| [lazygit](../fichas/lazygit.md) | Interfaz de terminal sencilla para git: preparar fragmentos o líneas, rebase interactivo, cherry-pick y gestión de ramas con atajos. | Tu objetivo encaja con estos ejemplos: revisar y preparar por partes los cambios que hizo un agente antes de confirmarlos; hacer rebases interactivos y deshacer operaciones sin recordar comandos | Sin clave propia de API de IA en la ruta básica |
| [ripgrep](../fichas/ripgrep.md) | Búsqueda recursiva de texto por expresiones regulares muy rápida que respeta .gitignore y omite archivos ocultos y binarios. | Tu objetivo encaja con estos ejemplos: localizar todas las apariciones de una función en un repositorio grande; buscar texto en miles de archivos de logs o notas en segundos | Sin clave propia de API de IA en la ruta básica |
| [Pake](../fichas/pake.md) | Convierte una página web o una carpeta con tu web estática en una app de escritorio ligera para macOS, Windows o Linux con un solo comando. | Tu objetivo encaja con estos ejemplos: Convertir una página de inicio propia en una app con icono y ventana propios; Empaquetar la carpeta dist de una presentación o herramienta web estática para usarla sin abrir el navegador | Sin clave propia de API de IA en la ruta básica |
| [openai-python](../fichas/openai-python.md) | SDK oficial de OpenAI para Python, tipado, con chat, embeddings, imágenes, audio y Responses API. | Tu objetivo encaja con estos ejemplos: Integrar respuestas de IA en una app Python; Procesar audio o imágenes desde código | API de IA necesaria |
| [npkill](../fichas/npkill.md) | Muestra cuánto espacio ocupan carpetas generadas por herramientas de desarrollo y permite revisarlas antes de eliminar residuos. | quieres revisar qué carpetas de dependencias ocupan más espacio en un proyecto de prueba | Sin clave propia de API de IA en la ruta básica |
| [APScheduler](../fichas/apscheduler.md) | Programa funciones Python para un horario, un intervalo o una fecha concreta dentro de una aplicación propia. | tu aplicación sigue en ejecución y necesita activar una función a una hora concreta | Sin clave propia de API de IA en la ruta básica |
| [Requests Cache](../fichas/requests-cache.md) | Guarda respuestas de solicitudes Python para reutilizarlas cuando sean válidas y reducir viajes repetidos a un servicio HTTP. | tu programa ya usa Requests y quieres reducir descargas repetidas con una sesión de caché local | Sin clave propia de API de IA en la ruta básica |
| [PyBreaker](../fichas/pybreaker.md) | Protege una integración Python con un interruptor que pausa llamadas tras varios fallos y después permite comprobar si volvió el servicio. | una dependencia falla repetidamente y necesitas dejar de llamarla por un tiempo | Sin clave propia de API de IA en la ruta básica |
| [Hishel](../fichas/hishel.md) | Añade caché a peticiones HTTP de Python con políticas de expiración y adaptadores de almacenamiento reutilizables. | quieres comprobar cómo responde tu cliente HTTP a distintas políticas de caché | Sin clave propia de API de IA en la ruta básica |

## Recetas relacionadas

- [Análisis de repos grandes](../playbooks/analisis-de-repos-grandes.md) — Que un agente de código entienda una base de código enorme sin gastar todo su contexto.

[Comparar alternativas](../comparativas/README.md) · [Cómo empezar](../instalar.md)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
