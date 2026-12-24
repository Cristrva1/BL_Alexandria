[🏠 Inicio](../README.md) › [🧬 Operar, evaluar y medir modelos de IA](../categorias/23-operacion-evaluacion-modelos.md) › Observabilidad, evaluación y guardrails

# 🖥️ NVIDIA AutoFA

> Examina ejecuciones de agentes que ya terminaron y organiza el informe para distinguir fallos del modelo, de la prueba y del sistema que lo coordina.

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 1k | Apache-2.0 | Python | 2026-12-24 |

**Ejecución** 🔀 híbrido · **Rol** 🖥️ app · **Setup** 🟡 medio

**Nivel:** 2 Intermedio — preparación media

**Puntuación de calidad** 49/100 · métricas del 2026-12-24 · [cómo se calcula](../calidad.md)

## ¿Qué es?

Una herramienta experimental de NVIDIA para revisar resultados de evaluaciones ya realizadas con agentes de IA.

## ¿Qué hace?

Agrupa fallos en un informe navegable y, si los datos tienen los campos necesarios, compara métricas como turnos y tokens.

## ¿Cómo lo hace?

Lee ejecuciones compatibles y prepara estadísticas sobre las trazas. El análisis avanzado puede llamar a un modelo para sugerir patrones y mostrar los ejemplos que los sustentan.

## ¿Con qué otros repos se combina?

| Repo | Para qué juntarlos | Orden de instalación y cuidados |
|---|---|---|
| [Claude Code](claude-code.md) | NVIDIA publica una skill para guiar la configuración y el análisis desde Claude Code. | — |
| [Codex CLI](codex.md) | NVIDIA documenta una skill para controlar el análisis desde Codex. | — |
| [langfuse](langfuse.md) | Observa el comportamiento habitual en Langfuse y usa una evaluación separada compatible con AutoFA para estudiar fallos con más detalle. | — |

