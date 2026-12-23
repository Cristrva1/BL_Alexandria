# Alexandría para agentes · Generar y editar imágenes con IA

Categoría 11 completa (13 repos, 3 subcategorías). Generado el 2026-12-23 desde `INDICE_IA.json` e `INDICE_IA.detalle.json` (Biblioteca de Alexandría, Binarias Labs).
Explorador en línea: https://cristrva1.github.io/BL_Alexandria/#/explorar?cat=11 · Ficha de cada repo: `https://cristrva1.github.io/BL_Alexandria/#/repo/<id>`

## Instrucciones para el agente

1. **Lee primero el proyecto**: README, manifiestos (package.json, pyproject, go.mod, docker-compose), infraestructura y lo que ya está instalado. Identifica el problema concreto antes de elegir herramienta.
2. **Propón de 1 a 3 candidatos** de esta lista con motivos ligados al proyecto (qué resuelve, por qué encaja, qué exige). Si nada encaja, dilo; no fuerces una elección.
3. **Nunca instales, clones, descargues ni ejecutes nada sin aprobación explícita del usuario** para ese repo y ese comando. Muestra el comando exacto y dónde se ejecutará antes de pedirla.
4. **Prefiere el `recomendado` de cada grupo de similares**; elige una alternativa solo si su «Cuándo elegirlo» encaja mejor.
5. **Señala los riesgos**: herramientas de uso dual u ofensivo (solo en sistemas propios o con autorización escrita) y licencias BSL, Elastic, SSPL, AGPL u open-core (funciones de pago).
6. **Usa solo los comandos de instalación de este archivo o de la fuente citada.** Si pone «sin comando en el catálogo», lee la fuente oficial y cita la URL; no inventes comandos.
7. Ten en cuenta el nivel de complejidad (1 Básico … 4 Experto) frente a la experiencia del usuario y el entorno disponible.
8. Las fichas son una revisión documental: ningún proyecto se instaló ni se ejecutó al catalogarlo. Comprueba la versión, la licencia y los requisitos en la fuente antes de recomendar. Cualquier prueba activa exige alcance autorizado y un laboratorio separado de producción.

## Tabla de decisión

| Repo | Sub | Para qué | Nivel | Puntuación | Licencia | Papel |
|---|---|---|---|---:|---|---|
| `comfyui` | interfaces | Motor local para crear pipelines de generación de imagen y video con IA… | 3 Avanzado | 81 | GPL-3.0 (OSI copyleft) | sin grupo |
| `invokeai` | interfaces | Suite profesional y unificada para Stable Diffusion que combina una UI web… | 3 Avanzado | 73 | Apache-2.0 (OSI permisiva) | recomendado |
| `krita-ai-diffusion` | interfaces | Plugin para generar y editar imágenes con IA dentro de Krita, con inpainting y… | 2 Intermedio | 58 | GPL-3.0 (OSI copyleft) | alternativa |
| `diffusers` | modelos | Librería de Hugging Face para ejecutar y entrenar modelos de difusión de… | 3 Avanzado | 79 | Apache-2.0 (OSI permisiva) | sin grupo |
| `flux2` | modelos | Código oficial de inferencia de los modelos abiertos FLUX.2 de Black Forest… | 3 Avanzado | 52 | Apache-2.0 (OSI permisiva) | sin grupo |
| `diffusers-js` | modelos | Librería JavaScript para generar imágenes, video o música con modelos de… | 3 Avanzado | 49 | Apache-2.0 (OSI permisiva) | sin grupo |
| `pillow` | edicion | Redimensiona, recorta y convierte imágenes desde Python. | 2 Intermedio | 72 | MIT-CMU (OSI permisiva) | sin grupo |
| `rembg` | edicion | Herramienta para quitar el fondo de imágenes en local, por CLI, librería o… | 2 Intermedio | 69 | MIT (OSI permisiva) | sin grupo |
| `upscayl` | edicion | Aplicación de escritorio libre para ampliar y mejorar imágenes con IA… | 1 Básico | 68 | AGPL-3.0 (OSI copyleft) | sin grupo |
| `real-esrgan` | edicion | Modelo y herramientas de superresolución para ampliar y mejorar visualmente… | 2 Intermedio | 57 | BSD-3-Clause (OSI permisiva) | sin grupo |
| `imagemagick` | edicion | Convierte, redimensiona y prepara imágenes desde la terminal. | 1 Básico | 56 | ImageMagick (sin licencia detectada) | sin grupo |
| `chainner` | edicion | Interfaz por nodos para encadenar procesamiento de imágenes con IA y clásico… | 2 Intermedio | 53 | GPL-3.0 (OSI copyleft) | sin grupo |
| `codeformer` | edicion | Modelo para restaurar rostros en fotos antiguas, borrosas o dañadas. | 2 Intermedio | 41 | S-Lab License 1.0 (no comercial) (source-available) | sin grupo |

