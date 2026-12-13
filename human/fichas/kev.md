[🏠 Inicio](../README.md) › [🧑‍💻 Modelos abiertos y entrenamiento](../categorias/24-modelos-entrenamiento.md) › Modelos abiertos y fundacionales

# 🧩 Kev

> Clasifica textos o responde preguntas de opción múltiple sobre un documento con probabilidades por opción y modelos que puedes ejecutar en tu equipo.

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 10.7k | Apache-2.0 | Python | 2026-12-13 |

**Ejecución** 🏠 local · **Rol** 🧩 motor/runtime · **Setup** 🔴 pesado

**Nivel:** 3 Avanzado — preparación pesada; necesita GPU

**Puntuación de calidad** 60/100 · métricas del 2026-12-13 · [cómo se calcula](../calidad.md)

## ¿Qué es?

Una familia de modelos de decisión con pesos publicados y un servidor para integrarlos en aplicaciones.

## ¿Qué hace?

Recibe texto y preguntas con respuestas posibles, y devuelve probabilidades para esas opciones.

## ¿Cómo lo hace?

Lee el texto de entrada y las opciones y aplica una capa de decisión al modelo base. La aplicación conserva el control sobre cómo usa los resultados.

## ¿Con qué otros repos se combina?

| Repo | Para qué juntarlos | Orden de instalación y cuidados |
|---|---|---|
| [scikit-learn](scikit-learn.md) | Compara la clasificación con un modelo de referencia sencillo y la misma muestra de textos. | — |
| [pandas](pandas.md) | Prepara textos ficticios y registra la opción esperada junto a la probabilidad de cada opción. | — |
| [promptfoo](promptfoo.md) | Diseña pruebas repetibles para comparar la decisión esperada con el resultado que devuelve tu integración. | — |

Estado en GitHub: activo · último push 2026-12-13 · última versión publicada kev-1.0 (2026-10-01) · licencia declarada Apache-2.0 (consultado el 2026-12-13).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-12-13); no se instaló ni ejecutó. Fuentes: [1](https://github.com/jaredpalmer/kev/blob/main/README.md) · [2](https://github.com/jaredpalmer/kev/blob/kev-1.0/docs/model-cards/kev-0.8b.md) · [3](https://github.com/jaredpalmer/kev/blob/kev-1.0/pyproject.toml) · [4](https://github.com/jaredpalmer/kev/releases/tag/kev-1.0) · [5](https://huggingface.co/spaces/jaredpalmer/kev) · [6](https://github.com/jaredpalmer/kev/actions/runs/49109756615) · [7](https://github.com/jaredpalmer/kev/security/advisories)</sub>

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | Sin clave propia de API de IA en la ruta básica. El proceso local expone su propia interfaz y no requiere una clave de API de IA para inferencia. |
| Claude Code | Integración no documentada |
| Codex | Integración no documentada |
| Antigravity | Integración no documentada |
| Modelos locales | Modelos locales documentados. La tarjeta de Kev-0.8B describe inferencia con CUDA o MLX. La primera ejecución descarga el modelo y su adaptador. |
| Coste | Sin pago a un modelo en la ruta básica. Código Apache-2.0 y pesos publicados. El proyecto ofrece una demostración pública. La instalación local usa los recursos de tu equipo. |
| Equipo | Memoria y GPU según el modelo. La demo requiere navegador. La ruta documentada de Kev-0.8B contempla Apple Silicon o una GPU CUDA de 4 GB compatible. Comprueba disco y memoria antes de descargar. |

Claude Code, Codex y Antigravity pueden ayudar a preparar una aplicación. El proyecto documenta su propia API de decisiones y su propio servidor.

## Cómo empezar

Requiere preparación técnica. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- Entorno compatible, pesos y licencias del modelo, y recursos de CPU, RAM o GPU suficientes para la variante elegida.

1. Empieza en la demostración que enlaza el proyecto. Usa un mensaje ficticio, como «Necesito recuperar mi contraseña», y opciones como soporte y facturación.
2. Comprueba que la salida asigna una probabilidad a cada opción. Repite con un mensaje ambiguo y revisa cómo se distribuyen las probabilidades.
3. Para probarlo en tu equipo descarga el código del repositorio oficial y sigue el apartado de instalación desde código fuente. Usa Python 3.12 o 3.13 con uv y el modelo 0.8B documentado para una primera prueba.
4. Desde la raíz, inicia el servidor con el comando de la tarjeta y prueba la misma pregunta con el ejemplo del proyecto. Comprueba el modelo y las etiquetas antes de integrar datos reales.

Comando de entrada seleccionado y presente en la fuente revisada; consulta la instalación completa y sus requisitos. No se ha ejecutado este proyecto.

[Instrucciones originales de instalación](https://github.com/jaredpalmer/kev/blob/kev-1.0/docs/model-cards/kev-0.8b.md)

[Abrir la web o descarga indicada por el autor](https://github.com/jaredpalmer/kev/blob/kev-1.0/docs/model-cards/kev-0.8b.md)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar Kev para mi objetivo y necesito pasos guiados. Lee https://github.com/jaredpalmer/kev/blob/kev-1.0/docs/model-cards/kev-0.8b.md. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Abre la demo del proyecto y plantea una clasificación simple con dos opciones sobre un mensaje ficticio..

**Qué comprobar:** La salida muestra las probabilidades de las opciones para que puedas compararlas..

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Clasificar una consulta ficticia de soporte entre acceso y facturación.
- Probar si un texto inventado responde a una pregunta de opción múltiple y qué probabilidad devuelve para cada opción.

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| Tu objetivo encaja con estos ejemplos: Clasificar una consulta ficticia de soporte entre acceso y facturación.; Probar si un texto inventado responde a una pregunta de opción múltiple y qué probabilidad devuelve para cada opción. | no tienes el hardware o no aceptas la licencia de los pesos |

**Limitaciones:** Revisar la versión, la licencia y los requisitos del README. La revisión es documental y no acredita una instalación ejecutada. El paquete de nombre kev en PyPI pertenece a otro proyecto. Usa la distribución oficial y valida el rendimiento en casos propios antes de decidir automáticamente.

## Stack y modelos

- **Stack:** Python, pyproject.toml
- **Etiquetas:** `clasificación de texto` `probabilidades` `modelos locales`
- **Modo de instalación sugerido:** ⏳ **Diferir** — pesado: solo si llega a finalista

## Enlaces

- 🐙 GitHub: [jaredpalmer/kev](https://github.com/jaredpalmer/kev)

## Fuentes y alcance de revisión

Acceso revisado el 2026-12-13. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/jaredpalmer/kev/blob/main/README.md)
- [Fuente 2](https://github.com/jaredpalmer/kev/blob/kev-1.0/docs/model-cards/kev-0.8b.md)
- [Fuente 3](https://github.com/jaredpalmer/kev/blob/kev-1.0/pyproject.toml)
- [Fuente 4](https://github.com/jaredpalmer/kev/releases/tag/kev-1.0)
- [Fuente 5](https://huggingface.co/spaces/jaredpalmer/kev)
- [Fuente 6](https://github.com/jaredpalmer/kev/actions/runs/49109756615)
- [Fuente 7](https://github.com/jaredpalmer/kev/security/advisories)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
