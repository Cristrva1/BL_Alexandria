[🏠 Inicio](../README.md) › [🖼️ Generar y editar imágenes con IA](../categorias/11-generaci-n-de-imagen-visi-n.md) › Restauración, upscaling y edición

# 📚 Pillow

> Redimensiona, recorta y convierte imágenes desde Python. Sirve para crear miniaturas y preparar imágenes en lote en tu equipo.

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 14k | MIT-CMU | Python | 2026-12-06 |

**Ejecución** 🏠 local · **Rol** 📚 librería/SDK · **Setup** 🟢 fácil

**Nivel:** 2 Intermedio — preparación sencilla; requiere programar con él

**Puntuación de calidad** 71/100 · métricas del 2026-12-10 · [cómo se calcula](../calidad.md)

## ¿Qué es?

Biblioteca gratuita de Python para abrir, transformar, componer y guardar imágenes.

## ¿Qué hace?

Crea miniaturas que conservan la proporción, recorta y combina imágenes y convierte archivos entre formatos como PNG y JPEG.

## ¿Cómo lo hace?

Carga la imagen, aplica una operación como thumbnail y escribe los píxeles en el formato de salida.

## ¿Con qué otros repos se combina?

| Repo | Para qué juntarlos | Orden de instalación y cuidados |
|---|---|---|
| [OpenCV](opencv.md) | Exporta una imagen anotada por OpenCV y prepara en Pillow la miniatura para mostrarla. | Comprueba OpenCV y Pillow por separado antes de conectarlos mediante un archivo PNG. |
| [FFmpeg](ffmpeg.md) | Prepara imágenes del mismo tamaño con Pillow y úsalas como fotogramas para crear un video. | Genera los fotogramas con Pillow y ábrelos después con FFmpeg. |
| [remotion](remotion.md) | Genera portadas de un tamaño fijo con Pillow e incorpóralas como recursos de una escena. | Exporta una portada con Pillow y agrégala a un proyecto Remotion que ya pueda previsualizarse. |
| [Lighthouse](lighthouse.md) | Combinación recíproca: Lighthouse lo enlaza como «Reduce el peso o tamaño de una imagen de prueba y repite la medición». | Orden indicado desde Lighthouse: Guarda el informe inicial, crea una copia optimizada y compara los resultados con las mismas condiciones. |

