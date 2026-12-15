[🏠 Inicio](../README.md) › [📈 Investigar finanzas y mercados](../categorias/14-investigar-finanzas-y-mercados.md) › Modelos y backtesting cuantitativo

# 📚 Prediction Market Backtesting

> Añade ejemplos y componentes de backtesting para analizar mercados de predicción con datos y estrategias históricas.

## Cuándo elegir esta ficha

Extensión en Python con componentes Rust 2024. El alcance de MIT y LGPL depende del archivo. Comprueba el formato de datos y los adaptadores de la versión que usarás.

Revisión documental del 2026-11-27. [Fuente 1](https://github.com/evan-kolberg/prediction-market-backtesting/blob/c76e77af00ef53472a9da8f66dae7fdd2d3e5928/Cargo.toml) · [Fuente 2](https://evan-kolberg.github.io/prediction-market-backtesting/license/)

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 1.3k | MIT y LGPL-3.0-or-later según archivo | Python y Rust | 2026-11-22 |

**Ejecución** 🏠 local · **Rol** 📚 librería/SDK · **Setup** 🟡 medio

**Nivel:** 2 Intermedio — preparación media; requiere programar con él

**Puntuación de calidad** 33/100 · métricas del 2026-11-26 · [cómo se calcula](../calidad.md)

## ¿Qué es?

Una colección de ejemplos y componentes para simular estrategias en mercados de predicción.

## ¿Qué hace?

Reproduce eventos históricos y permite comparar qué cambia al variar el periodo de prueba o las comisiones supuestas.

## ¿Cómo lo hace?

Convierte datos históricos en eventos que el simulador usa para evaluar una estrategia.

Estado en GitHub: activo · último push 2026-05-16 · licencia declarada NOASSERTION (consultado el 2026-11-22).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-11-22); no se instaló ni ejecutó. Fuentes: [1](https://github.com/evan-kolberg/prediction-market-backtesting/blob/c76e77af00ef53472a9da8f66dae7fdd2d3e5928/README.md) · [2](https://evan-kolberg.github.io/prediction-market-backtesting/license/) · [3](https://github.com/evan-kolberg/prediction-market-backtesting/blob/v4.1-alpha/LICENSE)</sub>

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | Sin clave propia de API de IA en la ruta básica. La primera prueba descrita no llama a un modelo generativo ni exige una clave de IA. |
| Claude Code | Integración no documentada |
| Codex | Integración no documentada |
| Antigravity | Integración no documentada |
| Modelos locales | La función básica no necesita un modelo. La función básica no depende de un modelo de lenguaje. No se presenta como un asistente de IA autónomo. |
| Coste | Sin pago a un modelo en la ruta básica. Sin pago a un modelo en esta ruta; los recursos, cuentas externas o despliegue elegidos pueden tener costes. |
| Equipo | Equipo normal; revisar dependencias. Entorno compatible con NautilusTrader y datos históricos de una muestra. |

Poder usar un agente para instalar código no acredita que su suscripción ejecute esta aplicación.

## Cómo empezar

Pieza para un proyecto de código. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- Entorno compatible con NautilusTrader y datos históricos de una muestra.

1. Sigue Setup para preparar la versión de NautilusTrader que especifica el proyecto y descarga una muestra histórica del ejemplo.
2. Ejecuta el ejemplo introductorio con pocos datos históricos y sin credenciales de trading.
3. Comprueba el resultado: obtienes un resultado reproducible para el conjunto de datos utilizado.

La primera prueba se propone; no se ejecutó el proyecto.

[Instrucciones originales de instalación](https://evan-kolberg.github.io/prediction-market-backtesting/license/)

[Abrir la web o descarga indicada por el autor](https://evan-kolberg.github.io/prediction-market-backtesting/license/)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar Prediction Market Backtesting para mi objetivo y necesito pasos guiados. Lee https://evan-kolberg.github.io/prediction-market-backtesting/license/. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Ejecuta el ejemplo introductorio con pocos datos históricos y sin credenciales de trading..

**Qué comprobar:** Al repetir la simulación puedes identificar el periodo, los datos y los supuestos que produjeron el resultado..

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Comparar dos supuestos de comisiones con datos pasados.
- Medir cómo cambia una simulación si mueves el intervalo de prueba.

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| quieres contrastar dos supuestos de una simulación sobre el mismo historial | buscas ejecutar operaciones reales o interpretar una simulación como garantía de resultados futuros |

**Limitaciones:** Usa solo simulación. La licencia y atribuciones tienen alcances distintos por componente; lee las notas antes de redistribuir. Cambiar las comisiones o el periodo puede alterar el resultado de la simulación. La revisión fue documental. No se probaron la instalación ni los binarios.

## Stack y modelos

- **Stack:** Python, Cargo.toml, Makefile
- **Modo de instalación sugerido:** 📖 **Referencia** — léelo o clónalo; no lo instales de entrada

## Enlaces

- 🐙 GitHub: [evan-kolberg/prediction-market-backtesting](https://github.com/evan-kolberg/prediction-market-backtesting)

## Fuentes y alcance de revisión

Acceso revisado el 2026-11-22. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/evan-kolberg/prediction-market-backtesting/blob/c76e77af00ef53472a9da8f66dae7fdd2d3e5928/README.md)
- [Fuente 2](https://evan-kolberg.github.io/prediction-market-backtesting/license/)
- [Fuente 3](https://github.com/evan-kolberg/prediction-market-backtesting/blob/v4.1-alpha/LICENSE)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
