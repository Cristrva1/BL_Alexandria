[🏠 Inicio](../README.md) › [🧑‍💻 Entender código y comprobar su calidad](../categorias/07-inteligencia-de-c-digo-datos-entrenamiento.md) › Entender y empaquetar código para agentes

# 📚 Spanner Code Graph

> Crea un grafo de funciones y referencias del código que varios agentes pueden consultar. Tiene una ruta de pruebas local con Spanner Omni.

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 1.9k | MIT | TypeScript | 2026-12-22 |

**Ejecución** 🏠 local · **Rol** 📚 librería/SDK · **Setup** 🔴 pesado · **MCP** 🔌 sí

**Nivel:** 3 Avanzado — preparación pesada; requiere programar con él

**Puntuación de calidad** 50/100 · métricas del 2026-12-22 · [cómo se calcula](../calidad.md)

## ¿Qué es?

Herramienta para indexar repositorios de código y consultar la relación entre sus símbolos.

## ¿Qué hace?

Permite explorar funciones, archivos y referencias con un panel o desde asistentes con MCP.

## ¿Cómo lo hace?

Extrae símbolos y relaciones, escribe el grafo a una base Spanner y permite consultarlo sin volver a recorrer todo el repositorio.

## ¿Con qué otros repos se combina?

| Repo | Para qué juntarlos | Orden de instalación y cuidados |
|---|---|---|
| [Repomix](repomix.md) | Genera una selección textual de archivos ficticios y contrástala con las relaciones del grafo. | — |
| [Claude Code](claude-code.md) | Usa el plugin documentado para consultar el índice desde Claude Code tras revisar el acceso. | — |
| [Codex CLI](codex.md) | Usa el plugin documentado para consultar el índice desde Codex después de revisar la ruta del servidor MCP. | — |

