[🏠 Inicio](../README.md) › [📈 Investigar finanzas y mercados](../categorias/14-investigar-finanzas-y-mercados.md) › Modelos y backtesting cuantitativo

# 📚 QuantStats

> Convierte una serie de rendimientos en un informe con gráficos de rentabilidad acumulada, caídas y comparación con una referencia.

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 8k | Apache-2.0 | Python | 2026-12-11 |

**Ejecución** 🏠 local · **Rol** 📚 librería/SDK · **Setup** 🟡 medio

**Nivel:** 2 Intermedio — preparación media; requiere programar con él

**Puntuación de calidad** 50/100 · métricas del 2026-12-11 · [cómo se calcula](../calidad.md)

## ¿Qué es?

Una biblioteca Python para resumir el comportamiento de una cartera o de una simulación.

## ¿Qué hace?

Calcula pérdidas desde un máximo previo y otras métricas. Genera un informe que puedes abrir en un navegador.

## ¿Cómo lo hace?

Alínea las series por fechas, agrega los rendimientos según cada métrica y representa la evolución y las caídas con gráficos.

## ¿Con qué otros repos se combina?

| Repo | Para qué juntarlos | Orden de instalación y cuidados |
|---|---|---|
| [pandas](pandas.md) | Prepara las series de rendimientos y alinea sus fechas. | — |
| [vectorbt](vectorbt.md) | Produce rendimientos simulados para el informe. | — |
| [Backtesting.py](backtesting-py.md) | Exporta el resultado de una estrategia sencilla para inspeccionar sus caídas. | — |

Estado en GitHub: activo · último push 2026-11-02 · última versión publicada v0.0.86 (2026-09-27) · licencia declarada Apache-2.0 (consultado el 2026-12-11).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-12-11); no se instaló ni ejecutó. Fuentes: [1](https://github.com/ranaroussi/quantstats/tree/v0.0.86) · [2](https://pypi.org/project/quantstats/0.0.86/) · [3](https://github.com/ranaroussi/quantstats/blob/v0.0.86/pyproject.toml) · [4](https://github.com/ranaroussi/quantstats/releases/tag/v0.0.86) · [5](https://github.com/ranaroussi/quantstats/security/advisories)</sub>

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | Sin clave propia de API de IA en la ruta básica. La primera prueba prescinde de claves de API de IA. |
| Claude Code | Integración no documentada |
| Codex | Integración no documentada |
| Antigravity | Integración no documentada |
| Modelos locales | La función básica no necesita un modelo. El ejercicio básico funciona sin cargar un modelo de IA. |
| Coste | Sin pago a un modelo en la ruta básica. Biblioteca Apache-2.0. Usa series que construyas tú para que la prueba no dependa de un proveedor de datos. |
| Equipo | Equipo normal; revisar dependencias. Python 3.10 o posterior y sus dependencias en un equipo normal. Los ejercicios pequeños caben en un portátil. |

Claude Code, Codex y Antigravity pueden ayudar a preparar la prueba. La herramienta corre con su propio entorno.

## Cómo empezar

Pieza para un proyecto de código. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- Un entorno de desarrollo compatible con el lenguaje y los requisitos del README.

1. Crea un entorno virtual con Python 3.10 o posterior y usa el comando de instalación del README.
2. En un cuaderno de ejemplo construye dos series pandas con varios meses de fechas hábiles y rendimientos decimales ficticios. Incluye una caída en una de ellas.
3. Adapta el ejemplo de informe HTML usando las dos series como entradas y el parámetro de salida para guardar el informe local.
4. Abre el archivo y busca el tramo de caída en el gráfico de drawdown. Revisa que ambas series usen el mismo calendario.

**Entrada documentada (consulta la sintaxis original):**

```
pip install quantstats --upgrade --no-cache-dir
```

Comando de entrada seleccionado y presente en la fuente revisada; consulta la instalación completa y sus requisitos. No se ha ejecutado este proyecto.

[Instrucciones originales de instalación](https://github.com/ranaroussi/quantstats/tree/v0.0.86)

[Abrir la web o descarga indicada por el autor](https://github.com/ranaroussi/quantstats/tree/v0.0.86)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar QuantStats para mi objetivo y necesito pasos guiados. Lee https://github.com/ranaroussi/quantstats/tree/v0.0.86. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Genera el informe HTML con dos series ficticias e introduce una caída visible en una de ellas..

**Qué comprobar:** El archivo abre y muestra la caída en el gráfico de drawdown..

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Convertir la salida de un backtest de juguete en un informe que se pueda revisar en otra computadora.
- Comparar dos series ficticias de igual duración con perfiles de caídas distintos.

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| Tu objetivo encaja con estos ejemplos: Convertir la salida de un backtest de juguete en un informe que se pueda revisar en otra computadora.; Comparar dos series ficticias de igual duración con perfiles de caídas distintos. | buscas una aplicación lista y no quieres preparar un proyecto de código |

**Limitaciones:** Revisar la versión, la licencia y los requisitos del README. La revisión es documental y no acredita una instalación ejecutada. La escala decimal, la frecuencia y la alineación de fechas cambian el resultado. Las métricas resumen datos pasados o simulados.

## Stack y modelos

- **Stack:** Python, pyproject.toml, requirements.txt
- **Etiquetas:** `rendimientos` `informes` `python`
- **Modo de instalación sugerido:** 📖 **Referencia** — léelo o clónalo; no lo instales de entrada

## Enlaces

- 🐙 GitHub: [ranaroussi/quantstats](https://github.com/ranaroussi/quantstats)

## Fuentes y alcance de revisión

Acceso revisado el 2026-12-11. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/ranaroussi/quantstats/blob/main/README.md)
- [Fuente 2](https://github.com/ranaroussi/quantstats/tree/v0.0.86)
- [Fuente 3](https://pypi.org/project/quantstats/0.0.86/)
- [Fuente 4](https://github.com/ranaroussi/quantstats/blob/v0.0.86/pyproject.toml)
- [Fuente 5](https://github.com/ranaroussi/quantstats/releases/tag/v0.0.86)
- [Fuente 6](https://github.com/ranaroussi/quantstats/security/advisories)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