Puntuación 0-100: adopción 25, mantenimiento 25, licencia 15, madurez 10, respaldo 10, encaje 10, seguridad 5. Papel: posición en su grupo de similares; «sin grupo» = no hay otro repo equivalente en el catálogo.

## Fichas

### ComfyUI (`comfyui`)

- **Repo:** https://github.com/Comfy-Org/ComfyUI · GPL-3.0 · nivel 3 · 81/100
- **Qué es:** ComfyUI, motor modular de creación con IA basado en grafos de nodos, mantenido por Comfy Org. Licencia GPL-3.0.
- **Cuándo elegirlo:** Casos: Crear un pipeline reproducible de imagen; Comparar dos ajustes del mismo modelo.
- **Requisitos:** nivel 3: preparación pesada; Python o distribución elegida; modelo; RAM y GPU según workflow; hardware prerequisites; API de IA: opcional; Python o distribución elegida; modelo; RAM y GPU según workflow.
- **Instalación (documentada en la fuente; no ejecutada):** fuente https://github.com/Comfy-Org/ComfyUI/blob/master/README.md

  ```bash
  pip install comfy-cli
  comfy install
  ```
- **Primera prueba propuesta (no ejecutada):** Carga un workflow mínimo y conecta modelo, prompt, sampler y guardado Éxito: Obtienes una imagen y puedes identificar los nodos que la produjeron
- **Combina con:** `flux2` [11/modelos], `krita-ai-diffusion`, `real-esrgan` [11/edicion], `hunyuanvideo-1-5` [12/generativo]
- **Alternativas:** `wan2gp`
- **Riesgos y avisos:** Alternativas (elige una): wan2gp. Revisa los nodos personalizados antes de instalarlos: ejecutan código arbitrario. El modo offline desactiva nodos API opcionales; importar un workflow puede exigir modelos o nodos adicionales.

### InvokeAI (`invokeai`)

- **Repo:** https://github.com/invoke-ai/InvokeAI · Apache-2.0 · nivel 3 · 73/100 · recomendado en «Interfaces de creación de imágenes»
- **Qué es:** Invoke (InvokeAI), suite creativa de IA para medios visuales, de Invoke AI. Licencia Apache-2.0.
- **Cuándo elegirlo:** Casos: Retocar una ilustración por regiones; Organizar variantes de una producción visual.
- **Requisitos:** nivel 3: preparación pesada; Launcher o instalación oficial; modelo admitido; hardware según checkpoint; hardware prerequisites; API de IA: no; Launcher o instalación oficial; modelo admitido; hardware según checkpoint.
- **Instalación:** sin comando en el catálogo; ver README oficial. Fuente: https://github.com/invoke-ai/InvokeAI/blob/main/README.md
- **Primera prueba propuesta (no ejecutada):** Abre un canvas, genera una zona pequeña y conserva la imagen original en otra capa Éxito: Puedes comparar la zona editada y sus parámetros
- **Combina con:** `diffusers` [11/modelos], `flux2` [11/modelos], `real-esrgan` [11/edicion]
- **Alternativas:** `krita-ai-diffusion`
- **Riesgos y avisos:** Alternativas (elige una): krita-ai-diffusion. La interfaz y sus modelos se preparan por separado; comienza con la instalación recomendada y un único modelo.

### Krita AI Diffusion (`krita-ai-diffusion`)

