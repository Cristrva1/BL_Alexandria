[🏠 Inicio](../README.md) › [📊 Dashboards, analítica y mapas](../categorias/10-anal-tica-visualizaci-n.md) › Datos geoespaciales, fotogrametría y mapas

# 📂 Natural Earth Vector

> Descarga capas vectoriales de dominio público para crear mapas de países, fronteras y rasgos geográficos a escala mundial.

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 2.3k | Dominio público (Natural Earth) | HTML | 2026-12-10 |

**Ejecución** 🏠 local · **Rol** 📂 catálogo/recurso · **Setup** 🟢 fácil

**Nivel:** 1 Básico — material de consulta: se lee, no se instala

**Puntuación de calidad** 31/100 · métricas del 2026-12-10 · [cómo se calcula](../calidad.md)

## ¿Qué es?

Colección de archivos cartográficos vectoriales para mapas generales.

## ¿Qué hace?

Proporciona datos culturales y físicos en capas de diferentes escalas.

## ¿Cómo lo hace?

Distribuye entidades geográficas con atributos en formatos compatibles con visores y herramientas de cartografía.

## ¿Con qué otros repos se combina?

| Repo | Para qué juntarlos | Orden de instalación y cuidados |
|---|---|---|
| [QGIS](qgis.md) | Abre la capa para filtrar y dar estilo a las entidades que necesitas. | Descarga el GeoJSON antes de cargarlo como capa vectorial. |
| [Leaflet](leaflet.md) | Dibuja la capa de países en una página de ejemplo con interacciones sencillas. | Comprueba el GeoJSON y después añádelo a tu mapa Leaflet. |
| [MapLibre GL JS](maplibre.md) | Muestra la colección como fuente vectorial de un mapa web con sus propios estilos. | Confirma el archivo y sus atributos antes de definir el estilo del mapa. |

Estado en GitHub: activo · último push 2024-04-22 · última versión publicada v5.1.2 (2022-05-13) · licencia declarada NOASSERTION (consultado el 2026-12-10).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-12-10); no se instaló ni ejecutó. Fuentes: [1](https://github.com/nvkelso/natural-earth-vector/blob/master/README.md) · [2](https://github.com/nvkelso/natural-earth-vector/blob/v5.1.2/geojson/ne_110m_admin_0_countries.geojson) · [3](https://www.naturalearthdata.com/about/terms-of-use/) · [4](https://www.naturalearthdata.com/downloads/110m-cultural-vectors/110m-admin-0-countries/) · [5](https://github.com/nvkelso/natural-earth-vector/releases/tag/v5.1.2)</sub>

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | Sin clave propia de API de IA en la ruta básica. El ejercicio funciona sin clave de API. |
| Claude Code | Integración no documentada |
| Codex | Integración no documentada |
| Antigravity | Integración no documentada |
| Modelos locales | La función básica no necesita un modelo. La ruta básica funciona en el equipo sin cargar un modelo de IA. |
| Coste | Sin pago a un modelo en la ruta básica. Los datos de Natural Earth se publican en el dominio público. La descarga no requiere pago. |
| Equipo | Equipo normal; revisar dependencias. Un navegador para descargar y un editor o visor compatible con GeoJSON. |

Claude Code, Codex o Antigravity pueden ayudar a preparar el ejercicio. Tu equipo ejecuta la comprobación.

## Cómo empezar

Material para leer. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- Navegador y editor o visor de GeoJSON.

1. Abre la capa de países a escala 1:110 millones en los archivos publicados de Natural Earth y descarga el GeoJSON del ejemplo.
2. Cárgalo en un visor compatible o ábrelo como texto en un editor. Busca México por el código MEX en el campo ADM0_A3.
3. Comprueba que esa entidad tiene propiedades y una geometría. Usa la escala de mayor detalle que convenga a tu mapa si necesitas acercar más.

Se comprobó la descarga de v5.1.2, su hash y la entidad MEX. La capa está preparada para mapas de escala mundial.

[Instrucciones originales de instalación](https://github.com/nvkelso/natural-earth-vector/blob/v5.1.2/geojson/ne_110m_admin_0_countries.geojson)

[Abrir la web o descarga indicada por el autor](https://github.com/nvkelso/natural-earth-vector/blob/v5.1.2/geojson/ne_110m_admin_0_countries.geojson)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar Natural Earth Vector para mi objetivo y necesito pasos guiados. Lee https://github.com/nvkelso/natural-earth-vector/blob/v5.1.2/geojson/ne_110m_admin_0_countries.geojson. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Descarga la capa GeoJSON de países y busca ADM0_A3 con valor MEX..

**Qué comprobar:** Encuentras una sola entidad con nombre Mexico y geometría vectorial..

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Preparar la capa de países de un mapa de referencia a escala mundial.
- Crear una lámina educativa y resaltar México sin partir de una captura de pantalla.

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| Tu objetivo encaja con estos ejemplos: Preparar la capa de países de un mapa de referencia a escala mundial.; Crear una lámina educativa y resaltar México sin partir de una captura de pantalla. | Si buscas una interfaz para dibujar o publicar mapas, abre los datos en un visor o biblioteca cartográfica. |

**Limitaciones:** Revisar la versión, la licencia y los requisitos del README. La revisión es documental y no acredita una instalación ejecutada. La capa está generalizada para mapas a esa escala. Para un trabajo local que requiera precisión, consulta la fuente apropiada para ese territorio.

## Stack y modelos

- **Stack:** HTML, Dockerfile, Makefile
- **Etiquetas:** `cartografía` `geojson` `mapas` `datos abiertos`
- **Modo de instalación sugerido:** 📖 **Referencia** — léelo o clónalo; no lo instales de entrada

## Enlaces

- 🐙 GitHub: [nvkelso/natural-earth-vector](https://github.com/nvkelso/natural-earth-vector)
- 🌐 Web: <https://www.naturalearthdata.com/>

## Fuentes y alcance de revisión

Acceso revisado el 2026-12-10. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/nvkelso/natural-earth-vector/blob/master/README.md)
- [Fuente 2](https://github.com/nvkelso/natural-earth-vector/blob/v5.1.2/geojson/ne_110m_admin_0_countries.geojson)
- [Fuente 3](https://www.naturalearthdata.com/about/terms-of-use/)
- [Fuente 4](https://www.naturalearthdata.com/downloads/110m-cultural-vectors/110m-admin-0-countries/)
- [Fuente 5](https://github.com/nvkelso/natural-earth-vector/releases/tag/v5.1.2)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
