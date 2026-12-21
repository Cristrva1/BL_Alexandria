[🏠 Inicio](../README.md) › [📊 Dashboards, analítica y mapas](../categorias/10-anal-tica-visualizaci-n.md) › Librerías de gráficos

# 📚 Lightweight Charts

> Dibuja series de precios, velas y volúmenes interactivos en un navegador a partir de datos que tú preparas para tu gráfico.

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 18.3k | Apache-2.0 | TypeScript | 2026-12-11 |

**Ejecución** 🏠 local · **Rol** 📚 librería/SDK · **Setup** 🟡 medio

**Nivel:** 2 Intermedio — preparación media; requiere programar con él

**Puntuación de calidad** 74/100 · métricas del 2026-12-11 · [cómo se calcula](../calidad.md)

## ¿Qué es?

Una biblioteca JavaScript de TradingView especializada en series temporales financieras.

## ¿Qué hace?

Dibuja líneas, velas de precios y volúmenes a partir de arrays con fechas y valores.

## ¿Cómo lo hace?

Recibe tu serie ordenada cronológicamente y vincula las coordenadas de Canvas con el tiempo y los valores de cada punto.

## ¿Con qué otros repos se combina?

| Repo | Para qué juntarlos | Orden de instalación y cuidados |
|---|---|---|
| [DuckDB](duckdb.md) | Prepara datos resumidos en SQL para alimentar el gráfico. | — |
| [pandas](pandas.md) | Construye y valida la serie cronológica en Python. | — |
| [playwright](playwright.md) | Comprueba en el navegador si el gráfico responde al cursor. | — |
| [Quant Trading Math](quant-trading-math.md) | Combinación recíproca: Quant Trading Math lo enlaza como «Dibuja en el navegador una serie ficticia o un resultado que hayas exportado para explicar el ejercicio». | Orden indicado desde Quant Trading Math: sin orden específico |

Estado en GitHub: activo · último push 2026-12-11 · última versión publicada v5.4.0 (2026-12-09) · licencia declarada Apache-2.0 (consultado el 2026-12-11).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-12-11); no se instaló ni ejecutó. Fuentes: [1](https://tradingview.github.io/lightweight-charts/docs) · [2](https://tradingview.github.io/lightweight-charts/docs/ai) · [3](https://github.com/tradingview/lightweight-charts/releases/tag/v5.4.0) · [4](https://github.com/tradingview/lightweight-charts/blob/v5.4.0/package.json) · [5](https://github.com/tradingview/lightweight-charts/security/advisories)</sub>

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | Sin clave propia de API de IA en la ruta básica. La primera prueba prescinde de claves de API de IA. |
| Claude Code | Referencia para la herramienta; no es una integración |
| Codex | Referencia para la herramienta; no es una integración |
| Antigravity | Referencia para la herramienta; no es una integración |
| Modelos locales | La función básica no necesita un modelo. El ejercicio básico funciona sin cargar un modelo de IA. |
| Coste | Sin pago a un modelo en la ruta básica. Apache-2.0 con atribución. La demo y la librería son gratuitas. Las fuentes externas de datos tienen sus propias condiciones. |
| Equipo | Equipo normal; revisar dependencias. Un navegador moderno basta para la demo. Para integrar usa un proyecto JavaScript y npm. |

La sección Build with AI documenta una skill y referencias para asistentes de código. El gráfico en sí se ejecuta en el navegador.

## Cómo empezar

Pieza para un proyecto de código. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- Un entorno de desarrollo compatible con el lenguaje y los requisitos del README.

1. Abre la guía oficial y observa el ejemplo interactivo con datos de muestra.
2. Para usarlo en tu web, abre la terminal de un proyecto JavaScript con npm e instala el paquete oficial.
3. Crea un gráfico de línea y pasa tres puntos ficticios con fechas distintas en orden creciente siguiendo el ejemplo de la guía.
4. Mueve el cursor entre los puntos y confirma el valor de cada fecha. Si publicas el gráfico, añade la atribución del archivo NOTICE y el enlace a TradingView conforme a la guía.

Comando de entrada seleccionado y presente en la fuente revisada; consulta la instalación completa y sus requisitos. No se ha ejecutado este proyecto.

[Instrucciones originales de instalación](https://tradingview.github.io/lightweight-charts/docs)

[Abrir la web o descarga indicada por el autor](https://tradingview.github.io/lightweight-charts/docs)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar Lightweight Charts para mi objetivo y necesito pasos guiados. Lee https://tradingview.github.io/lightweight-charts/docs. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Abre el ejemplo de línea y pasa el cursor por tres fechas distintas..

**Qué comprobar:** El cursor muestra un valor diferente al recorrer los puntos del gráfico..

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Mostrar tres cierres ficticios en un panel educativo.
- Dibujar velas inventadas junto a una serie de volumen para enseñar qué representa cada dato.

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| Tu objetivo encaja con estos ejemplos: Mostrar tres cierres ficticios en un panel educativo.; Dibujar velas inventadas junto a una serie de volumen para enseñar qué representa cada dato. | buscas una aplicación lista y no quieres preparar un proyecto de código |

**Limitaciones:** Revisar la versión, la licencia y los requisitos del README. La revisión es documental y no acredita una instalación ejecutada. Trae el motor del gráfico. Prepara tú los datos, su licencia y la validación de fechas antes de usarlos.

## Stack y modelos

- **Stack:** TypeScript, package.json
- **Etiquetas:** `gráficos financieros` `javascript` `series temporales`
- **Modo de instalación sugerido:** 📖 **Referencia** — léelo o clónalo; no lo instales de entrada

## Enlaces

- 🐙 GitHub: [tradingview/lightweight-charts](https://github.com/tradingview/lightweight-charts)
- 🌐 Web: <https://www.tradingview.com/lightweight-charts/>

## Fuentes y alcance de revisión

Acceso revisado el 2026-12-11. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/tradingview/lightweight-charts/blob/master/README.md)
- [Fuente 2](https://tradingview.github.io/lightweight-charts/docs)
- [Fuente 3](https://tradingview.github.io/lightweight-charts/docs/ai)
- [Fuente 4](https://github.com/tradingview/lightweight-charts/releases/tag/v5.4.0)
- [Fuente 5](https://github.com/tradingview/lightweight-charts/blob/v5.4.0/package.json)
- [Fuente 6](https://github.com/tradingview/lightweight-charts/security/advisories)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