- **Repo:** https://github.com/Acly/krita-ai-diffusion · GPL-3.0 · nivel 2 · 58/100 · alternativa en «Interfaces de creación de imágenes»
- **Qué es:** Generative AI for Krita, plugin para usar IA generativa dentro de Krita, de @Acly (Interstice). Licencia GPL-3.0.
- **Cuándo elegirlo:** Casos: Completar un fondo en una ilustración; Usar un boceto para guiar una imagen.
- **Requisitos:** nivel 2: preparación media; Krita compatible; plugin; servidor local o Cloud; GPU recomendada para local; hardware prerequisites; API de IA: opcional; Krita compatible; plugin; servidor local o Cloud; GPU recomendada para local.
- **Instalación:** sin comando en el catálogo; ver README oficial. Fuente: https://docs.interstice.cloud/installation
- **Primera prueba propuesta (no ejecutada):** Selecciona una región de una imagen propia y genera una modificación en otra capa Éxito: Puedes aceptar o descartar la capa manteniendo el original
- **Combina con:** `comfyui`, `flux2` [11/modelos], `real-esrgan` [11/edicion]
- **Alternativas:** `invokeai`
- **Riesgos y avisos:** Alternativas (elige una): invokeai. El autor recomienda al menos 6 GB VRAM NVIDIA para local; CPU es posible pero muy lenta; revisa soporte del backend de tu GPU.

### diffusers (`diffusers`)

- **Repo:** https://github.com/huggingface/diffusers · Apache-2.0 · nivel 3 · 79/100
- **Qué es:** Diffusers, la librería de Hugging Face para modelos de difusión preentrenados. Licencia Apache-2.0.
- **Cuándo elegirlo:** Casos: Integrar generación de imágenes en Python; Experimentar con modelos de video o audio compatibles.
- **Requisitos:** nivel 3: preparación pesada, requiere programar con él, necesita GPU; Python y PyTorch; modelo y pipeline compatibles; GPU o memoria suficientes; hardware prerequisites; API de IA: no; Python y PyTorch; modelo y pipeline compatibles; GPU o memoria suficientes.
- **Instalación (documentada en la fuente; no ejecutada):** `pip install --upgrade diffusers[torch]` — fuente: https://github.com/huggingface/diffusers/blob/main/README.md
- **Primera prueba propuesta (no ejecutada):** Carga un pipeline sencillo y fija semilla y tamaño para producir una imagen de prueba Éxito: Puedes guardar imagen y configuración del pipeline
- **Combina con:** `flux2`, `peft` [24/entrenamiento], `transformers` [24/entrenamiento], `cosmos` [24/modelos]
- **Alternativas:** `diffusers-js`
- **Riesgos y avisos:** Sin alternativas declaradas. Instalar Diffusers no descarga todos los modelos; elige el pipeline y comprueba su licencia y hardware.

### FLUX.2 (`flux2`)

- **Repo:** https://github.com/black-forest-labs/flux2 · Apache-2.0 · nivel 3 · 52/100
- **Qué es:** Código oficial de inferencia de los modelos FLUX.2 de Black Forest Labs. El código es Apache-2.0, pero los pesos tienen licencias distintas: los modelos 4B [klein] son Apache-2.0 y los 9B y FLUX.2 [dev] (32B) usan la FLUX Non-Commercial…
- **Cuándo elegirlo:** Casos: Generar imágenes de producto en tu propia GPU; Editar una foto combinando varias imágenes de referencia. Evítalo si Necesitas uso comercial con las variantes 9B o [dev] sin licencia, o no tienes GPU; revisa los límites antes de elegirlo.
- **Requisitos:** nivel 3: preparación pesada, necesita GPU; Python 3.12; GPU NVIDIA con CUDA; unos 8 GB de VRAM para klein 4B y bastante más para FLUX.2 [dev]; pesos desde Hugging Face; hardware gpu; API de IA: opcional; Python 3.12; GPU NVIDIA con CUDA; memoria de vídeo según la variante; pesos desde Hugging Face.
- **Instalación (documentada en la fuente; no ejecutada):** fuente https://github.com/black-forest-labs/flux2/blob/main/README.md

  ```bash
  python3.12 -m venv .venv
  source .venv/bin/activate
  pip install -e . --extra-index-url https://download.pytorch.org/whl/cu129 --no-cache-dir
  ```