Estado en GitHub: activo · último push 2026-12-06 · última versión publicada 13.0.0 (2026-10-16) · licencia declarada NOASSERTION (consultado el 2026-12-06).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-12-06); no se instaló ni ejecutó. Fuentes: [1](https://github.com/python-pillow/Pillow/blob/8aa2310139c4749f16a9533d58da1109e6a617b1/README.md) · [2](https://pillow.readthedocs.io/en/stable/installation/basic-installation.html) · [3](https://pillow.readthedocs.io/en/stable/handbook/tutorial.html) · [4](https://pypi.org/project/pillow/13.0.0/) · [5](https://github.com/python-pillow/Pillow/releases/tag/13.0.0) · [6](https://github.com/python-pillow/Pillow/security/advisories)</sub>

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | Sin clave propia de API de IA en la ruta básica. La ruta básica funciona sin cuenta ni clave de API. |
| Claude Code | Integración no documentada |
| Codex | Integración no documentada |
| Antigravity | Integración no documentada |
| Modelos locales | La función básica no necesita un modelo. Los cambios de la imagen se calculan en tu equipo sin un modelo de IA. |
| Coste | Sin pago a un modelo en la ruta básica. Pillow se distribuye con licencia MIT-CMU. La instalación y la prueba básica no requieren un servicio de pago. |
| Equipo | Equipo normal; revisar dependencias. La versión 13.0.0 requiere Python 3.11 o posterior. Una miniatura de prueba se puede generar sin GPU. |

Claude Code, Codex o Antigravity pueden ayudarte a escribir el script. Python ejecuta Pillow sin suscripción.

## Cómo empezar

Pieza para un proyecto de código. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- Python 3.11 o posterior y pip en un entorno virtual.

1. Comprueba que tienes Python 3.11 o posterior y abre una terminal en la carpeta de un proyecto de prueba. Prepara un entorno virtual para sus dependencias.
2. Dentro del entorno, instala Pillow con el comando de la guía oficial. Comprueba que usas la versión 13.0.0 o posterior.
3. Abre el apartado de miniaturas del tutorial enlazado. Prueba con una imagen propia de 320 × 200 píxeles y fija un máximo de 120 × 120.
4. Guarda el resultado en otro archivo y revisa sus propiedades. Debe medir 120 × 75 píxeles, con la proporción de la imagen original.

**Entrada documentada (consulta la sintaxis original):**

```
python3 -m pip install --upgrade Pillow
```

Comando cotejado con la guía oficial de Pillow. Se probó el procesamiento con la versión 13.0.0 ya disponible en el entorno de pruebas.

[Instrucciones originales de instalación](https://pillow.readthedocs.io/en/stable/installation/basic-installation.html)

[Abrir la web o descarga indicada por el autor](https://pillow.readthedocs.io/en/stable/installation/basic-installation.html)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar Pillow para mi objetivo y necesito pasos guiados. Lee https://pillow.readthedocs.io/en/stable/installation/basic-installation.html. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Usa una imagen de prueba de 320 × 200 píxeles y una caja de 120 × 120 en el ejemplo de miniaturas del tutorial oficial..

**Qué comprobar:** El nuevo archivo de 120 × 75 píxeles conserva la proporción. La imagen de entrada sigue disponible..

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Crear miniaturas de ancho uniforme para una galería web.
- Añadir a un script Python una etapa que convierta las imágenes PNG de una carpeta a JPEG y guarde copias en otra carpeta.

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| Tu objetivo encaja con estos ejemplos: Crear miniaturas de ancho uniforme para una galería web.; Añadir a un script Python una etapa que convierta las imágenes PNG de una carpeta a JPEG y guarde copias en otra carpeta. | Para convertir una imagen desde la terminal sin escribir un script Python, elige ImageMagick. |

**Limitaciones:** Revisar la versión, la licencia y los requisitos del README. La revisión es documental y no acredita una instalación ejecutada. Usa la versión 13.0.0 o posterior para incluir las correcciones de los avisos revisados. Para primeras pruebas, usa imágenes propias.

## Stack y modelos

- **Stack:** Python, Makefile, pyproject.toml, setup.py
- **Etiquetas:** `python` `miniaturas` `conversión de imágenes` `procesamiento por lotes`
- **Modo de instalación sugerido:** 📖 **Referencia** — léelo o clónalo; no lo instales de entrada

## Alternativas (elige una)

| Repo | ⭐ | Qué hace |
|---|---:|---|
| [ImageMagick](imagemagick.md) | 17.9k | Convierte, redimensiona y prepara imágenes desde la terminal. Puedes generar miniaturas y variantes web en tu equipo sin un modelo de IA. |

## Enlaces

- 🐙 GitHub: [python-pillow/Pillow](https://github.com/python-pillow/Pillow)
- 🌐 Web: <https://python-pillow.org>

## Fuentes y alcance de revisión

Acceso revisado el 2026-12-06. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/python-pillow/Pillow/blob/main/README.md)
- [Fuente 2](https://github.com/python-pillow/Pillow/blob/8aa2310139c4749f16a9533d58da1109e6a617b1/README.md)
- [Fuente 3](https://pillow.readthedocs.io/en/stable/installation/basic-installation.html)
- [Fuente 4](https://pillow.readthedocs.io/en/stable/handbook/tutorial.html)
- [Fuente 5](https://pypi.org/project/pillow/13.0.0/)
- [Fuente 6](https://github.com/python-pillow/Pillow/releases/tag/13.0.0)
- [Fuente 7](https://github.com/python-pillow/Pillow/security/advisories)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
