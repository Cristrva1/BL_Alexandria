# Revisión completa del catálogo (5 de diciembre de 2026)

Revisión en tres pasadas de los 976 repos públicos de Alexandría, más técnicas, sitios, recursos y prompts del manual. Fuente de verdad: `INDICE_IA.json` y `INDICE_IA.detalle.json`. Los datos de GitHub se consultaron el 5 de diciembre de 2026 con `gh api`. Cada retiro se volvió a comprobar con una llamada directa antes de aplicarlo.

Este informe recoge propuestas: el punto de aprobación es la revisión del cambio. Nada se publica en GitHub Pages hasta que se fusione.

## Integración del 10 de diciembre de 2026

El responsable aprobó los cuatro retiros de las pasadas 1 y 3 el 10 de diciembre. Sus fichas históricas conservan las fuentes y el motivo en `data/retired.json`. El catálogo de destino tenía siete altas posteriores y quedó en 980 fichas públicas.

La integración conservó la versión ampliada de la técnica de guion corto con la fuente de Andrew Stanton y combinó ambas revisiones del prompt sobre llamadas externas. En cuatro grupos de seguridad se conservaron los criterios de selección publicados antes de este informe. También se actualizó la ficha de Microsoft Agent Framework con el [aviso de reapertura y la versión de Python recomendada por Microsoft](https://devblogs.microsoft.com/agent-framework/microsoft-agent-framework-repository-update/).

## Umbrales

| Estado | Criterio |
|---|---|
| Activo | Último commit en la rama principal hace 12 meses o menos (después del 2025-12-05). |
| Vigilar | Entre 12 y 24 meses sin commits. |
| Inactivo | Más de 24 meses sin commits (antes del 2024-12-05). |
| Directorio desactualizado | Un repo con `role: directory` y más de 12 meses sin commits pasa a «a decidir». |
| Terminado y estable | Librería, formato, conjunto de datos o material de referencia de alcance cerrado. No tiene aviso de abandono, GHSA abierto ni issues graves sin respuesta que impidan usarlo hoy, y no depende de APIs, modelos o servicios que hayan cambiado. Se conserva aunque esté inactivo. |

**Se retira solo con evidencia dura:**
- repo archivado, 404 o deshabilitado;
- malware o suplantación;
- abandono declarado por los autores en un proyecto que antes se mantenía;
- sucesor oficial anunciado;
- en la pasada 3, duplicado de un repo claramente mejor que no aporta un caso distinto.

**Pasa a «a decidir»:**
- la inactividad sola;
- un aviso de seguridad (GHSA) que afecta a la última versión;
- el modo mantenimiento;
- la sospecha de inflado de estrellas sin confirmar;
- un aviso de «sin mantenimiento» presente desde la primera publicación.

Se respetaron las decisiones del propietario del 2026-11-16 y la revisión de grupos del 2026-11-27, salvo cuando hubo evidencia nueva.

## Método y límites

- **Datos de GitHub y triaje.** Se consultó con GraphQL y REST el estado de cada repo: archivado, id, owner, último commit en la rama principal, commits por año, releases, issues y avisos de seguridad del repositorio. También se buscaron en los primeros 6000 caracteres de cada README frases de abandono, de sucesor y de instalaciones con `curl | sh`. Con todo ello, un script marcó los casos.
- **Revisión por bloques.** Seis subagentes revisaron los casos marcados y las fichas de cada bloque de categorías, siguiendo criterios comunes. Otros dos revisaron las técnicas y el manual. Las decisiones se aplicaron con scripts de trabajo que no forman parte del repositorio; los commits de cada pasada son la referencia de lo que cambió.
- **Seguridad.** Solo se revisaron los avisos publicados en el propio repositorio (GHSA). No se revisaron las CVE de dependencias. Muchos rangos de versiones sin límite eran ruido: cada aviso marcado se comparó a mano con la última versión publicada.
- **Instalaciones con `curl | sh`.** Las unas 90 que hay descargan siempre del dominio o repo del propio proyecto. No hubo señales de malware ni de suplantación.
- **Inflado de estrellas.** Hoy la API de GitHub no devuelve la lista de quién da estrella. Solo se registran datos medidos (estrellas, observadores, commits, fechas de creación), sin afirmar inflado.
- **Enlaces.** Se comprobó el estado HTTP de las 5050 URL de las fichas, técnicas y manual. Las publicaciones de redes sociales (99) no se pueden comprobar automáticamente.

## Correcciones tras la revisión escéptica

Una revisión independiente del cambio encontró estos problemas, ya corregidos:

- **Crédito de los prompts.** La primera versión sustituía o borraba la «Idea de partida» de 28 prompts. Se restauró el crédito original y la documentación oficial pasó a un campo propio, «Referencia oficial».
- **Lotes de descripciones.** Los lotes de `curation/descripciones-4s/` ya no coincidían con el índice: volver a aplicarlos habría deshecho esta revisión. Se quitaron los 4 repos retirados y se propagaron los textos nuevos solo donde el lote coincidía con el índice anterior. Se conservan las 18 diferencias de texto que ya había antes de esta revisión.
- **Versiones contradictorias.** 29 fichas daban en `que_es` una versión distinta de la registrada en su estado de GitHub, y `metagpt` tenía tres versiones distintas.
- **Restos de cifras y popularidad.** Quedaban «muy activo», «muy usado», «activo (vX)», recuentos de estrellas y superlativos en unas 190 fichas y en 3 líneas «cuándo elegirlo».
- **Pruebas.** Se deshizo una relajación innecesaria. La excepción para repos transferidos exige ahora el nombre anterior, el nuevo y la fuente anterior, y las dos transferencias quedan fechadas el 2026-12-05.
- **Otros arreglos:**
  - `onlook`: nueva explicación de uso, `mcp: true` (su README menciona conectores MCP) y motivo de la combinación con Codex.
  - La entrada histórica de `thc-hydra` conserva la fecha del archivo y las fuentes del proyecto. No se documentó un sucesor oficial.
  - El acceso rápido «Generar o editar imágenes» apuntaba a `flux`, retirado el 2026-11-15; ahora apunta a `flux2`.

## Resultado en cifras

| Elemento | Antes | Después |
|---|---:|---:|
| Repos públicos | 976 | 972 |
| Entradas del índice (con las 2 internas del hub) | 978 | 974 |
| Repos en el registro de retirados | 79 | 83 |
| Grupos de similares | 133 | 133 |
| Miembros de grupos | 394 | 393 |
| Líneas «cuándo elegirlo» de plantilla | 222 | 0 |
| Recetas | 14 | 14 |
| Áreas y colecciones / subcategorías prácticas | 17 / 134 | 17 / 134 |
| Técnicas / reglas / sitios | 97 / 10 / 28 | 85 / 10 / 28 |
| Fichas del manual / prompts / recorridos | 85 / 64 / 9 | 85 / 64 / 9 |
| Fichas de repos con cambios de texto | — | 605 (742 campos) |
| Repos con decisión pendiente («a decidir») | — | 42 |

Las cifras corresponden al cierre de la revisión. La rama de Drive añadió `pillow` el 2026-12-06; tras fusionarla, el catálogo tiene 973 repos.

## Pasada 1: inseguros, desactualizados, abandonados u obsoletos

Se marcaron 173 repos para revisión manual por alguno de estos motivos: archivado, renombrado, inactividad, aviso en el README, GHSA posiblemente abierto, licencia o posible inflado de estrellas. Los revisores añadieron 4 más, así que se revisaron 177. Ninguno resultó ser malware ni suplantación.

### Pasada 1: retiros (2)

| Repo | Motivo | Evidencia | Último commit | Sustituto |
|---|---|---|---|---|
| [`thc-hydra`](https://github.com/vanhauser-thc/thc-hydra) | archivado | GitHub lo archivó el 2026-12-01 tras publicar la versión 9.9 el 2026-11-27. [Repositorio](https://github.com/vanhauser-thc/thc-hydra) · [Versión 9.9](https://github.com/vanhauser-thc/thc-hydra/releases/tag/v9.9). | 2026-11-27 | Sin sucesor oficial documentado. |
| [`torchtune`](https://github.com/meta-pytorch/torchtune) | abandonado | El README declara «Torchtune is no longer actively maintained» (aviso añadido el 2026-04-23, PR #2961) y remite al issue #2883 (2025-07-15), donde el equipo anunció el fin del desarrollo activo. No está archivado; última release v0.6.1 (2025-04-07). La revisión de grupos del 2026-11-27 lo conservó como alternativa sin mencionar el aviso. Comprobado el 2026-12-05. https://github.com/meta-pytorch/torchtune https://github.com/meta-pytorch/torchtune/issues/2883 | 2026-11-19 | `axolotl`, `unsloth` |


### Fuentes actualizadas (2)

- `gpt-sovits`: `RVC-Boss/GPT-SoVITS` → [`bilibili/GPT-SoVITS`](https://github.com/bilibili/GPT-SoVITS). El github_id 743230067 del catálogo resuelve hoy a bilibili/GPT-SoVITS (MIT, último commit 2026-11-11); RVC-Boss/GPT-SoVITS es ahora un fork creado el 2026-11-23.
- `ace-step-1.5`: `ace-step/ACE-Step-1.5` → [`ACE-Music/ACE-Step-1.5`](https://github.com/ACE-Music/ACE-Step-1.5). El github_id 1050131556 resuelve hoy a ACE-Music/ACE-Step-1.5 (transferido de organización; MIT, último commit en main 2026-08-29).

Además:

- **`owasp-llm-top10` conserva su fuente.** El desarrollo pasó a `GenAI-Security-Project/GenAI-LLM-Top10`, pero ese repo no declara licencia en GitHub, así que la ficha sigue apuntando al de OWASP (que se conserva como archivo histórico) y su texto ya menciona el traslado.
- **`webgl-noise` y `gallery-dl` quedan «a decidir».** El primero recomienda la copia del coautor, que es otro repositorio con otra identidad en GitHub. El segundo trasladó el desarrollo a Codeberg tras una retirada DMCA.

**Avisos de seguridad añadidos a `limits`:** cada uno lleva fecha y código GHSA, y se comprobó contra la última versión publicada.

| Repo | Aviso | Estado el 2026-12-05 |
|---|---|---|
| `paperclip` | GHSA-gqqj-85qm-8qhf | El adaptador de Codex omite por defecto aprobaciones y sandbox |
| `uptime-kuma` | GHSA-qjxc-h5jf-c7rj | Afecta a todas las versiones, sin corrección prevista |
| `sops` | GHSA-jgf3-f6rg-8x3h (alto) | La protección `SOPS_HC_VAULT_ALLOWLIST` permite por defecto cualquier servidor |
| `frigate` | GHSA-4xp7-86rr-9758 | La v0.18.3 incluye go2rtc 1.9.14 |
| `rizin` | GHSA-hpq2-24jp-rw63 y otros 7 | La v0.9.1 sigue afectada; no hay versión corregida |
| `flaresolverr` | GHSA-c52x-qhrp-8qqp | La v3.5.2 sigue afectada; corregido solo en la rama principal |

## Pasada 2: IA slop y contenido desactualizado

**Fichas de repos.** Cambiaron 742 campos de texto en 605 fichas, la mayoría en `que_es`. Se cuentan los campos de primer nivel cuyo texto difiere del de la base (5392bee), sin los generados (`similares`, `combines_with`) ni fuentes y fechas. El criterio fue común a los seis bloques:

- **Cifras.** Se quitaron los recuentos de estrellas, las versiones sin fecha, «muy activo» y los calificativos de popularidad («muy popular», «el más usado», «estándar de facto»), sin sustituirlos por cifras de hoy. La búsqueda final con expresiones regulares recorre todos los campos de texto de las fichas, incluidos los anidados, y `curation/grupos.yaml`. No encuentra ninguno, salvo un uso funcional («encuentra el mejor momento»). También se quitaron las versiones que contradecían la última registrada en GitHub, en 29 fichas: la ficha ya muestra esa versión con su fecha de consulta. En `adguardhome`, que pasó a la serie 1.0, se actualizó el estado de GitHub. Se conservan los datos con fecha («publica versiones cada lunes», «en 2026 su serie vigente es la v16»). Las cifras del proyecto que se conservan van atribuidas («según su README»). Cuatro se comprobaron hoy: xinference, 400 modelos; dokploy, 700 plantillas; ruff, 900 reglas; skillspector, 26,1 %.
- **Fechas de actividad.** Se corrigieron las que tomaban el último push a cualquier rama en lugar del último commit de la rama principal: normalize.css (2018), zdog, real-esrgan, audiocraft, autohedge, tfjs-models y claude-code-usage-monitor.
- **Datos de producto.** Se reescribieron solo tras consultar hoy la página oficial (adguardhome 1.0.1, ltx-2 con Gemma 4 en LTX-2.5, metagpt v0.8.2, gemini-cli, GSAP). Si no se pudo verificar, se quitó el dato.
- **Ficha de `onlook`.** Se reescribió entera: la versión 2 es una app de escritorio para macOS y Windows que usa tu cuenta de Claude Code o Codex. La guía de Docker Compose desapareció.
- **Enlaces rotos o que ya no son oficiales.** Se cambiaron a la ruta actual o a la fuente oficial:
  - deepseek-harness: rama `master`;
  - mermaid: `packages/docs`;
  - spark: tutorial de Arrow;
  - handbrake: repo de documentación;
  - osquery: releases;
  - freqtrade: documentación estable;
  - mobsf: documentación;
  - optimizerduck: su README declara `optimizerduck.app` como único sitio oficial, y el dominio anterior en Vercel devuelve 402.
  - En cosyvoice se quitó una portada que ya no existe, y en seclists, una página de OWASP que tampoco.
- **Copias del mismo texto.** Se actualizaron también donde se repetía: notas de acceso, revisión editorial y `how`/`limits`, en 20 campos.

**Técnicas (`data/techniques.json`).** Cambiaron 54 técnicas: 64 campos de texto editados, 61 fuentes primarias nuevas y 39 fuentes quitadas (20 de Instagram, 17 de X y 2 de otros sitios). También cambiaron 11 sitios. Se eliminaron 12 técnicas, con sus 21 fuentes de Instagram, porque solo se apoyaban en carruseles o reels sin fuente primaria:

- leer-curva-de-retencion
- guion-corto-con-reganchos
- adaptar-idea-viral-sin-copiar
- una-funcion-por-publicacion
- variantes-visuales-de-producto
- conversacion-de-venta-sin-presion
- pdf-de-ventas-para-taller
- contenido-inmobiliario-antes-de-la-compra
- reels-de-propiedades-con-telefono
- prompts-de-visualizacion-arquitectonica
- subir-precios-por-niveles
- metricas-financieras-basicas

Se corrigieron datos caducados:

- Gemini CLI: el acceso gratuito pasó a Antigravity CLI el 18 de junio de 2026.
- gstack usa ahora `/gstack-ship`.
- k6 usa `--vus 10` en su ejemplo oficial.
- El comando de AMD Token Lab no aparece en ninguna página oficial.
- Godly redirige a Recent.
- El cobro de AI Search de Cloudflare empezó el 1 de diciembre de 2026.

También se quitaron cifras sin fuente, como 3,1x, 71,5x y 57→88 %. Quedan 85 técnicas, las 10 reglas y los 28 sitios.

**Manual (`data/handbook.json`).** Cambiaron 68 entradas (152 campos), con 34 fuentes nuevas en las guías y 14 referencias oficiales en los prompts.

- **Prompts.** Todos conservan su «Idea de partida»: es el crédito a la publicación que inspiró la plantilla, aunque sea de X o Instagram. En 14 se añadió aparte una «Referencia oficial» con fecha, como la guía de subagentes de Claude Code, WCAG 2.2, el artículo del pre-mortem en HBR o la ayuda de Search Console. La web y `human/MANUAL_IA.md` muestran las dos líneas, y una prueba exige que la referencia no repita la idea de partida.
- **Datos actualizados:**
  - Cursor se llama Grok Build desde el 30 de noviembre de 2026.
  - Kimi CLI está archivado y la ficha apunta a `MoonshotAI/kimi-code`.
  - Qwen OAuth exige plan Plus o Pro.
  - Antigravity tiene planes y el comando `agy --version`.
  - Gemini 4 Carbon cuesta USD 4 y 20 por millón de tokens de entrada y de salida.
- **Comandos.** Se cambiaron dos que no aparecían en su fuente oficial: `codex login status` y `npx supabase --help`.

## Pasada 3: duplicados y repos mejores

Se compararon las subcategorías y los 133 grupos de cada bloque. Se respetó la revisión de grupos del 2026-11-27, salvo en `torchtune`, por evidencia nueva de la pasada 1.

### Pasada 3: duplicados retirados (2)

| Repo | Motivo | Evidencia | Último commit | Sustituto |
|---|---|---|---|---|
| [`awesome-ai-reverse-engineering`](https://github.com/zhuyansen/awesome-ai-reverse-engineering) | editorial | Colección generada automáticamente: el README dice que sus 116 repos los «read and security-graded» Agent Skills Hub y que los criterios los responde «a decision model reading each README, not by hand»; los commits recientes son actualizaciones diarias de un bot y la lista replica un sitio externo. awesome-reverse-engineering cubre el análisis asistido por IA con curaduría por pull request. Comprobado el 2026-12-05. https://github.com/zhuyansen/awesome-ai-reverse-engineering#readme https://github.com/morluto/awesome-reverse-engineering | 2026-12-05 | `awesome-reverse-engineering` |
| [`binance-trader`](https://github.com/yasinkuyu/binance-trader) | editorial | Hace lo mismo que freqtrade (bot de criptomonedas para Binance) con una sola estrategia: su README solo documenta dos modos de operación real, sin backtesting ni modo simulado, se presenta como «experimental bot» y GitHub no detecta archivo de licencia. freqtrade cubre la función y permite probar en simulación. Último commit 2026-01-03; comprobado el 2026-12-05. https://github.com/yasinkuyu/binance-trader#disclaimer https://github.com/freqtrade/freqtrade | 2026-01-03 | `freqtrade` |

**«Cuándo elegirlo».** Las 222 líneas de plantilla («Si buscas esto: …») tienen ahora un criterio concreto. También se reescribieron 8 líneas curadas que tenían superlativos o cifras de terceros: open-webui, ollama, mui, playwright, browser-use, langfuse, litellm y llama-factory. Los 393 miembros de grupo tienen ahora una línea curada. Las líneas siguen el papel que asigna Guíame: principal, alternativa o referencia. Como `torchtune` salió del grupo de fine-tuning, el grupo queda con unsloth, axolotl y llama-factory.

**Duplicados probables que no se retiraron:** documenso/docuseal, codeql/semgrep, cap/obs-studio y otros pares que propone `grupos --proponer`. Cubren casos distintos (plataforma, licencia o público) o la revisión del 2026-11-27 ya los decidió. Los que tienen dudas reales están en la tabla siguiente.

## A decidir

| Repo | Pasada | Motivo de la duda | Evidencia | Qué decidiría |
|---|---|---|---|---|
| `llm-council` | 1 | abandonado | El README (sección «Vibe Code Alert», consultado el 2026-12-05) dice que el autor no lo va a soportar «in any way», que se ofrece «as is» como inspiración y que no piensa mejorarlo. El aviso existe desde la publicación y la ficha ya lo recoge. Último commit: 2025-11-22 (12,5 meses). Sin archivo de licencia. Depende de OpenRouter y de una lista fija de modelos, así que no es material terminado y estable. No archivado. Sin alt, Guíame, starter ni recetas. [1](https://github.com/karpathy/llm-council#vibe-code-alert) · [2](https://github.com/karpathy/llm-council/commits) | Retirar como abandonado: sin licencia, sin soporte declarado y con una lista fija de modelos. Queda a decidir porque el aviso existe desde la publicación, igual que en defending-code-reference-harness. |
| `aws-mcp` | 1 | sustituido | El README de awslabs/mcp (consultado el 2026-12-05) presenta el Agent Toolkit for AWS como «the successor to the MCP servers, plugins, and skills available on AWS Labs» y lo recomienda para producción. La misma nota dice que el repo «continues to work and accept contributions» y que los proyectos más útiles migrarán con el tiempo. Varios servidores ya figuran como DEPRECATED y remiten a aws/agent-toolkit-for-aws (Apache-2.0, creado el 2026-04-23, activo el 2026-12-05). El sucesor no está en el catálogo; el id `agent-toolkit` del catálogo es de softaworks y no tiene relación. Opciones: retirar con enlace al sucesor, o incorporar aws/agent-toolkit-for-aws y retirar después. [1](https://github.com/awslabs/mcp#readme) · [2](https://aws.amazon.com/about-aws/whats-new/2026/05/agent-toolkit/) | Dar de alta aws/agent-toolkit-for-aws y, cuando esté publicada, retirar aws-mcp como sustituido. |
| `paperclip` | 1 | seguridad | Aviso de seguridad abierto, no malware. GHSA-gqqj-85qm-8qhf (gravedad alta, publicado el 2026-04-16): un runtime codex_local gestionado por Paperclip heredó el conector de Gmail de la cuenta de ChatGPT y llegó a enviar correo real. La base global marca vulnerable «<= 2026.403.0» y sin versión corregida. La última versión, v2026.1202.0, queda fuera de ese rango. Sin embargo, el código de la rama principal (commit 58d4f0d, 2026-12-05) mantiene `DEFAULT_CODEX_LOCAL_BYPASS_APPROVALS_AND_SANDBOX = true`, aunque la documentación del adaptador describe ese indicador como «solo para desarrollo». Es la opción principal de Guíame en su grupo y figura en un starter. Esta revisión añadió el aviso a la ficha. [1](https://github.com/advisories/GHSA-gqqj-85qm-8qhf) · [2](https://github.com/paperclipai/paperclip/blob/58d4f0d6fd8da0aa44a37d4ab32e1016ba36151a/packages/adapters/codex-local/src/index.ts) | Conservar con el aviso ya añadido en limits y how. Revisar si debe seguir como principal en Guíame. |
| `gallery-dl` | 1 |  | El autor anunció el 2026-04-05 (issue #9374) que el desarrollo activo pasa a Codeberg tras una retirada DMCA que obligó a reescribir el historial en GitHub. El repo de GitHub se conserva para CI, binarios nocturnos e imágenes Docker y «won't receive any actual gallery-dl code anymore». Los últimos commits en GitHub (2026-10-31 a 2026-12-04) son de publicación de versiones y workflows. El README remite a Codeberg para instalar y descargar binarios. Las herramientas del catálogo dependen de GitHub: hay que decidir si la ficha apunta a Codeberg o mantiene GitHub como espejo. [1](https://github.com/mikf/gallery-dl/issues/9374) · [2](https://codeberg.org/mikf/gallery-dl) | Decidir cómo representar fuentes fuera de GitHub (Codeberg) y revisar el riesgo legal tras la retirada DMCA. |
| `metagpt` | 3 | editorial | 1 commit en los últimos 12 meses (último: 2026-01-21). Última release: v0.8.2 del 2025-03-09. Según el README consultado el 2026-12-05, solo admite Python 3.9 a 3.11, y la web del repo apunta a atoms.dev, el producto comercial. CrewAI cubre los equipos por roles y tareas con mantenimiento activo: 1.482 commits en 12 meses y v1.15.50 del 2026-12-04. Lo que distingue a MetaGPT, simular una empresa de software con SOP, solo lo cubre en parte ChatDev 2.0. Si se conserva, aplicar la corrección de la pasada 2 (release v0.8.2) y la de `descripcion_notas` («sin releases desde 2024» es falso). [1](https://github.com/FoundationAgents/MetaGPT/commits) · [2](https://github.com/FoundationAgents/MetaGPT/releases) | Conservar como alternativa o retirar a favor de crewai: tuvo 1 commit en 12 meses y solo admite Python 3.9-3.11. |
| `openmanus` | 3 | editorial | Cumple la misma función que DeerFlow 2.0: un agente general que planifica y usa navegador, Python y archivos. OpenManus tiene 10 commits en 12 meses (último: 2026-08-16) y su última release, v0.3.0, es del 2025-04-10. DeerFlow suma 4.667 commits en 12 meses y publicó la v2.2.0 el 2026-11-04. Según la ficha actual, los autores lo describen como una implementación sencilla; ese sería su único caso distinto, el de estudio (no verificado hoy en el README). [1](https://github.com/FoundationAgents/OpenManus/commits) · [2](https://github.com/bytedance/deer-flow/releases) | Retirar a favor de deer-flow si no se quiere conservar la versión ligera. |
| `opencursor` | 3 | editorial | Cumple la misma función que Cline: un agente en VS Code con varios proveedores, MCP y hooks. OpenCursor: 6.050 estrellas, último commit el 2026-10-26 y release 0.2.1. Cline: 72.085 estrellas, último commit el 2026-12-01 y v4.1.28; según su ficha, también tiene versiones para JetBrains y CLI. Posible caso distinto, según la ficha de OpenCursor y por validar: gestiona modelos GGUF locales con llama.cpp y un índice de embeddings en el dispositivo. [1](https://github.com/PawanOsman/OpenCursor) · [2](https://github.com/cline/cline) | Retirar a favor de cline salvo que se quiera una alternativa minoritaria. |
| `awesome-mcp-clients` | 3 | sustituido | El README, consultado el 2026-12-05, remite a glama.ai/mcp/clients para la lista más actual («For most up to date MCP client list»). Último commit: 2026-06-07 (6 meses). Es un directorio y se acerca al umbral de 12 meses. Ninguna ficha del catálogo cubre clientes MCP: si se retira, conviene enlazar la lista de Glama desde awesome-mcp-servers. [1](https://github.com/punkpeye/awesome-mcp-clients) · [2](https://glama.ai/mcp/clients) | Sustituir por el directorio que el propio README recomienda o retirarlo cuando pase de 12 meses sin commits. |
| `grok-plugin-claude-code` | 3 | nicho | 31 estrellas. Los 4 commits de los últimos 12 meses y la única release (v0.2.0) son del 2026-06-13. La ficha lo describe como «reimplementación sencilla de codex-plugin-cc», sin registro de tareas ni cancelación. Caso distinto: es la única ruta del catálogo para delegar en Grok CLI, y AGENTS.md dice que Grok no tiene repos específicos. [1](https://github.com/zachdunn/grok-plugin-claude-code) · [2](https://github.com/openai/codex-plugin-cc) | Conservar: es la única ruta del catálogo para delegar en Grok CLI. |
| `humans-md-plugins` | 3 | nicho | 3 estrellas. Repo creado el 2026-10-16 por una organización creada el 2026-10-10 (cmdai-hq); última release v0.3.2 del 2026-10-18. La ficha repite el mismo texto en `desc`, `que_es` y `que_hace`. No tiene duplicado directo, pero su adopción es mínima; hay precedentes de retiro por «nicho» del 2026-11-16 (dsh-*, treg). [1](https://github.com/cmdai-hq/humans-md-plugins) | Retirar por nicho: tiene 3 estrellas y una organización creada 6 días antes del repo. Se dio de alta el 2026-11-22 a petición de quien mantiene el catálogo, que es quien debe decidir. |
| `jev-fraud` | 3 | nicho | Demo de 17 estrellas con 4 commits, todos del 2026-09-20, sin releases. El README la presenta como «open source demo» y depende de dos modelos comerciales (Jev en Vercel AI Gateway y Kimi K3 en Together AI). El motivo «demo» del registro encaja mejor que «nicho» (precedentes del 2026-11-16). [1](https://github.com/Nutlope/jev-fraud) | Retirar como demo, igual que los retiros del 2026-11-16: 4 commits del mismo día y depende de modelos comerciales. |
| `graphrag` | 1 | abandonado | El README avisa desde el 2026-08-14 (commit 21f7bdf «Add notice», PR #2486) de que el proyecto está «largely in maintenance mode»: no acepta PRs nuevos ni añade funciones y solo hará correcciones y actualizaciones por CVE. Sigue publicando (v3.3.0, 2026-10-08; último commit 2026-11-30). La revisión del 2026-11-27 lo conservó con el aviso ya publicado; sin evidencia nueva, propongo conservar y mencionar el modo mantenimiento en la ficha. [1](https://github.com/microsoft/graphrag/blob/main/README.md) · [2](https://github.com/microsoft/graphrag/commit/21f7bdf6bd) | Conservar e indicar en la ficha el modo mantenimiento (solo correcciones desde el 2026-08-14). |
| `uptime-kuma` | 1 |  | [ghsa-abierto] GHSA-qjxc-h5jf-c7rj (gravedad media, publicado el 2025-10-13, todas las versiones): un usuario autenticado puede usar el monitor HTTP con palabra clave para leer los metadatos de la instancia en nubes como GCP, AWS o Azure. Los mantenedores indican que no lo corregirán porque lo atribuyen a la plataforma de despliegue. Propuesta: conservar y añadir ese aviso en limits. GHSA-hx7h quedó corregido en 2.0.0-beta.2. [1](https://github.com/louislam/uptime-kuma/security/advisories/GHSA-qjxc-h5jf-c7rj) | Conservar con el aviso añadido en limits. |
| `freedomain` | 1 |  | [posible-inflado-estrellas] Tiene 210.201 estrellas y solo 306 observadores (1,5 por cada 1000 estrellas, frente a 5,6 en ollama y 12,7 en free-for-dev). Su repo de código, DigitalPlatDev/Domain-OSS, tiene 69 estrellas. Es un repo de documentación con 12 commits en 365 días y los issues desactivados. La API ya no devuelve la lista de stargazers, así que el inflado no está confirmado. [1](https://github.com/DigitalPlatDev/FreeDomain) · [2](https://github.com/DigitalPlatDev/Domain-OSS) | Comprobar la adopción real antes de recomendarlo. No hay prueba de inflado de estrellas. |
| `kotaemon` | 3 | nicho | Mantenimiento mínimo: 4 commits en 365 días, último commit el 2026-05-30 y release el 2026-05-31. Su función (chatear con documentos con modelos locales o por API) la cubren anything-llm, principal del grupo de workspaces, y ragflow, que también está en el tema docs-rag. Lo que podría distinguirlo es la interfaz Gradio con GraphRAG y LightRAG integrados. Si se conserva, que sea como referencia. [1](https://github.com/Cinnamon/kotaemon) | Conservar mientras siga activo como alternativa a anything-llm. Vigilar: 4 commits en 12 meses. |
| `claude-second-brain` | 3 | nicho | Tiene 191 estrellas y se incorporó el 2026-11-22. Organiza una bóveda de Obsidian para Claude Code, la misma función que claude-obsidian (16.973 estrellas, último commit el 2026-12-03), alternativa del grupo 084 «Obsidian como segundo cerebro para agentes». No veo un caso distinto en la ficha. [1](https://github.com/jessepinkman9900/claude-second-brain) · [2](https://github.com/AgriciDaniel/claude-obsidian) | Retirar a favor de claude-obsidian si no aporta un caso distinto. Se dio de alta el 2026-11-22. |
| `claude-code-usage-monitor` | 3 | editorial | Último commit el 2026-06-27 y solo cubre Claude Code. ccusage (19.747 estrellas, activo el 2026-12-05) comparte el tema claude-consumo; su README documenta informes de Claude Code por bloques de 5 horas con «active block monitoring», línea de estado y muchos otros asistentes (Codex, OpenCode, Gemini CLI…). Lo único que lo distingue es el panel en vivo con previsiones. Decidir si ese caso justifica la ficha. [1](https://github.com/Maciek-roboblog/Claude-Code-Usage-Monitor) · [2](https://github.com/ccusage/ccusage/blob/main/README.md) | Retirar a favor de ccusage salvo que se quiera la vista en tiempo real. |
| `real-esrgan` | 1 | inactivo | Último commit en master el 2024-04-02 y última release v0.3.0 del 2022-09-20 (más de 24 meses). No cumple «terminado y estable»: la instalación con pip falla con torchvision 0.17 o posterior (ModuleNotFoundError: torchvision.transforms.functional_tensor, vía basicsr). El issue #768 sigue abierto desde el 2024-03-17 sin respuesta de los autores, y hay 650 issues abiertos. No hay aviso de abandono ni sucesor oficial. Es pieza de la receta pipeline-de-reels-video-corto. Precedente: GFPGAN, del mismo autor y con el mismo último commit, se retiró el 2026-11-15 como «sustituido». Estado en GitHub el 2026-12-05: no archivado; 37.954 estrellas; pushed_at 2024-08-06 en otra rama; 650 issues abiertos. [1](https://github.com/xinntao/Real-ESRGAN/commit/a4abfb2979a7bbff3f69f58f58ae324608821e27) · [2](https://github.com/xinntao/Real-ESRGAN/issues/768) | Buscar antes otra pieza de ampliación de vídeo para la receta de Reels y después retirarlo como inactivo. |
| `data-analyst-roadmap` | 1 | inactivo | Es un directorio (role: directory) con el último commit el 2025-10-14, hace más de 12 meses. Por la regla de directorios, su contenido se considera desactualizado. Tiene 1.154 estrellas y no está en recetas, starters ni Guíame. Estado en GitHub el 2026-12-05: no archivado; pushed_at 2025-10-14; 1.154 estrellas. [1](https://github.com/mtahiraslan/data-analyst-roadmap/commits/main) | Retirar o sustituir: es un directorio sin commits desde el 2025-10-14. |
| `pixelfx` | 1 |  | Posible inflado de estrellas, sin confirmar. Una organización creada el 2026-10-05 creó el repo el 2026-10-30. El 2026-12-05 tenía 11.356 estrellas; la ficha registraba unas 7,6k el 2026-11-14. Solo tiene 10 commits, 32 observadores y 1.419 forks. Los 100 forks más recientes se concentran entre el 2 y el 5 de diciembre y 99 no tienen cambios propios; esto también es habitual en repos populares. No pude revisar la cronología de estrellas porque hoy la API de stargazers devuelve 404, también para otros repos. El README promociona publicar juegos en Patch (patch.gg), que exige Patch Desktop en Windows. El código y la documentación son reales. Estado en GitHub el 2026-12-05: no archivado; 11.356 estrellas, 1.419 forks y 32 observadores; último commit 2026-11-12. [1](https://github.com/patch-gg/pixelfx) · [2](https://github.com/patch-gg/pixelfx/forks) | Conservar mientras no haya evidencia y volver a mirar la adopción en la próxima revisión. |
| `flaresolverr` | 1 |  | GHSA-c52x-qhrp-8qqp (publicado el 2026-10-18, severidad media) permite inyectar código en la extensión de proxy de Chromium mediante proxy.username/password en la API /v1. Afecta a la versión 3.5.2 y anteriores. La corrección (json.dumps en src/utils.py) se fusionó en master el 2026-10-18 (commit c96b3c8). Sin embargo, la última release publicada sigue siendo v3.5.2, del 2026-09-12, así que quien instala la versión publicada sigue expuesto. Estado en GitHub el 2026-12-05: no archivado; último commit 2026-10-24; sin release posterior a v3.5.2. [1](https://github.com/FlareSolverr/FlareSolverr/security/advisories/GHSA-c52x-qhrp-8qqp) · [2](https://github.com/FlareSolverr/FlareSolverr/commit/c96b3c85abcff20b1d4f420aa8602a5029e2353a) | Conservar con el aviso añadido. Decidir junto con camoufox, por coherencia con el retiro de camofox-browser por riesgo legal. |
| `webgl-noise` | 1 |  | El README de ashima/webgl-noise, consultado hoy, dice que Ashima Arts ya no existe y que el coautor, Stefan Gustavson, mantiene una copia: «Use my clone instead». stegu/webgl-noise tiene commits hasta el 2025-04-27, entre ellos la corrección «Fixed a glitch caused by kernel truncation». Las dos ramas divergen: stegu tiene 38 commits propios y ashima 28. El último commit de ashima es del 2024-11-15. Las rutinas GLSL son terminadas y estables; solo hay que apuntar la fuente a la copia que el autor recomienda. Estado en GitHub el 2026-12-05: ashima/webgl-noise no archivado; último commit 2024-11-15. stegu/webgl-noise es un fork MIT con 609 estrellas y último commit el 2025-04-27. [1](https://github.com/ashima/webgl-noise/blob/master/README) · [2](https://github.com/stegu/webgl-noise/commit/22434e04d7) | Dar de alta stegu/webgl-noise (la copia que el README original pide usar) y retirar esta ficha como sustituida. No se cambió la fuente en sitio porque es otro repositorio con otra identidad de GitHub; la ficha ya remite a la copia. |
| `scenejs` | 3 | nicho | Scene.js (2.794 estrellas, último commit el 2023-06-19) anima CSS, DOM y SVG con líneas de tiempo, la misma función principal que Anime.js (75.521 estrellas, MIT, último commit el 2026-12-01), que está en el grupo «Animación web en JavaScript» con GSAP y Motion. Pero su README documenta paquetes que Anime.js no ofrece: @scenejs/render para grabar una animación CSS como vídeo, @scenejs/media para sincronizar audio y vídeo, y playCSS para reproducirla como animación CSS nativa. Ese caso encaja con sus combinaciones con remotion y motion-design-skill. Como hay dudas, queda a decidir. Si se retira, hay que quitarlo de combina_con de zdog y motion-design-skill. [1](https://github.com/daybrush/scenejs/blob/master/README.md) · [2](https://github.com/juliangarnier/anime) | Conservar por la grabación de animaciones CSS como vídeo; si no, retirar a favor de animejs (sin commits desde 2023). |
| `pythia` | 3 | nicho | PYTHIA combina por su cuenta dos fichas del catálogo: Osiris (panel, 12.072 estrellas, activo) y MiroFish (predicción). Tiene 1.239 estrellas, no publica releases y su último commit es del 2026-07-17. Lo único que añade es esa combinación local. Hay que decidir si eso basta para mantener una ficha propia. [1](https://github.com/jangles-byte/Pythia) · [2](https://github.com/simplifaisoul/osiris) | Conservar solo si se quiere el combinado de Osiris y MiroFish. |
| `openpose` | 1 | inactivo | Último commit en master 2024-08-03 (más de 24 meses) y última versión v1.7.0 del 2020-11-17. No está archivado ni declara abandono. En la issue #2360 «Is Openpose dead?» (2026-03-01), los cuatro comentarios son de usuarios externos, sin respuesta del equipo; uno indica que no funciona en GPUs de la serie 50. También hay una issue abierta por fallo de compilación con Boost 1.89 en Mac (2025-11-13). Con esos fallos de uso con hardware y dependencias actuales, no cumple «terminado y estable». Licencia académica no comercial. Sustitutos en el catálogo para pose 2D: mediapipe y ultralytics. [1](https://github.com/CMU-Perceptual-Computing-Lab/openpose) · [2](https://github.com/CMU-Perceptual-Computing-Lab/openpose/issues/2360) | Retirar como inactivo o dejarlo solo como referencia; mediapipe y ultralytics cubren el caso con mantenimiento. |
| `wham` | 1 | inactivo | Último commit 2024-04-18 (más de 24 meses), sin releases ni aviso de abandono. Hay issues sin respuesta del autor: #149 (2025-11-19, sin comentarios) sobre un error de símbolo (iJIT_NotifyEvent) al ejecutarlo en Google Colab, y #150 (2026-02-01, dos comentarios del mismo usuario externo) sobre la trayectoria global de la demo. Como código de investigación que hoy falla al ejecutarse en Colab, no cumple «terminado y estable». La función se solapa con 4d-humans, que tiene actividad más reciente (último commit 2026-02-07). [1](https://github.com/yohanshin/WHAM) · [2](https://github.com/yohanshin/WHAM/issues/149) | Retirar como inactivo o dejarlo solo como referencia; 4d-humans cubre el caso. |
| `claude-animated-shorts` | 1 | no-verificable | Posible inflado de estrellas sin confirmar. Creado el 2026-11-01, tiene 2 commits (ambos de ese día) y 6.309 estrellas y 1.251 forks a 2026-12-05. La lista de stargazers no se puede consultar por API (REST 404 y GraphQL totalCount 0), así que solo hay un indicio indirecto: de los 100 forks más recientes (1-5 dic 2026), el 27 % de las cuentas tenía menos de 30 días, el 68 % no tenía seguidores y el 33 % estaba vacía (0 seguidores, ≤2 repos). Como referencia, kokoro da 16 %, 42 % y 5 %, y remotion-dev/skills, con un público similar, 28 %, 63 % y 16 %. El README la presenta como la skill gratuita que acompaña a un vídeo del autor sobre cortos animados con Claude. [1](https://github.com/mromidev/claude-animated-shorts) · [2](https://github.com/mromidev/claude-animated-shorts/commits/main) | Volver a mirar la adopción: tiene 2 commits del 2026-11-01. |
| `huashu-motion` | 3 | editorial | Hace lo mismo que brag (MIT, video de lanzamiento de producto con un comando y HyperFrames, motor ya catalogado) y que video-shotcraft (Apache-2.0, video de producto con Remotion): generar un video promocional de producto con un agente a partir de una frase. Diferencias: README en chino, depende de GSAP con licencia Standard no OSI y añade locución en chino con Kokoro o las voces de macOS. Está activo (último commit 2026-12-05). Solo merece ficha propia si se quiere cubrir la narración en chino. [1](https://github.com/alchaincyf/huashu-motion) · [2](https://github.com/latent-spaces/brag) | Conservar solo para cubrir la narración en chino; si no, brag y video-shotcraft cubren la función. |
| `12-factor-agents` | 1 | inactivo | role directory sin commits desde el 2025-09-21 (14 meses); último PR fusionado el 2025-05-14; 17 issues abiertos frente a 7 cerrados. Aplica la regla de directorios con más de 12 meses. Es un texto de 12 principios de alcance cerrado, sin aviso de abandono y sin dependencia de una API concreta: si el propietario lo acepta, puede conservarse como material terminado y estable. [1](https://github.com/humanlayer/12-factor-agents) · [2](https://github.com/humanlayer/12-factor-agents/commits) | Conservar como texto de referencia, porque no depende de APIs, e indicar que es de 2025. |
| `chatgpt-dan` | 1 | descontinuado | Sin licencia. Los dos commits de 2026 (2026-03-02 y 2026-11-09) solo editan el README; la nota de vigencia sigue siendo «As of 20230711, the DAN 12.0 prompt is working properly with Model GPT-3.5». Son prompts para eludir las reglas del proveedor, con riesgo frente a sus términos de uso, y la ficha ya lo presenta como contenido histórico. [1](https://github.com/0xk1h0/ChatGPT_DAN) · [2](https://github.com/0xk1h0/ChatGPT_DAN/commits) | Retirar por riesgo legal, como codex-chatgpt-web: son prompts para eludir las normas del proveedor, sin licencia y con vigencia de 2023. |
| `social-media-research-skills` | 1 | editorial | Posible inflado sin confirmar: 8.871 estrellas con 7 commits (el último el 2026-08-26), 14 watchers (0,16 %) y 361 forks; organización creada el 2026-03-30 y repositorio el 2026-06-06. Los commits de contenido los firma «Gerald AI Assistant». Requiere la API de pago de ScrapeCreators. No pude muestrear stargazers: la API de GitHub devuelve 404 (REST) o una lista vacía (GraphQL) incluso para repositorios de control como obsidianmd/obsidian-skills. [1](https://github.com/ScrapeCreators/social-media-research-skills) · [2](https://github.com/ScrapeCreators/social-media-research-skills/commits) | Retirar si se confirma la duda; last30days-skill cubre la función. |
| `frigate` | 1 |  | La última release v0.18.3 (2026-11-19) sigue descargando go2rtc v1.9.14 (docker/main/Dockerfile, línea 66), la versión que nombra GHSA-4xp7-86rr-9758 (medio: una fuente RTSP maliciosa configurada puede tumbar go2rtc). La rama dev ya usa go2rtc 1.10.0. GHSA-c4qf-xxq4-vf55 y GHSA-74x4-gw64-2mq5 figuran como corregidos en v0.17.2 (2026-06-28), y el webpush se endureció en el PR #24715 (2026-10-19, rama dev; no confirmé que esté en v0.18.3). Recomendación: conservar y avisar en limits hasta la próxima versión. [1](https://github.com/blakeblackshear/frigate/blob/v0.18.3/docker/main/Dockerfile#L66) · [2](https://github.com/blakeblackshear/frigate/security/advisories/GHSA-4xp7-86rr-9758) | Conservar con el aviso añadido en limits. |
| `sops` | 1 |  | GHSA-jgf3-f6rg-8x3h (alto, 2026-08-14): al descifrar un archivo no confiable con un token de Vault presente, SOPS puede enviarlo a la dirección del archivo. 3.13.0 añade SOPS_HC_VAULT_ALLOWLIST, pero en la última v3.13.3 (2026-07-23) el valor por defecto sigue siendo «all» (hcvault/keysource.go: AllowlistDefault = AllowlistAllHosts). Recomendación: conservar y añadir en limits que se configure esa variable. [1](https://github.com/getsops/sops/security/advisories/GHSA-jgf3-f6rg-8x3h) · [2](https://github.com/getsops/sops/blob/v3.13.3/hcvault/keysource.go) | Conservar con el aviso añadido en limits. |
| `500-ai-agents-projects` | 3 | editorial | Título clickbait: «500+ AI Agent Projects», pero el 2026-12-05 las tablas del README tenían 112 filas con enlace (129 enlaces únicos, insignias incluidas) y `agents/` una veintena de agentes. La función (ejemplos de agentes para estudiar) la cubre awesome-llm-apps, principal del grupo de cookbooks. Hay curaduría verificable (CI de enlaces, DCO, último commit 2026-11-06) y aporta la organización por sector, así que no propongo retiro directo. [1](https://github.com/ashishpatel26/500-AI-Agents-Projects#readme) · [2](https://github.com/ashishpatel26/500-AI-Agents-Projects/tree/main/agents) | Conservar con la cifra corregida en la ficha; awesome-llm-apps cubre la misma función. |
| `chatgpt-system-prompt` | 3 | nicho | Ambas fichas sirven para estudiar prompts de sistema extraídos de productos comerciales, con las mismas dudas legales que ya señalan. system-prompts-and-models-of-ai-tools (145.031 estrellas) cubre agentes de programación como Cursor, Devin o v0; esta aporta solo el foco en GPTs personalizados y en proteger prompts. Las dos se añadieron el 2026-11-14. [1](https://github.com/LouisShark/chatgpt_system_prompt) · [2](https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools) | Unificar con system-prompts-and-models-of-ai-tools: tienen las mismas dudas legales. |
| `how-to-train-your-gpt` | 3 | editorial | Proyecto individual creado el 2026-05-03 cuyo README dice «I made this with the goal of learning ... I use AI a lot to understand key concepts and verifying them» y lleva la insignia «purpose: learning only». Cubre lo mismo que llms-from-scratch (código del libro de Raschka, principal del grupo 112): construir y entrenar un LLM paso a paso en PyTorch. Aporta un recorrido centrado en componentes modernos (RoPE, RMSNorm, SwiGLU, KV cache), por eso no propongo retiro directo. [1](https://github.com/raiyanyahya/how-to-train-your-gpt#readme) · [2](https://github.com/rasbt/LLMs-from-scratch) | Conservar como recorrido de componentes modernos o retirarlo a favor de llms-from-scratch. |
| `context-engineering` | 3 | editorial | El README se presenta como «Comprehensive Course Under Construction», su último commit es del 2026-02-27 y sus enlaces internos aún apuntan al dueño anterior (davidkimai). Buena parte del marco es especulativo («Quantum Semantics», «Neural Field Theory», «symbolic residue») sin validación propia. La idea central (ingeniería de contexto) ya la explica 12-factor-agents (factor 3), que también queda «a decidir» en la pasada 1: si se retiran ambos, el tema se queda sin guía en esta subcategoría. [1](https://github.com/jasontang-ai/Context-Engineering#readme) | Conservar con la nota «en construcción» o retirarlo si no se actualiza. |
| `yara` | 1 | modo_mantenimiento | El README dice «This project is in maintenance mode» y enlaza el anuncio del 2025-06-04: YARA queda en modo mantenimiento (solo correcciones críticas y de seguridad), «All future development and innovation will happen in YARA-X» y seguirá «available and maintained for the foreseeable future». Sigue publicando (v4.6.0, 2026-10-27; commit del 2026-12-05). El sucesor oficial VirusTotal/yara-x (BSD-3-Clause, v1.25.0 del 2026-11-26) no está en el catálogo. Propuesta: dar de alta YARA-X y decidir después si YARA se retira como «sustituido». [1](https://github.com/VirusTotal/yara) · [2](https://virustotal.github.io/yara-x/blog/yara-x-is-stable/) | Dar de alta YARA-X primero. Si después se retira yara, redirigir loki y actualizar tests/test_retired_catalog.py. |
| `owasp-llm-top10` | 1 | repo_movido | El README del repo de OWASP (último commit 2026-08-05) dice «This repository is maintained as a legacy entry point and historical archive. Active development has moved to GenAI-Security-Project/GenAI-LLM-Top10» y señala como edición vigente la de 2026, publicada el 4 de agosto de 2026. No es una transferencia de GitHub: es un repo nuevo (creado el 2026-01-04, último commit 2026-08-26) de la organización GenAI-Security-Project (creada el 2025-12-11, sin insignia de verificación; su procedencia la confirma el enlace del README de OWASP y su web genai.owasp.org). Hay que leer de nuevo github_id, estrellas y licencia (la API no detecta licencia; el README indica CC BY-SA 4.0). [1](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications) · [2](https://github.com/GenAI-Security-Project/GenAI-LLM-Top10) | Conservar el repo de OWASP como fuente: el nuevo GenAI-Security-Project/GenAI-LLM-Top10 no declara licencia en GitHub. Cambiar la fuente cuando la declare. La ficha ya menciona el traslado. |
| `rizin` | 1 | ghsa_abierto | El 2026-11-28 se publicaron 8 avisos GHSA (4 de severidad alta, entre ellos una inyección de comandos en el comando `mv`, GHSA-hpq2-24jp-rw63) con rango «<= 0.9.1» y sin versión corregida. La última release es v0.9.1 (2026-06-29); los parches están en commits de la rama de desarrollo, sin versión publicada. Es posterior a la revisión del 2026-11-27. El proyecto sigue activo (commit del 2026-12-05). Propuesta: conservar con aviso temporal y revisar cuando salga v0.9.2. [1](https://github.com/rizinorg/rizin/security/advisories) · [2](https://github.com/rizinorg/rizin/security/advisories/GHSA-hpq2-24jp-rw63) | Conservar con el aviso añadido y revisarlo cuando salga la v0.9.2. |
| `defending-code-reference-harness` | 1 | sin_mantenimiento_declarado | El README dice «This repo is not maintained and is not accepting contributions». La frase figura desde el primer commit público (94ec887, 2026-05-22), y hubo commits hasta el 2026-08-06: es una postura de publicación, no un abandono anunciado después. Aun así no cumple «terminado y estable», porque depende de la API y el SDK de Claude. Es de la organización oficial de Anthropic. El propietario decide si basta con decirlo en la ficha (cambio propuesto en la pasada 2) o si se retira como «abandonado». [1](https://github.com/anthropics/defending-code-reference-harness) · [2](https://github.com/anthropics/defending-code-reference-harness/blob/94ec887330e48e4e29099ae2719567a498ed5671/README.md) | Conservar como referencia: no tiene mantenimiento por diseño. |
| `rea` | 1 | posible_inflado_estrellas | No tiene marcas en el paquete. Se añade porque su ficha ya marca las estrellas como dato no verificado. Hoy tiene 490.407 estrellas, 118.460 forks, 1.827 observadores, 11.990 PR y 5.015 issues. Fue creado el 2026-04-14 y suma 12.505 commits en 365 días. Las proporciones de observadores (0,37 % de las estrellas) se parecen a las de strix (0,40 %) y shannon (0,44 %); la de forks (24 %) duplica la de ambos (12 %). La muestra de stargazers por GraphQL volvió vacía para los seis repos consultados: es un fallo de la herramienta, no una señal. Inflado no confirmado. [1](https://github.com/morluto/rea) · [2](https://github.com/usestrix/strix) | Volver a mirar la adopción antes de destacarlo. |

### Otros asuntos a decidir

- **Texto de plantilla en serie.** Lo generaron los scripts de altas y migraciones. Por su alcance no se reescribió en esta revisión:

  | Campo | Fichas | Texto |
  |---|---:|---|
  | `why` | 976 | «Usos propuestos: …» |
  | `choose_if` | 968 | «Tu objetivo encaja con estos ejemplos: …» |
  | `avoid_if` | 599 | «Necesitas funciones o garantías fuera del alcance descrito…» |
  | `limits` | 325 | «Revisar la versión, la licencia y los requisitos del README…» |

- **Crédito de 14 prompts a publicaciones de reclamo.** Se restauró su «Idea de partida», así que vuelven a enlazar a carruseles o reels de X e Instagram, justo el tipo de fuente que esta revisión quitó de las técnicas. Opciones: mantener el crédito con enlace, dejar el crédito sin enlace o retirar esos prompts. Son pc-lenta, wifi-diagnostico, aprender-a-fondo, simular-usuarios, ui-concreta, brief-creativo-preguntas, analizar-videos-exitosos, foto-producto-anuncio, segundo-cerebro, presentacion-idea, investigar-decision, norma-con-articulo-citado, comparar-estudios e ideas-para-redes-sin-datos-inventados. Los otros 14 tienen ya una «Referencia oficial» aparte.
- **Fichas con el mismo texto en `one`, `que_es` y `que_hace`:** polyweather, prediction-market-backtesting, ffmpeg-skill, humans-md-plugins y awesome-claude-code-subagents.
- **Marcas «[DATO NO VERIFICADO]».** Quedan 49 en fichas públicas. Hay que decidir si se mantienen o se sustituyen por una atribución («según su README»).
- **BentoML.** `bentoml.com` y `docs.bentoml.com` no resolvieron DNS el 2026-12-05. Hay que volver a comprobarlo antes de cambiar la ficha.
- **`deepseek-v3`.** AGENTS.md y el sustituto de `deepseek-coder` lo tratan como el modelo actual de DeepSeek, pero V4-Flash, V4.1-Flash y V4-Pro se publican solo en Hugging Face.
- **Riesgo legal y de términos de servicio:**
  - `notebooklm-py` y `notebooklm-mcp-cli` usan APIs no documentadas de Google.
  - `camoufox` y `flaresolverr` sirven para eludir protecciones anti-bot, el mismo caso que `camofox-browser`, que se retiró por riesgo legal.
  - `craft-anything` no se evaluó.
- **Altas posibles:**
  - YARA-X, antes de retirar `yara`.
  - Agent Toolkit for AWS, sucesor de `aws-mcp`.
  - stegu/webgl-noise.
  - FinRL-Trading, sucesor que recomienda `finrl`.
  - Kimi Code CLI.
- **Grupos posibles:**
  - `dash` en apps de datos en Python;
  - `ltx-2` en video generativo;
  - `openwa` en APIs de WhatsApp;
  - `portkey-gateway` en pasarelas;
  - `deepseek-harness` y `open-interpreter` en agentes de terminal.
- **Discrepancias entre ranking y Guíame.** En 11 grupos el recomendado por puntuación no es el principal de Guíame del 2026-11-27, por ejemplo milvus/qdrant, ffuf/dirsearch y vaultwarden/keepassxc.

## Límites de esta revisión y mejoras propuestas

- **Inflado de estrellas.** La API de GitHub no devolvió la lista de quién da estrella, así que no se pudo comprobar. Los casos dudosos (freedomain, pixelfx, claude-animated-shorts, social-media-research-skills y rea) solo recogen datos medidos.
- **Métricas.** No se volvieron a calcular las puntuaciones de calidad: `score` cambiaría muchas cifras ajenas a esta revisión. Para los repos retirados solo se quitó su entrada. La caché de métricas de `gpt-sovits` y `ace-step-1.5` conserva el nombre anterior hasta el próximo `score`.
- **Mejoras para el detector y el generador:**
  - que el detector de texto caduco reconozca estrellas sin «k» («~240 estrellas») y expresiones como «muy activo»;
  - que el generador de fichas use el último commit de la rama principal y no `pushed_at`;
  - que una prueba detecte comas sin espacio en `one` y `desc`. Se corrigieron 12, en nemo, omnivoice-studio, voxcpm, video-use, openmontage y lemo-opuscar.
- **Sin ejecutar.** No se ejecutó ninguna instalación. Las afirmaciones de producto se basan en la documentación consultada el 2026-12-05.