- **Primera prueba propuesta (no ejecutada):** Genera una imagen pequeña con FLUX.2 [klein] 4B desde la CLI interactiva Éxito: Obtienes la imagen y sabes qué variante y qué licencia usaste
- **Combina con:** `comfyui` [11/interfaces], `diffusers`, `real-esrgan` [11/edicion], `invokeai` [11/interfaces], `krita-ai-diffusion` [11/interfaces]
- **Riesgos y avisos:** Open-core o uso comercial limitado: parte de las funciones o datos son de pago. Sin alternativas declaradas. Revisa la licencia de cada peso: varios no permiten uso comercial. La licencia del código no cubre todos los pesos: revisa la de cada variante antes de un uso comercial.

### Diffusers.js (`diffusers-js`)

- **Repo:** https://github.com/huggingface/diffusers.js · Apache-2.0 · nivel 3 · 49/100
- **Qué es:** Librería de Hugging Face para integrar modelos de difusión en aplicaciones JavaScript.
- **Cuándo elegirlo:** Casos: Generar en el navegador una imagen de un objeto ficticio para una maqueta.; Probar si un prototipo web puede generar localmente sin un servidor de inferencia propio.
- **Requisitos:** nivel 3: preparación media, requiere programar con él, necesita GPU; TypeScript, package.json; hardware gpu; API de IA: no; Un entorno de desarrollo compatible con el lenguaje y los requisitos del README..
- **Instalación (documentada en la fuente; no ejecutada):** `npm install --save-exact @huggingface/diffusers@preview` — fuente: https://github.com/huggingface/diffusers.js/blob/main/README.md
- **Primera prueba propuesta (no ejecutada):** Usa el modo de imagen de la demo con un modelo público apto para tu equipo. Éxito: Al terminar, aparece una imagen de prueba en la pestaña sin contratar una API de generación.
- **Combina con:** `transformers.js` [8/motores], `three.js` [26/animacion], `ffmpeg` [12/edicion]
- **Alternativas:** `diffusers`

### Pillow (`pillow`)

- **Repo:** https://github.com/python-pillow/Pillow · MIT-CMU · nivel 2 · 72/100
- **Qué es:** Biblioteca gratuita de Python para abrir, transformar, componer y guardar imágenes.
- **Cuándo elegirlo:** Casos: Crear miniaturas de ancho uniforme para una galería web.; Añadir a un script Python una etapa que convierta las imágenes PNG de una carpeta a JPEG y guarde copias en otra carpeta. Evítalo si Para convertir una imagen desde la terminal sin escribir un script Python, elige ImageMagick.
- **Requisitos:** nivel 2: preparación sencilla, requiere programar con él; Python, Makefile, pyproject.toml, setup.py; API de IA: no; Python 3.11 o posterior y pip en un entorno virtual..
- **Instalación (documentada en la fuente; no ejecutada):** `python3 -m pip install --upgrade Pillow` — fuente: https://pillow.readthedocs.io/en/stable/installation/basic-installation.html
- **Primera prueba propuesta (no ejecutada):** Usa una imagen de prueba de 320 × 200 píxeles y una caja de 120 × 120 en el ejemplo de miniaturas del tutorial oficial. Éxito: El nuevo archivo de 120 × 75 píxeles conserva la proporción. La imagen de entrada sigue disponible.
- **Combina con:** `opencv` [28/vision], `ffmpeg` [12/edicion], `remotion` [30/motores], `lighthouse` [7/calidad]
- **Alternativas:** `imagemagick`

### rembg (`rembg`)

- **Repo:** https://github.com/danielgatis/rembg · MIT · nivel 2 · 69/100
- **Qué es:** rembg, herramienta para quitar el fondo de imágenes en local, de @danielgatis. Licencia MIT. Según su README, la patrocina PhotoRoom.
- **Cuándo elegirlo:** Casos: Preparar una foto de producto; Crear un recorte para una composición.
- **Requisitos:** nivel 2: pip o CLI; GPU opcional; Python compatible; CPU o backend GPU elegido; imagen propia; descarga inicial de modelo; hardware prerequisites; API de IA: opcional; Python compatible; CPU o backend GPU elegido; imagen propia; descarga inicial de modelo.
- **Instalación (documentada en la fuente; no ejecutada):** `pip install "rembg[cpu,cli]" # for library + cli` — fuente: https://github.com/danielgatis/rembg/blob/main/README.md
- **Primera prueba propuesta (no ejecutada):** Quita el fondo de una imagen simple y guarda un PNG con transparencia Éxito: Puedes abrir el PNG y revisar bordes sobre fondos claro y oscuro
- **Combina con:** `comfyui` [11/interfaces], `real-esrgan`, `gradio` [25/apps], `codeformer`
- **Riesgos y avisos:** Sin alternativas declaradas. Elige CPU o GPU según tu entorno y comprueba el modelo activo; ejecutar rembg no implica que hayas elegido siempre una ruta local.