Estado en GitHub: activo · último push 2026-12-22 · licencia declarada MIT (consultado el 2026-12-22).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-12-22); no se instaló ni ejecutó. Fuentes: [1](https://github.com/cloudspannerecosystem/spannercg/blob/main/README.md) · [2](https://github.com/cloudspannerecosystem/spannercg/blob/v0.1.19/README.md#run-locally-with-spanner-omni-instead-of-cloud-spanner) · [3](https://docs.cloud.google.com/spanner-omni/editions-overview) · [4](https://docs.cloud.google.com/spanner-omni/setup) · [5](https://github.com/cloudspannerecosystem/spannercg/blob/v0.1.19/package-lock.json) · [6](https://github.com/cloudspannerecosystem/spannercg/security/advisories) · [7](https://github.com/cloudspannerecosystem/spannercg/actions/runs/49907409901) · [8](https://github.com/cloudspannerecosystem/spannercg/actions/runs/49907501074)</sub>

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | Sin clave propia de API de IA en la ruta básica. La prueba por CLI con Spanner Omni local no necesita proyecto Cloud, clave de API de IA ni credenciales de Google Cloud. |
| Claude Code | Herramienta MCP para el agente |
| Codex | Herramienta MCP para el agente |
| Antigravity | Herramienta MCP para el agente |
| Modelos locales | La función básica no necesita un modelo. La base y el índice pueden quedarse en tu máquina. La consulta inicial de CLI no ejecuta un modelo. Un agente conectado puede usar un proveedor aparte. |
| Coste | El coste depende del proveedor o la ruta. SpannerCG es MIT. Google ofrece Spanner Omni Developer sin coste para experimentos no comerciales y fuera de producción. Spanner en la nube y Omni comercial tienen condiciones y costes propios. |
| Equipo | Preparación según la ruta elegida. La guía local usa Docker y Node.js 22.16 o posterior. El ejemplo utiliza cuatro núcleos virtuales y Google recomienda unos 16 GB de RAM para esa configuración. Comprueba los requisitos de tu sistema. |

El proyecto documenta plugins para Claude Code, Codex y Antigravity. Usa la cuenta y la cuota del cliente que elijas. La CLI puede hacerse funcionar sin ellos.

## Cómo empezar

Pieza para un proyecto de código. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- Un entorno de desarrollo compatible con el lenguaje y los requisitos del README.

1. Para tu primera prueba, usa Linux x86_64, Docker y Node.js 22.16 o una versión admitida por el paquete. Prepara un repositorio de prueba con dos funciones, una que llame a la otra y ningún dato privado.
2. Abre la sección Run locally with Spanner Omni del README v0.1.19. Instala la CLI desde npm y comprueba que spannercg --version responde. Usa el contenedor oficial indicado en la guía, en un entorno de prueba separado.
3. En esa máquina, ejecuta spannercg setup --backend omni. La herramienta comprueba que el servicio local responde. Puedes omitir la instalación del conector de IA durante la primera prueba.
4. En el repositorio ficticio, ejecuta spannercg census y spannercg index siguiendo el README. Comprueba con spannercg repos que el índice aparece. Abre el panel de estado si quieres buscar los dos nombres.

**Entrada documentada (consulta la sintaxis original):**

```
npm i -g @google-cloud/spannercg
```

Comando de entrada seleccionado y presente en la fuente revisada; consulta la instalación completa y sus requisitos. No se ha ejecutado este proyecto.

[Instrucciones originales de instalación](https://github.com/cloudspannerecosystem/spannercg/blob/main/README.md)

[Abrir la web o descarga indicada por el autor](https://github.com/cloudspannerecosystem/spannercg/blob/v0.1.19/README.md#run-locally-with-spanner-omni-instead-of-cloud-spanner)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar Spanner Code Graph para mi objetivo y necesito pasos guiados. Lee https://github.com/cloudspannerecosystem/spannercg/blob/main/README.md. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Indexa un repositorio ficticio de dos archivos en una instancia local de Spanner Omni Developer..

**Qué comprobar:** La CLI lista el repositorio y el panel permite buscar los nombres que añadiste..

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Indexar un proyecto ficticio de dos archivos y localizar qué función llama a otra.
- Evaluar si dos agentes de un equipo podrían consultar las relaciones del mismo código sin reconstruir un índice por persona.

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| Tu objetivo encaja con estos ejemplos: Indexar un proyecto ficticio de dos archivos y localizar qué función llama a otra.; Evaluar si dos agentes de un equipo podrían consultar las relaciones del mismo código sin reconstruir un índice por persona. | buscas una aplicación lista y no quieres preparar un proyecto de código |

**Limitaciones:** Revisar la versión, la licencia y los requisitos del README. La revisión es documental y no acredita una instalación ejecutada. Usa un proyecto ficticio. Revisa qué archivos se indexan, quién puede ver el índice y si se van a guardar fragmentos de código. Usa CodeGraph si buscas un índice local de un solo equipo con menos infraestructura.

## Stack y modelos

- **Stack:** TypeScript, package.json
- **Etiquetas:** `grafo de código` `indexación` `Spanner Omni` `MCP`
- **Modo de instalación sugerido:** ⏳ **Diferir** — pesado: solo si llega a finalista

## Alternativas (elige una)

| Repo | ⭐ | Qué hace |
|---|---:|---|
| [codegraph](codegraph.md) | 77.6k | CLI que indexa tu código en local para que los asistentes de IA entiendan estructura y flujo sin leer cada archivo. |

## Enlaces

- 🐙 GitHub: [cloudspannerecosystem/spannercg](https://github.com/cloudspannerecosystem/spannercg)
- 🌐 Web: <https://docs.cloud.google.com/spanner/docs/graph/overview>

## Fuentes y alcance de revisión

Acceso revisado el 2026-12-22. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/cloudspannerecosystem/spannercg/blob/main/README.md)
- [Fuente 2](https://github.com/cloudspannerecosystem/spannercg/blob/v0.1.19/README.md#run-locally-with-spanner-omni-instead-of-cloud-spanner)
- [Fuente 3](https://docs.cloud.google.com/spanner-omni/editions-overview)
- [Fuente 4](https://docs.cloud.google.com/spanner-omni/setup)
- [Fuente 5](https://github.com/cloudspannerecosystem/spannercg/blob/v0.1.19/package-lock.json)
- [Fuente 6](https://github.com/cloudspannerecosystem/spannercg/security/advisories)
- [Fuente 7](https://github.com/cloudspannerecosystem/spannercg/actions/runs/49907409901)
- [Fuente 8](https://github.com/cloudspannerecosystem/spannercg/actions/runs/49907501074)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
