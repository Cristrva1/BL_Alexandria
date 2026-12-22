[🏠 Inicio](../README.md) › [🖼️ Generar y editar imágenes con IA](../categorias/11-generaci-n-de-imagen-visi-n.md) › Modelos, librerías y control

# 📚 Diffusers.js

> Librería JavaScript para generar imágenes, video o música con modelos de difusión que se ejecutan en un navegador con WebGPU.

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 320 | Apache-2.0 | TypeScript | 2026-12-22 |

**Ejecución** 🏠 local · **Rol** 📚 librería/SDK · **Setup** 🟡 medio

**Nivel:** 3 Avanzado — preparación media; requiere programar con él; necesita GPU

**Puntuación de calidad** 49/100 · métricas del 2026-12-22 · [cómo se calcula](../calidad.md)

## ¿Qué es?

Librería de Hugging Face para integrar modelos de difusión en aplicaciones JavaScript.

## ¿Qué hace?

Permite generar imágenes, pequeños clips o audio con un conjunto publicado de modelos compatibles.

## ¿Cómo lo hace?

Carga los pesos y ejecuta en WebGPU las etapas de cada modelo. El navegador puede guardar archivos en caché para volver a usarlos.

## ¿Con qué otros repos se combina?

| Repo | Para qué juntarlos | Orden de instalación y cuidados |
|---|---|---|
| [transformers.js](transformers-js.md) | Integra en una web un paso local de texto o visión con Transformers y conserva la generación de imagen como etapa separada. | — |
| [three.js](three-js.md) | Usa una imagen generada y exportada como textura de una escena ficticia en el navegador. | — |
| [FFmpeg](ffmpeg.md) | Convierte un clip exportado o ajusta su formato y tamaño en una etapa de edición posterior. | — |