### Upscayl (`upscayl`)

- **Repo:** https://github.com/upscayl/upscayl · AGPL-3.0 · nivel 1 · 68/100
- **Qué es:** Aplicación de código abierto (AGPL-3.0) del proyecto Upscayl.
- **Cuándo elegirlo:** Casos: ampliar fotos antiguas o de baja resolución para imprimirlas; escalar en lote una carpeta de imágenes para una web.
- **Requisitos:** nivel 1: preparación sencilla, app o instalador listo para usar; TypeScript, package.json; API de IA: no; Un sistema compatible y una copia de datos o archivos para la primera prueba..
- **Instalación (documentada en la fuente; no ejecutada):** `brew install --cask upscayl` — fuente: https://github.com/upscayl/upscayl/blob/main/README.md
- **Primera prueba propuesta (no ejecutada):** Instala la release para tu sistema, abre una imagen pequeña y amplíala x4 con el modelo por defecto. Éxito: La imagen ampliada se guarda en la carpeta elegida con más detalle que el original.
- **Combina con:** `real-esrgan`, `gallery-dl` [4/social], `codeformer`
- **Riesgos y avisos:** AGPL: si lo modificas y lo expones en red, debes publicar tus cambios. La IA inventa detalles plausibles: no uses el resultado como evidencia documental.

### Real-ESRGAN (`real-esrgan`)

- **Repo:** https://github.com/xinntao/Real-ESRGAN · BSD-3-Clause · nivel 2 · 57/100
- **Qué es:** Real-ESRGAN, modelo y herramientas de superresolución de imágenes y vídeo, de @xinntao (Tencent ARC). Licencia BSD-3-Clause. Su última release es v0.3.0 (septiembre de 2022) y el último commit en la rama principal es del 2 de abril de 2024.
- **Cuándo elegirlo:** Quieres reproducir una etapa de ampliación de imágenes o vídeo en un proyecto existente. Evítalo si necesitas soporte reciente para tu equipo o recuperar detalles que la imagen original nunca registró.
- **Requisitos:** nivel 2: preparación media; Python y PyTorch o binario ncnn compatible; modelo; imagen de prueba; hardware prerequisites; API de IA: no; Python y PyTorch o binario ncnn compatible; modelo; imagen de prueba.
- **Instalación (documentada en la fuente; no ejecutada):** fuente https://github.com/xinntao/Real-ESRGAN/blob/master/README.md

  ```bash
  git clone https://github.com/xinntao/Real-ESRGAN.git
      cd Real-ESRGAN

  # Install basicsr - https://github.com/xinntao/BasicSR
      # We use BasicSR for both training and inference
      pip install basicsr
      # facexlib and gfpgan are for face enhancement
      pip install facexlib
      pip install gfpgan
      pip install -r requirements.txt
      python setup.py develop
  ```
- **Primera prueba propuesta (no ejecutada):** Amplía una imagen propia y compara detalles y artefactos con la original Éxito: Puedes revisar tamaño de salida, nitidez y detalles inventados
- **Combina con:** `codeformer`, `comfyui` [11/interfaces], `rembg`
- **Riesgos y avisos:** Sin alternativas declaradas. Sin mantenimiento activo desde 2024. La superresolución generativa puede añadir detalles; no recupera de forma verificable información ausente en la imagen.

### ImageMagick (`imagemagick`)

- **Repo:** https://github.com/ImageMagick/ImageMagick · ImageMagick · nivel 1 · 56/100
- **Qué es:** Herramienta de terminal y biblioteca de código abierto para transformar imágenes.
- **Cuándo elegirlo:** Quieres convertir o preparar imágenes propias en tu equipo con acciones repetibles. Evítalo si Prefieres un editor visual o necesitas generar una imagen con IA.
- **Requisitos:** nivel 1: preparación sencilla; C; API de IA: no; Sistema compatible y terminal; Paquete oficial para tu arquitectura; Un PNG propio de 800 × 800 píxeles.
- **Instalación:** sin comando en el catálogo; ver README oficial. Fuente: https://imagemagick.org/download/
- **Primera prueba propuesta (no ejecutada):** En una carpeta temporal con una imagen cuadrada propia llamada muestra.png, ejecuta magick muestra.png -resize 320x320 miniatura.png. Éxito: Se crea miniatura.png. Con una entrada cuadrada de 800 × 800 píxeles, la salida mide 320 × 320.
- **Alternativas:** `pillow`

