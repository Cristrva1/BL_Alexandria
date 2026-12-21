[🏠 Inicio](../README.md) › [📈 Investigar finanzas y mercados](../categorias/14-investigar-finanzas-y-mercados.md) › Ejemplos y aprendizaje

# 📚 Quant Trading Math

> Curso y librería Python para practicar estadística, series de tiempo y evaluación de simulaciones de mercado con datos ficticios.

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 4.1k | MIT | Python | 2026-12-21 |

**Ejecución** 🏠 local · **Rol** 📚 librería/SDK · **Setup** 🟡 medio · **MCP** 🔌 sí

**Nivel:** 3 Avanzado — preparación media; requiere programar con él; necesita GPU

**Puntuación de calidad** 53/100 · métricas del 2026-12-21 · [cómo se calcula](../calidad.md)

## ¿Qué es?

Material educativo con módulos de estadística aplicada, series de tiempo y evaluación de simulaciones.

## ¿Qué hace?

Explica por qué una métrica puede cambiar al probar muchas variantes y permite reproducir ejemplos con funciones de Python.

## ¿Cómo lo hace?

NumPy y SciPy ejecutan los cálculos. El repositorio incluye pruebas unitarias y un servidor MCP opcional que expone funciones a clientes compatibles.

## ¿Con qué otros repos se combina?

| Repo | Para qué juntarlos | Orden de instalación y cuidados |
|---|---|---|
| [marimo](marimo.md) | Reúne en un cuaderno reproducible la serie ficticia, sus supuestos y el resultado numérico. | — |
| [vectorbt](vectorbt.md) | Genera series de resultados de una simulación y revisa después sus estadísticas como un ejercicio independiente. | — |
| [Lightweight Charts](lightweight-charts.md) | Dibuja en el navegador una serie ficticia o un resultado que hayas exportado para explicar el ejercicio. | — |

Estado en GitHub: activo · último push 2026-12-10 · licencia declarada MIT (consultado el 2026-12-21).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-12-21); no se instaló ni ejecutó. Fuentes: [1](https://github.com/51bodila/quant-trading-math/blob/19e52378e8ac499bd833d51c35bb6efbadf4315c/README.md) · [2](https://github.com/51bodila/quant-trading-math/blob/19e52378e8ac499bd833d51c35bb6efbadf4315c/pyproject.toml) · [3](https://github.com/51bodila/quant-trading-math/blob/19e52378e8ac499bd833d51c35bb6efbadf4315c/qtmath/mcp_server.py) · [4](https://github.com/51bodila/quant-trading-math/actions/runs/48605191913) · [5](https://github.com/51bodila/quant-trading-math/security/advisories)</sub>

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | Sin clave propia de API de IA en la ruta básica. Las funciones y la lectura son gratuitas y no requieren claves. PyPI y GitHub pueden servir archivos durante la instalación. |
| Claude Code | Herramienta MCP para el agente |
| Codex | Herramienta MCP para el agente |
| Antigravity | Integración no documentada |
| Modelos locales | La función básica no necesita un modelo. Los cálculos básicos se ejecutan en Python en tu equipo y no requieren un modelo de IA. |
| Coste | Sin pago a un modelo en la ruta básica. Código MIT y ejemplos públicos. Solo se necesita un equipo con Python para el ejercicio básico. No hay una compra obligatoria. |
| Equipo | Equipo normal; revisar dependencias. Python 3.10 o posterior, Git para la instalación documentada y un entorno virtual. Los ejercicios básicos no requieren GPU. |

El README documenta Claude Code y Codex CLI como clientes MCP. El coste del agente se determina por separado. No se verificó Antigravity.

## Cómo empezar

Pieza para un proyecto de código. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- Un entorno de desarrollo compatible con el lenguaje y los requisitos del README.

1. Empieza por el nivel Statistics del README. Lee el ejemplo sobre comparar muchas pruebas y anota por qué aparece un resultado por azar cuando repites el experimento.
2. Si quieres calcularlo en tu equipo, prepara Python 3.10 o posterior y Git. Crea y activa un entorno virtual Python en una carpeta de práctica.
3. Con el entorno activo, ejecuta el comando de instalación del README. Abre Python en esa terminal y prueba import qtmath as qm. Las dependencias declaradas son NumPy y SciPy.
4. Ejecuta qm.prob_at_least_one_false_win(20) con los valores del ejemplo. El resultado esperado ronda 0,64 bajo ese supuesto. Si vas a usar MCP, empieza con datos sintéticos y revisa la configuración del cliente antes de conectarlo.

**Entrada documentada (consulta la sintaxis original):**

```
pip install git+https://github.com/51bodila/quant-trading-math
```

Comando de entrada seleccionado y presente en la fuente revisada; consulta la instalación completa y sus requisitos. No se ha ejecutado este proyecto.

[Instrucciones originales de instalación](https://github.com/51bodila/quant-trading-math/blob/main/README.md)

[Abrir la web o descarga indicada por el autor](https://github.com/51bodila/quant-trading-math/blob/19e52378e8ac499bd833d51c35bb6efbadf4315c/README.md)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar Quant Trading Math para mi objetivo y necesito pasos guiados. Lee https://github.com/51bodila/quant-trading-math/blob/main/README.md. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Abre Statistics y, tras instalar, reproduce qm.prob_at_least_one_false_win(20) con el ejemplo del README..

**Qué comprobar:** El cálculo devuelve aproximadamente 0,64 para los supuestos del ejercicio..

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Repetir un ejercicio de falsos positivos con un conjunto ficticio de simulaciones.
- Comparar la volatilidad de dos series inventadas para practicar el concepto sin usar cotizaciones reales.

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| Tu objetivo encaja con estos ejemplos: Repetir un ejercicio de falsos positivos con un conjunto ficticio de simulaciones.; Comparar la volatilidad de dos series inventadas para practicar el concepto sin usar cotizaciones reales. | buscas una aplicación lista y no quieres preparar un proyecto de código |

**Limitaciones:** Revisar la versión, la licencia y los requisitos del README. La revisión es documental y no acredita una instalación ejecutada. Material de aprendizaje. Las cifras cambian con los datos y supuestos. La prueba propuesta trabaja con datos inventados y no acredita resultados de inversión.

## Stack y modelos

- **Stack:** Python, pyproject.toml
- **Etiquetas:** `estadística` `simulación` `educación financiera` `python` `MCP`
- **Modo de instalación sugerido:** 📖 **Referencia** — léelo o clónalo; no lo instales de entrada

## Enlaces

- 🐙 GitHub: [51bodila/quant-trading-math](https://github.com/51bodila/quant-trading-math)
- 🌐 Web: <https://quant-trading-math.fullist.dev>

## Fuentes y alcance de revisión

Acceso revisado el 2026-12-21. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/51bodila/quant-trading-math/blob/19e52378e8ac499bd833d51c35bb6efbadf4315c/README.md)
- [Fuente 2](https://github.com/51bodila/quant-trading-math/blob/19e52378e8ac499bd833d51c35bb6efbadf4315c/pyproject.toml)
- [Fuente 3](https://github.com/51bodila/quant-trading-math/blob/19e52378e8ac499bd833d51c35bb6efbadf4315c/qtmath/mcp_server.py)
- [Fuente 4](https://github.com/51bodila/quant-trading-math/actions/runs/48605191913)
- [Fuente 5](https://github.com/51bodila/quant-trading-math/security/advisories)
- [Fuente 6](https://github.com/51bodila/quant-trading-math/blob/main/README.md)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