Estado en GitHub: activo · último push 2026-12-22 · licencia declarada Apache-2.0 (consultado el 2026-12-22).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-12-22); no se instaló ni ejecutó. Fuentes: [1](https://github.com/huggingface/diffusers.js/blob/main/README.md) · [2](https://github.com/huggingface/diffusers.js/blob/61b861ee2e8a2ac50a94518cad012afaef0ae3cf/README.md) · [3](https://github.com/huggingface/diffusers.js/blob/61b861ee2e8a2ac50a94518cad012afaef0ae3cf/package.json) · [4](https://huggingface.co/blog/diffusersjs) · [5](https://huggingface.co/spaces/webgpu-kernels/diffusers.js) · [6](https://huggingface.co/prism-ml/bonsai-image-ternary-4B-mlx-2bit) · [7](https://github.com/huggingface/diffusers.js/security/advisories)</sub>

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | Sin clave propia de API de IA en la ruta básica. Descarga inicial de pesos por internet. En la ruta de prueba con un modelo público la inferencia ocurre en el navegador sin clave de API de IA. |
| Claude Code | Integración no documentada |
| Codex | Integración no documentada |
| Antigravity | Integración no documentada |
| Modelos locales | Modelos locales documentados. Modelos compatibles de la lista oficial ejecutados en la GPU mediante WebGPU. Aunque parte de los pesos pueda alojarse temporalmente en CPU, la generación sigue necesitando WebGPU. |
| Coste | Sin pago a un modelo en la ruta básica. Librería Apache-2.0 y demo pública. Cada modelo tiene licencia y condiciones de acceso propias. Revisa su tarjeta y el tamaño de la descarga. |
| Equipo | GPU o infraestructura especializada. Navegador con WebGPU, GPU compatible y espacio para los pesos. El soporte y la memoria exigida dependen de cada modelo. |

Las herramientas de código pueden ayudar con la integración. El proyecto no documenta una conexión de ejecución a una suscripción de Claude Code, Codex o Antigravity.

## Cómo empezar

Pieza para un proyecto de código. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- Un entorno de desarrollo compatible con el lenguaje y los requisitos del README.

1. Abre la demo oficial en un navegador con WebGPU habilitado de forma normal. Si el dispositivo no es compatible, detente antes de descargar pesos.
2. Elige un modelo de imagen pública que tu equipo pueda cargar. Revisa su tamaño y licencia en la tabla de Hugging Face. Prueba con un objeto ficticio, por ejemplo una lámpara amarilla sobre un fondo liso.
3. Comprueba que la pestaña muestra el resultado. La primera visita puede descargar varios gigabytes y las siguientes pueden reutilizar la caché local.
4. Para integrarlo en una web, prepara un proyecto JavaScript de prueba, ejecuta el comando documentado en su carpeta y compara el ejemplo con el README. Sirve la app en localhost o HTTPS y revisa qué pesos va a descargar.

**Entrada documentada (consulta la sintaxis original):**

```
npm install --save-exact @huggingface/diffusers@preview
```

Comando de entrada seleccionado y presente en la fuente revisada; consulta la instalación completa y sus requisitos. No se ha ejecutado este proyecto.

[Instrucciones originales de instalación](https://github.com/huggingface/diffusers.js/blob/main/README.md)

[Abrir la web o descarga indicada por el autor](https://huggingface.co/spaces/webgpu-kernels/diffusers.js)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar Diffusers.js para mi objetivo y necesito pasos guiados. Lee https://github.com/huggingface/diffusers.js/blob/main/README.md. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Usa el modo de imagen de la demo con un modelo público apto para tu equipo..

**Qué comprobar:** Al terminar, aparece una imagen de prueba en la pestaña sin contratar una API de generación..

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Generar en el navegador una imagen de un objeto ficticio para una maqueta.
- Probar si un prototipo web puede generar localmente sin un servidor de inferencia propio.

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| Tu objetivo encaja con estos ejemplos: Generar en el navegador una imagen de un objeto ficticio para una maqueta.; Probar si un prototipo web puede generar localmente sin un servidor de inferencia propio. | buscas una aplicación lista y no quieres preparar un proyecto de código |

**Limitaciones:** Revisar la versión, la licencia y los requisitos del README. La revisión es documental y no acredita una instalación ejecutada. Es una versión preliminar. Comprueba la disponibilidad y la licencia del modelo antes de descargar pesos. Elige Diffusers en Python si necesitas integrar su catálogo de modelos o un entorno de entrenamiento en Python.

## Stack y modelos

- **Stack:** TypeScript, package.json
- **Etiquetas:** `WebGPU` `difusión` `JavaScript` `generación local` `navegador`
- **Modo de instalación sugerido:** 📖 **Referencia** — léelo o clónalo; no lo instales de entrada

## Alternativas (elige una)

| Repo | ⭐ | Qué hace |
|---|---:|---|
| [diffusers](diffusers.md) | 34.9k | Librería de Hugging Face para ejecutar y entrenar modelos de difusión de imagen, video y audio desde código. |

## Enlaces

- 🐙 GitHub: [huggingface/diffusers.js](https://github.com/huggingface/diffusers.js)

## Fuentes y alcance de revisión

Acceso revisado el 2026-12-22. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/huggingface/diffusers.js/blob/main/README.md)
- [Fuente 2](https://github.com/huggingface/diffusers.js/blob/61b861ee2e8a2ac50a94518cad012afaef0ae3cf/README.md)
- [Fuente 3](https://github.com/huggingface/diffusers.js/blob/61b861ee2e8a2ac50a94518cad012afaef0ae3cf/package.json)
- [Fuente 4](https://huggingface.co/blog/diffusersjs)
- [Fuente 5](https://huggingface.co/spaces/webgpu-kernels/diffusers.js)
- [Fuente 6](https://huggingface.co/prism-ml/bonsai-image-ternary-4B-mlx-2bit)
- [Fuente 7](https://github.com/huggingface/diffusers.js/security/advisories)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
