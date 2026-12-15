[🏠 Inicio](../README.md) › [🧬 Operar, evaluar y medir modelos de IA](../categorias/23-operacion-evaluacion-modelos.md) › Ahorro de contexto y tokens

# 📚 HarnessMinusMinus

> Prueba cómo un agente puede reutilizar una decisión de herramienta si se cumple una condición del paso anterior, con un ejemplo local reproducible.

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 115 | Apache-2.0 | Python | 2026-12-12 |

**Ejecución** 🔀 híbrido · **Rol** 📚 librería/SDK · **Setup** 🟡 medio

**Nivel:** 2 Intermedio — preparación media; requiere programar con él

**Puntuación de calidad** 42/100 · métricas del 2026-12-12 · [cómo se calcula](../calidad.md)

## ¿Qué es?

Código de investigación para reutilizar decisiones dentro del entorno que coordina un agente de IA.

## ¿Qué hace?

Prueba si una acción que ya estaba prevista puede reutilizarse al recibir un resultado compatible de una herramienta.

## ¿Cómo lo hace?

Representa decisiones y dependencias en un grafo. Comprueba los resultados observados y registra qué acción reutilizó antes de devolver el control.

## ¿Con qué otros repos se combina?

| Repo | Para qué juntarlos | Orden de instalación y cuidados |
|---|---|---|
| [Codex CLI](codex.md) | Consulta el adaptador de evaluación para comparar su separación entre la herramienta y el modelo. | — |
| [DeepSeek Harness (DSH)](deepseek-harness.md) | Usa su integración de referencia para entender el registro de acciones y resultados. | — |
| [rtk](rtk.md) | Compara con el ahorro que se obtiene al acortar la salida de herramientas dentro de otro flujo. | — |

