[🏠 Inicio](../README.md) › [📄 PDF, OCR y procesamiento de documentos](../categorias/13-documentos-presentaciones.md) › Conversión de documentos para IA

# 📚 LangExtract

> Extrae campos como importes, fechas o nombres de un texto y señala el fragmento original para que puedas comprobar cada dato.

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 39.5k | Apache-2.0 | Python | 2026-12-09 |

**Ejecución** 🔀 híbrido · **Rol** 📚 librería/SDK · **Setup** 🟡 medio

**Nivel:** 2 Intermedio — preparación media; requiere programar con él

**Puntuación de calidad** 60/100 · métricas del 2026-12-09 · [cómo se calcula](../calidad.md)

## ¿Qué es?

Biblioteca de Python para convertir texto en campos estructurados con referencia al fragmento de origen.

## ¿Qué hace?

Extrae clases de datos definidas con ejemplos, devuelve sus atributos y permite revisar la correspondencia con el documento.

## ¿Cómo lo hace?

Divide el texto para enviarlo al modelo y alinea las extracciones con pasajes originales. El modelo puede ejecutarse con un proveedor de nube o en Ollama.

## ¿Con qué otros repos se combina?

| Repo | Para qué juntarlos | Orden de instalación y cuidados |
|---|---|---|
| [Ollama](ollama.md) | Ejecuta el modelo local para el ejemplo de extracción sin clave de API. | Descarga un modelo en Ollama y comprueba su servicio antes de probar el script. |
| [Docling](docling.md) | Convierte primero un PDF de texto en una representación que LangExtract pueda leer. | Abre el PDF con Docling. Usa el texto exportado como entrada de LangExtract. |
| [pandas](pandas.md) | Agrupa las filas de extracción y revisa los valores ausentes en una tabla. | Verifica unos campos con LangExtract antes de pasar los resultados a pandas. |

Estado en GitHub: activo · último push 2026-12-07 · última versión publicada v1.7.2 (2026-11-07) · licencia declarada Apache-2.0 (consultado el 2026-12-09).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-12-09); no se instaló ni ejecutó. Fuentes: [1](https://github.com/google/langextract/blob/main/README.md) · [2](https://github.com/google/langextract/blob/v1.7.2/README.md) · [3](https://github.com/google/langextract/tree/v1.7.2/examples/ollama) · [4](https://github.com/google/langextract/releases/tag/v1.7.2) · [5](https://pypi.org/project/langextract/1.7.2/) · [6](https://github.com/google/langextract/security/advisories)</sub>

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | API de IA opcional. Ollama local no requiere clave de API. Gemini, OpenAI y otros proveedores alojados necesitan sus credenciales según la ruta elegida. |
| Claude Code | Integración no documentada |
| Codex | Integración no documentada |
| Antigravity | Integración no documentada |
| Modelos locales | Modelos locales documentados. La guía oficial documenta Ollama. Verifica que la URL del modelo corresponda al equipo local antes de usar texto privado. |
| Coste | El coste depende del proveedor o la ruta. LangExtract es Apache-2.0. La ruta local usa tu equipo y los pesos escogidos. La ruta alojada aplica el plan y las tarifas del proveedor. |
| Equipo | Memoria y GPU según el modelo. Python 3.10 o posterior para 1.7.2. Los requisitos de CPU, memoria o GPU dependen del modelo y de la longitud del texto. |

Claude Code, Codex y Antigravity pueden ayudar a preparar el script. LangExtract carga el modelo que tú configures.

## Cómo empezar

Pieza para un proyecto de código. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- Python 3.10 o posterior para LangExtract 1.7.2.
- Un motor Ollama con un modelo compatible para la ruta local, o credenciales para la ruta alojada.

1. Abre una terminal en una carpeta con un entorno virtual de Python 3.10 o posterior. Instala LangExtract como indica la guía de la versión revisada.
2. Para la ruta local, abre el ejemplo de Ollama. Descarga un modelo compatible y comprueba que el servidor esté disponible en tu equipo. El modelo y el tamaño de entrada afectan la memoria.
3. En el ejemplo de Python, sustituye el texto por un pedido ficticio y define un campo como importe. Para la primera prueba, usa una frase que contenga exactamente «500 MXN».
4. Verifica el campo devuelto y abre su fragmento de origen. Si la cifra, la moneda o el intervalo no coinciden con el original, revisa el ejemplo de extracción antes de procesar otros textos.

**Entrada documentada (consulta la sintaxis original):**

```
pip install langextract
```

Comando cotejado con el README de la versión. Se comprobó la instalación y la alineación de un campo con una respuesta simulada por HTTP local.

[Instrucciones originales de instalación](https://github.com/google/langextract/blob/v1.7.2/README.md)

[Abrir la web o descarga indicada por el autor](https://github.com/google/langextract/blob/v1.7.2/README.md)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar LangExtract para mi objetivo y necesito pasos guiados. Lee https://github.com/google/langextract/blob/v1.7.2/README.md. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Extrae el campo importe de una nota inventada que dice que un pedido cuesta 500 MXN..

**Qué comprobar:** El campo contiene 500 MXN y el intervalo señalado coincide con ese texto en el documento..

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Extraer importes y moneda de notas de pedido ficticias que ya están en texto.
- Extraer fecha y nombre de evento de un anuncio público y comprobar dónde aparecen.

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| Tu objetivo encaja con estos ejemplos: Extraer importes y moneda de notas de pedido ficticias que ya están en texto.; Extraer fecha y nombre de evento de un anuncio público y comprobar dónde aparecen. | Si necesitas transcribir una imagen o digitalizar un escaneo, extrae texto con OCR antes de elegir los campos. |

**Limitaciones:** Revisar la versión, la licencia y los requisitos del README. La revisión es documental y no acredita una instalación ejecutada. Comprueba cada campo importante contra el texto. Los fragmentos que no se pueden alinear requieren revisión.

## Stack y modelos

- **Stack:** Python, Dockerfile, pyproject.toml
- **Etiquetas:** `extracción estructurada` `citas` `python` `ollama`
- **Modo de instalación sugerido:** 📖 **Referencia** — léelo o clónalo; no lo instales de entrada

## Enlaces

- 🐙 GitHub: [google/langextract](https://github.com/google/langextract)
- 🌐 Web: <https://pypi.org/project/langextract/>

## Fuentes y alcance de revisión

Acceso revisado el 2026-12-09. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/google/langextract/blob/main/README.md)
- [Fuente 2](https://github.com/google/langextract/blob/v1.7.2/README.md)
- [Fuente 3](https://github.com/google/langextract/tree/v1.7.2/examples/ollama)
- [Fuente 4](https://github.com/google/langextract/releases/tag/v1.7.2)
- [Fuente 5](https://pypi.org/project/langextract/1.7.2/)
- [Fuente 6](https://github.com/google/langextract/security/advisories)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
