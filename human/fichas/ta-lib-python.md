[🏠 Inicio](../README.md) › [📈 Investigar finanzas y mercados](../categorias/14-investigar-finanzas-y-mercados.md) › Modelos y backtesting cuantitativo

# 📚 TA-Lib para Python

> Calcula indicadores como medias móviles y RSI a partir de series numéricas, para análisis y ejercicios financieros en Python.

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 12.5k | BSD-2-Clause | Cython | 2026-12-11 |

**Ejecución** 🏠 local · **Rol** 📚 librería/SDK · **Setup** 🟡 medio

**Nivel:** 2 Intermedio — preparación media; requiere programar con él

**Puntuación de calidad** 61/100 · métricas del 2026-12-11 · [cómo se calcula](../calidad.md)

## ¿Qué es?

Una librería de Python que expone las funciones de análisis técnico de TA-Lib.

## ¿Qué hace?

Transforma una serie de valores en indicadores y conserva su alineación con las observaciones de entrada.

## ¿Cómo lo hace?

La interfaz en Cython pasa los vectores numéricos a la biblioteca de C y deja como valores ausentes los primeros periodos sin información suficiente.

## ¿Con qué otros repos se combina?

| Repo | Para qué juntarlos | Orden de instalación y cuidados |
|---|---|---|
| [pandas](pandas.md) | Prepara fechas y precios ficticios antes de calcular indicadores. | — |
| [vectorbt](vectorbt.md) | Usa los indicadores ya calculados en una comparación de reglas simuladas. | — |
| [Backtesting.py](backtesting-py.md) | Evalúa una sola regla sobre una serie de ejemplo que ya incluye el indicador. | — |

Estado en GitHub: activo · último push 2026-12-05 · última versión publicada v0.8.4 (2026-12-05) · licencia declarada BSD-2-Clause (consultado el 2026-12-11).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-12-11); no se instaló ni ejecutó. Fuentes: [1](https://ta-lib.github.io/ta-lib-python/install.html) · [2](https://ta-lib.github.io/ta-lib-python/) · [3](https://pypi.org/project/TA-Lib/0.8.4/) · [4](https://github.com/TA-Lib/ta-lib-python/blob/v0.8.4/pyproject.toml) · [5](https://github.com/TA-Lib/ta-lib-python/actions/runs/48089857065) · [6](https://github.com/TA-Lib/ta-lib-python/security/advisories)</sub>

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | Sin clave propia de API de IA en la ruta básica. La primera prueba prescinde de claves de API de IA. |
| Claude Code | Integración no documentada |
| Codex | Integración no documentada |
| Antigravity | Integración no documentada |
| Modelos locales | La función básica no necesita un modelo. El ejercicio básico funciona sin cargar un modelo de IA. |
| Coste | Sin pago a un modelo en la ruta básica. La librería BSD-2-Clause y los datos ficticios permiten una prueba sin compra. |
| Equipo | Equipo normal; revisar dependencias. Python y NumPy en un equipo normal. El soporte de paquetes binarios depende de sistema, arquitectura y versión de Python. |

Claude Code, Codex y Antigravity pueden ayudar a preparar la prueba. La herramienta corre con su propio entorno.

## Cómo empezar

Pieza para un proyecto de código. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- Un entorno de desarrollo compatible con el lenguaje y los requisitos del README.

1. Prepara un entorno virtual de Python para datos ficticios y abre la guía oficial de instalación.
2. Instala TA-Lib desde PyPI. Si hay un paquete binario para tu combinación, ya incluye la librería de C.
3. Abre el ejemplo de media móvil simple. Usa cinco números de punto flotante con valores del 1 al 5 y establece un periodo de tres.
4. Confirma que los primeros dos resultados carecen de valor y que los siguientes son 2, 3 y 4.

**Entrada documentada (consulta la sintaxis original):**

```
pip install TA-Lib
```

Comando de entrada seleccionado y presente en la fuente revisada; consulta la instalación completa y sus requisitos. No se ha ejecutado este proyecto.

[Instrucciones originales de instalación](https://ta-lib.github.io/ta-lib-python/install.html)

[Abrir la web o descarga indicada por el autor](https://ta-lib.github.io/ta-lib-python/install.html)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar TA-Lib para Python para mi objetivo y necesito pasos guiados. Lee https://ta-lib.github.io/ta-lib-python/install.html. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Aplica una media de tres observaciones a la serie inventada del 1 al 5..

**Qué comprobar:** Obtienes dos valores ausentes y luego 2, 3 y 4..

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Comprobar a mano una media móvil antes de usarla en un cuaderno.
- Comparar qué sucede con el periodo sin datos al cambiar el tamaño de la ventana.

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| Tu objetivo encaja con estos ejemplos: Comprobar a mano una media móvil antes de usarla en un cuaderno.; Comparar qué sucede con el periodo sin datos al cambiar el tamaño de la ventana. | buscas una aplicación lista y no quieres preparar un proyecto de código |

**Limitaciones:** Revisar la versión, la licencia y los requisitos del README. La revisión es documental y no acredita una instalación ejecutada. Los periodos iniciales dependen del indicador. Usa el resultado como cálculo descriptivo sobre esos datos.

## Stack y modelos

- **Stack:** Cython, Dockerfile, Makefile, pyproject.toml, requirements.txt, setup.py
- **Etiquetas:** `indicadores` `python` `series temporales`
- **Modo de instalación sugerido:** 📖 **Referencia** — léelo o clónalo; no lo instales de entrada

## Enlaces

- 🐙 GitHub: [TA-Lib/ta-lib-python](https://github.com/TA-Lib/ta-lib-python)
- 🌐 Web: <http://ta-lib.github.io/ta-lib-python>

## Fuentes y alcance de revisión

Acceso revisado el 2026-12-11. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/TA-Lib/ta-lib-python/blob/master/README.md)
- [Fuente 2](https://ta-lib.github.io/ta-lib-python/install.html)
- [Fuente 3](https://ta-lib.github.io/ta-lib-python/)
- [Fuente 4](https://pypi.org/project/TA-Lib/0.8.4/)
- [Fuente 5](https://github.com/TA-Lib/ta-lib-python/blob/v0.8.4/pyproject.toml)
- [Fuente 6](https://github.com/TA-Lib/ta-lib-python/actions/runs/48089857065)
- [Fuente 7](https://github.com/TA-Lib/ta-lib-python/security/advisories)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