Estado en GitHub: activo · último push 2026-12-10 · licencia declarada Apache-2.0 (consultado el 2026-12-12).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-12-12); no se instaló ni ejecutó. Fuentes: [1](https://github.com/microsoft/HarnessMinusMinus/blob/main/README.md) · [2](https://github.com/microsoft/HarnessMinusMinus/blob/03724aae4c43e4452563794a904081797e5336fb/README.md#quick-start) · [3](https://github.com/microsoft/HarnessMinusMinus/blob/03724aae4c43e4452563794a904081797e5336fb/examples/guarded_reuse.mjs) · [4](https://github.com/microsoft/HarnessMinusMinus/blob/03724aae4c43e4452563794a904081797e5336fb/pyproject.toml) · [5](https://github.com/microsoft/HarnessMinusMinus/tree/03724aae4c43e4452563794a904081797e5336fb/integrations/codex_harness) · [6](https://github.com/microsoft/HarnessMinusMinus/actions/runs/48674011824) · [7](https://github.com/microsoft/HarnessMinusMinus/security/advisories)</sub>

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | API de IA opcional. El ejemplo local usa datos sintéticos sin una clave. Los experimentos con un proveedor real pueden requerir credenciales. |
| Claude Code | Integración no documentada |
| Codex | Integración documentada por el proyecto |
| Antigravity | Integración no documentada |
| Modelos locales | La función básica no necesita un modelo. El ejemplo de reutilización usa datos sintéticos y prescinde de un modelo. Para evaluar un agente real, comprueba por separado la compatibilidad de su proveedor y la ubicación del modelo. |
| Coste | El coste depende del proveedor o la ruta. Apache-2.0. La demo local está disponible sin compra. Las evaluaciones con un proveedor pueden consumir créditos. |
| Equipo | Equipo normal; revisar dependencias. Node.js 22 o posterior en un equipo normal para la primera prueba. Otras rutas requieren Python o un proveedor según la documentación. |

El proyecto documenta un adaptador para el CLI de Codex. Esto acredita una integración de investigación. Verifica la cuenta y sus límites antes de probar con un modelo real. Claude Code y Antigravity quedan por confirmar.

## Cómo empezar

Pieza para un proyecto de código. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- Un entorno de desarrollo compatible con el lenguaje y los requisitos del README.

1. Abre el repositorio oficial y descarga una copia del código correspondiente al commit enlazado en las fuentes. Instala Node.js 22 o posterior.
2. Abre una terminal en la raíz de esa copia y ejecuta el ejemplo JavaScript indicado. Usa un entorno de pruebas sin datos de trabajo.
3. Lee el JSON que imprime. Cuenta las tres sustituciones certificadas y busca la devolución del control al agotarse el plan.
4. Si después quieres evaluar una integración real, sigue sus instrucciones específicas y registra los costes y el porcentaje de tareas correctas de tu propia muestra.

**Entrada documentada (consulta la sintaxis original):**

```
node examples/guarded_reuse.mjs
```

Comando de entrada seleccionado y presente en la fuente revisada; consulta la instalación completa y sus requisitos. No se ha ejecutado este proyecto.

[Instrucciones originales de instalación](https://github.com/microsoft/HarnessMinusMinus/blob/03724aae4c43e4452563794a904081797e5336fb/README.md#quick-start)

[Abrir la web o descarga indicada por el autor](https://github.com/microsoft/HarnessMinusMinus/blob/03724aae4c43e4452563794a904081797e5336fb/README.md#quick-start)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar HarnessMinusMinus para mi objetivo y necesito pasos guiados. Lee https://github.com/microsoft/HarnessMinusMinus/blob/03724aae4c43e4452563794a904081797e5336fb/README.md#quick-start. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Ejecuta el ejemplo JavaScript local con Node.js 22 o posterior..

**Qué comprobar:** El JSON muestra tres sustituciones certificadas y una devolución de control después de la última acción..

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Observar tres acciones que el controlador reutiliza cuando los resultados sintéticos cumplen sus condiciones.
- Leer las pruebas de contrato para identificar cómo se devuelve el control ante resultados que no permiten continuar.

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| Tu objetivo encaja con estos ejemplos: Observar tres acciones que el controlador reutiliza cuando los resultados sintéticos cumplen sus condiciones.; Leer las pruebas de contrato para identificar cómo se devuelve el control ante resultados que no permiten continuar. | buscas una aplicación lista y no quieres preparar un proyecto de código |

**Limitaciones:** Revisar la versión, la licencia y los requisitos del README. La revisión es documental y no acredita una instalación ejecutada. El ejercicio usa herramientas y resultados simulados. Las cifras de ahorro publicadas por sus autores dependen de sus pruebas y quedan sin verificación independiente.

## Stack y modelos

- **Stack:** Python, package.json, pyproject.toml
- **Etiquetas:** `uso de herramientas` `tokens` `ejemplo sintético`
- **Modo de instalación sugerido:** 📖 **Referencia** — léelo o clónalo; no lo instales de entrada

## Enlaces

- 🐙 GitHub: [microsoft/HarnessMinusMinus](https://github.com/microsoft/HarnessMinusMinus)

## Fuentes y alcance de revisión

Acceso revisado el 2026-12-14. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/microsoft/HarnessMinusMinus/blob/main/README.md)
- [Fuente 2](https://github.com/microsoft/HarnessMinusMinus/blob/03724aae4c43e4452563794a904081797e5336fb/README.md#quick-start)
- [Fuente 3](https://github.com/microsoft/HarnessMinusMinus/blob/03724aae4c43e4452563794a904081797e5336fb/examples/guarded_reuse.mjs)
- [Fuente 4](https://github.com/microsoft/HarnessMinusMinus/blob/03724aae4c43e4452563794a904081797e5336fb/pyproject.toml)
- [Fuente 5](https://github.com/microsoft/HarnessMinusMinus/tree/03724aae4c43e4452563794a904081797e5336fb/integrations/codex_harness)
- [Fuente 6](https://github.com/microsoft/HarnessMinusMinus/actions/runs/48674011824)
- [Fuente 7](https://github.com/microsoft/HarnessMinusMinus/security/advisories)
- [Fuente 8](https://github.com/microsoft/HarnessMinusMinus/blob/main/examples/guarded_reuse.mjs)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