Estado en GitHub: activo · último push 2026-12-21 · última versión publicada v0.1.0 (2026-11-26) · licencia declarada NOASSERTION (consultado el 2026-12-24).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-12-24); no se instaló ni ejecutó. Fuentes: [1](https://github.com/NVIDIA/AutoFA/blob/main/README.md) · [2](https://github.com/NVIDIA/AutoFA/blob/d16baf19fcf0bb718f5292efa8093160bb89ba6a/README.md) · [3](https://github.com/NVIDIA/AutoFA/blob/d16baf19fcf0bb718f5292efa8093160bb89ba6a/LICENSE) · [4](https://github.com/NVIDIA/AutoFA/blob/d16baf19fcf0bb718f5292efa8093160bb89ba6a/pyproject.toml) · [5](https://github.com/NVIDIA/AutoFA/blob/d16baf19fcf0bb718f5292efa8093160bb89ba6a/docs/agent-setup.md) · [6](https://github.com/NVIDIA/AutoFA/blob/d16baf19fcf0bb718f5292efa8093160bb89ba6a/docs/efficiency.md) · [7](https://github.com/NVIDIA/AutoFA/blob/d16baf19fcf0bb718f5292efa8093160bb89ba6a/docs/llm-endpoints.md) · [8](https://github.com/NVIDIA/AutoFA/blob/d16baf19fcf0bb718f5292efa8093160bb89ba6a/SECURITY.md) · [9](https://github.com/NVIDIA/AutoFA/blob/d16baf19fcf0bb718f5292efa8093160bb89ba6a/eval_data/README.md#example-reports) · [10](https://github.com/NVIDIA/AutoFA/actions/runs/50873925909) · [11](https://github.com/NVIDIA/AutoFA/actions/runs/50873925878)</sub>

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | API de IA opcional. Ver el informe ya generado y calcular métricas locales no requiere una clave de IA. El análisis con modelo depende de la configuración y del proveedor. |
| Claude Code | Integración documentada por el proyecto |
| Codex | Integración documentada por el proyecto |
| Antigravity | Integración no documentada |
| Modelos locales | Modelos locales documentados. El informe HTML y las estadísticas no necesitan un modelo. Para análisis con modelos, NVIDIA documenta servidores compatibles con la API de OpenAI, incluidos vLLM y SGLang locales. |
| Coste | Sin pago a un modelo en la ruta básica. El informe público y el cálculo local de métricas se pueden usar sin contratar un servicio. El análisis con modelos hospedados puede consumir cuota o saldo. |
| Equipo | Equipo normal; revisar dependencias. Un navegador basta para la demostración. Para generar métricas usa Python 3.12, uv y memoria suficiente para leer tu evaluación local. El modelo local opcional tiene su propio requisito de equipo. |

NVIDIA documenta habilidades para Claude Code y Codex. El acceso del modelo usado en los análisis se configura por separado. Para Antigravity no se confirmó una integración.

## Cómo empezar

Requiere preparación técnica. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- Un entorno de instalación o servidor y las dependencias indicadas por el README.

1. Para la primera prueba, abre el tutorial de ejemplos de NVIDIA y descarga uno de los informes HTML ya generados. Ábrelo en el navegador de un entorno de prueba sin datos de trabajo ni credenciales. Localiza una categoría de fallo y mira un ejemplo asociado.
2. Para generar un informe propio, descarga o extrae el código de la revisión d16baf19fcf0 enlazada en Fuentes. En la raíz del proyecto, usa Python 3.12 y uv. Ejecuta el comando de instalación que indica la guía de NVIDIA. Instala solo las dependencias necesarias para leer el formato que vas a usar.
3. Prepara una sola evaluación local compatible de Harbor o NeMo Gym con datos ficticios y resultados correctos e incorrectos. Abre el selector con uv run --no-sync autofa. En Analysis settings activa Efficiency metrics y desactiva Failure discovery y las comprobaciones opcionales para probar solo las métricas.
4. Con suficientes casos en cada grupo, abre el informe efficiency.html que indica la consola. Comprueba los recuentos y una métrica, por ejemplo, el número de turnos. Si hay pocos casos o faltan datos, utiliza el mensaje del programa para elegir otra evaluación.

**Entrada documentada (consulta la sintaxis original):**

```
uv sync --python 3.12 --inexact
```

Comando de entrada seleccionado y presente en la fuente revisada; consulta la instalación completa y sus requisitos. No se ha ejecutado este proyecto.

[Instrucciones originales de instalación](https://github.com/NVIDIA/AutoFA/blob/main/README.md)

[Abrir la web o descarga indicada por el autor](https://github.com/NVIDIA/AutoFA/blob/d16baf19fcf0bb718f5292efa8093160bb89ba6a/eval_data/README.md#example-reports)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar NVIDIA AutoFA para mi objetivo y necesito pasos guiados. Lee https://github.com/NVIDIA/AutoFA/blob/main/README.md. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Descarga el informe de Inkling-Small del tutorial oficial y ábrelo sin iniciar un agente..

**Qué comprobar:** Se ve un resumen de fallos y puedes abrir el detalle de un caso asociado a una categoría..

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Abrir un informe de demostración para ver si una respuesta aparentemente válida quedó rechazada por el evaluador.
- Comparar el número de turnos de los aciertos y errores en una evaluación ficticia ya guardada en el equipo.

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| Tu objetivo encaja con estos ejemplos: Abrir un informe de demostración para ver si una respuesta aparentemente válida quedó rechazada por el evaluador.; Comparar el número de turnos de los aciertos y errores en una evaluación ficticia ya guardada en el equipo. | necesitas una instalación sin cuentas ni dependencias adicionales |

**Limitaciones:** Revisar la versión, la licencia y los requisitos del README. La revisión es documental y no acredita una instalación ejecutada. Es una vista previa de investigación. Usa trazas de ejemplo o anonimizadas, confirma cualquier conclusión mirando la evidencia y comprueba consumo y destino antes de activar un modelo. Los hallazgos del informe de muestra son del proveedor.

## Stack y modelos

- **Stack:** Python, pyproject.toml
- **Etiquetas:** `evaluación` `trazas` `informes HTML` `diagnóstico de fallos`
- **Modo de instalación sugerido:** 📖 **Referencia** — léelo o clónalo; no lo instales de entrada

## Enlaces

- 🐙 GitHub: [NVIDIA/AutoFA](https://github.com/NVIDIA/AutoFA)

## Fuentes y alcance de revisión

Acceso revisado el 2026-12-24. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/NVIDIA/AutoFA/blob/main/README.md)
- [Fuente 2](https://github.com/NVIDIA/AutoFA/blob/d16baf19fcf0bb718f5292efa8093160bb89ba6a/README.md)
- [Fuente 3](https://github.com/NVIDIA/AutoFA/blob/d16baf19fcf0bb718f5292efa8093160bb89ba6a/LICENSE)
- [Fuente 4](https://github.com/NVIDIA/AutoFA/blob/d16baf19fcf0bb718f5292efa8093160bb89ba6a/pyproject.toml)
- [Fuente 5](https://github.com/NVIDIA/AutoFA/blob/d16baf19fcf0bb718f5292efa8093160bb89ba6a/docs/agent-setup.md)
- [Fuente 6](https://github.com/NVIDIA/AutoFA/blob/d16baf19fcf0bb718f5292efa8093160bb89ba6a/docs/efficiency.md)
- [Fuente 7](https://github.com/NVIDIA/AutoFA/blob/d16baf19fcf0bb718f5292efa8093160bb89ba6a/docs/llm-endpoints.md)
- [Fuente 8](https://github.com/NVIDIA/AutoFA/blob/d16baf19fcf0bb718f5292efa8093160bb89ba6a/SECURITY.md)
- [Fuente 9](https://github.com/NVIDIA/AutoFA/blob/d16baf19fcf0bb718f5292efa8093160bb89ba6a/eval_data/README.md#example-reports)
- [Fuente 10](https://github.com/NVIDIA/AutoFA/actions/runs/50873925909)
- [Fuente 11](https://github.com/NVIDIA/AutoFA/actions/runs/50873925878)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