### chaiNNer (`chainner`)

- **Repo:** https://github.com/chaiNNer-org/chaiNNer · GPL-3.0 · nivel 2 · 53/100
- **Qué es:** Aplicación de código abierto (GPL-3.0) de la organización chaiNNer, nacida como herramienta de escalado con IA. Activa y multiplataforma.
- **Cuándo elegirlo:** Casos: escalar y restaurar lotes de imágenes con varios modelos en cadena; crear flujos repetibles de conversión y retoque de imágenes.
- **Requisitos:** nivel 2: preparación media, app o instalador listo para usar; Python, package.json, pyproject.toml, requirements.txt; API de IA: no; Un sistema compatible y una copia de datos o archivos para la primera prueba..
- **Instalación:** sin comando en el catálogo; ver README oficial. Fuente: https://github.com/chaiNNer-org/chaiNNer/blob/main/README.md
- **Primera prueba propuesta (no ejecutada):** Instala la release, deja que descargue su Python integrado e instala PyTorch o NCNN desde el gestor de dependencias; después escala una imagen con un modelo. Éxito: El flujo de nodos procesa la imagen y guarda el resultado sin errores.
- **Combina con:** `real-esrgan`, `pytorch` [24/entrenamiento], `codeformer`
- **Riesgos y avisos:** Algunos usuarios de NCNN con GPU no NVIDIA obtienen salidas negras por falta de memoria, según el README.

### CodeFormer (`codeformer`)

- **Repo:** https://github.com/sczhou/CodeFormer · S-Lab License 1.0 (no comercial) · nivel 2 · 41/100
- **Qué es:** CodeFormer, modelo de restauración ciega de rostros (NeurIPS 2022) de S-Lab, Nanyang Technological University. Licencia NTU S-Lab License 1.0, solo uso no comercial (GitHub muestra NOASSERTION).
- **Cuándo elegirlo:** Casos: Experimentar con restauración de una fotografía; Comparar restauradores sobre material propio.
- **Requisitos:** nivel 2: preparación media, requiere programar con él; Python y entorno indicado; PyTorch; pesos; imagen propia de prueba; hardware prerequisites; API de IA: no; Python y entorno indicado; PyTorch; pesos; imagen propia de prueba.
- **Instalación (documentada en la fuente; no ejecutada):** `git clone https://github.com/sczhou/CodeFormer` — fuente: https://github.com/sczhou/CodeFormer/blob/master/README.md
- **Primera prueba propuesta (no ejecutada):** Restaura una copia y compara dos ajustes de fidelidad con la foto original Éxito: Puedes observar el equilibrio entre parecido, limpieza y artefactos
- **Combina con:** `real-esrgan`, `comfyui` [11/interfaces], `rembg`, `deep-live-cam` [28/rostros], `upscayl`, `chainner`
- **Riesgos y avisos:** Open-core o uso comercial limitado: parte de las funciones o datos son de pago. Licencia confirmada leyendo LICENSE el 2026-11-16 (GitHub: NOASSERTION). Sin alternativas declaradas. Licencia no comercial. No copies como comando la anotación entre paréntesis de dlib en el README; los rasgos generados no prueban el aspecto original.

## Cómo referenciarlo desde AGENTS.md o CLAUDE.md

Guarda este archivo como `docs/alexandria/categoria-11.md` y añade:

```markdown
## Herramientas externas
Antes de proponer herramientas de «Generar y editar imágenes con IA», lee `docs/alexandria/categoria-11.md` y sigue sus
«Instrucciones para el agente». No instales ni ejecutes nada de esa lista sin mi aprobación explícita.
```

En Claude Code también sirve una importación directa en `CLAUDE.md`: `@docs/alexandria/categoria-11.md` (carga el archivo en cada sesión; úsala solo si el tema es central en el proyecto).
