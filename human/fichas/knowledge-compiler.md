[🏠 Inicio](../README.md) › [🧬 Memoria, RAG y búsqueda de conocimiento](../categorias/06-memoria-rag-llm-ops.md) › Memoria persistente para agentes

# 🖥️ Knowledge Compiler

> Organiza notas y documentos en una biblioteca Markdown que puedes buscar, recorrer como grafo y contrastar con sus fuentes originales.

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 812 | Apache-2.0 | Python | 2026-12-26 |

**Ejecución** 🔀 híbrido · **Rol** 🖥️ app · **Setup** 🟡 medio

**Nivel:** 2 Intermedio — preparación media

## ¿Qué es?

Es una colección de herramientas y guías para mantener una base de conocimiento en archivos Markdown locales que conservan sus referencias.

## ¿Qué hace?

Permite buscar notas, revisar enlaces y recorrer relaciones en un grafo. Se pueden utilizar las notas desde un editor normal.

## ¿Cómo lo hace?

El formato OKF registra categorías, relaciones y procedencia. La búsqueda local lee esos archivos y clasifica coincidencias sin llamar a un modelo.

## ¿Con qué otros repos se combina?

| Repo | Para qué juntarlos | Orden de instalación y cuidados |
|---|---|---|
| [markitdown](markitdown.md) | Prepara copias Markdown de documentos admitidos antes de enlazarlos en una carpeta de prueba. | — |
| [Docling](docling.md) | Extrae texto de PDF públicos complejos y revisa manualmente las tablas antes de incorporar las notas. | — |
| [graphify](graphify.md) | Explora por separado cómo se relacionan módulos de código y manuales en un repositorio. | — |

Estado en GitHub: activo · último push 2026-12-24 · última versión publicada v1.4.6 (2026-12-22) · licencia declarada Apache-2.0 (consultado el 2026-12-26).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-12-26); no se instaló ni ejecutó. Fuentes: [1](https://github.com/GoogleCloudPlatform/knowledge-compiler/blob/v1.4.6/README.md) · [2](https://github.com/GoogleCloudPlatform/knowledge-compiler/blob/v1.4.6/pyproject.toml) · [3](https://github.com/GoogleCloudPlatform/knowledge-compiler/releases/tag/v1.4.6) · [4](https://github.com/GoogleCloudPlatform/knowledge-compiler/actions/runs/51650001267) · [5](https://googlecloudplatform.github.io/knowledge-compiler/demo.html)</sub>

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | API de IA opcional. El grafo de ejemplo, la consulta local y la validación de Markdown funcionan sin clave de IA. Las tareas que delegues a un agente usan el acceso de ese agente. |
| Claude Code | Dentro del agente: skills o instrucciones |
| Codex | Dentro del agente: skills o instrucciones |
| Antigravity | Integración documentada por el proyecto |
| Modelos locales | La función básica no necesita un modelo. Puedes conservar los archivos en disco y buscar en ellos sin un modelo. Si activas un agente o una sincronización, revisa qué datos envía. |
| Coste | Sin pago a un modelo en la ruta básica. La demostración y la CLI se pueden usar sin contratar un servicio. El uso de un agente hospedado puede consumir cuota o saldo de su plan. |
| Equipo | Equipo normal; revisar dependencias. La demostración requiere un navegador. La guía de la CLI pide Git y Python 3.10 o posterior y recomienda 3.11. |

El repositorio documenta skills para Claude Code y Codex y un plugin para Antigravity. Revisa la configuración del cliente antes de darle acceso a otros archivos.

## Cómo empezar

Requiere preparación técnica. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- Un entorno de instalación o servidor y las dependencias indicadas por el README.

1. Abre la demostración oficial en el navegador y selecciona Search Hub. Busca BigQuery dentro del material de ejemplo y abre una nota para ver los términos y enlaces que usa.
2. Para instalar la CLI, prepara Git y Python 3.10 o posterior. Obtén la versión v1.4.6 desde el enlace de Fuentes, abre la carpeta del proyecto y crea un entorno virtual para aislar las dependencias.
3. Desde la raíz, sigue el comando de instalación del README. En Windows, el README indica py -3 en lugar de python3 para una instalación general. En un entorno virtual activo en Windows, invoca pip con el intérprete del entorno.
4. En esa terminal ejecuta vault-query "BigQuery partition pruning" --vault examples/starter-vault. Comprueba que devuelve notas de ejemplo. Abre una y verifica su referencia antes de importar documentos propios.

**Entrada documentada (consulta la sintaxis original):**

```
python3 -m pip install -e ".[extract]"
```

Comando de entrada seleccionado y presente en la fuente revisada; consulta la instalación completa y sus requisitos. No se ha ejecutado este proyecto.

[Instrucciones originales de instalación](https://github.com/GoogleCloudPlatform/knowledge-compiler/blob/main/README.md)

[Abrir la web o descarga indicada por el autor](https://googlecloudplatform.github.io/knowledge-compiler/demo.html)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar Knowledge Compiler para mi objetivo y necesito pasos guiados. Lee https://github.com/GoogleCloudPlatform/knowledge-compiler/blob/main/README.md. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Abre Search Hub en el grafo de ejemplo y busca BigQuery..

**Qué comprobar:** Aparecen notas relacionadas que se pueden consultar sin vincular una cuenta..

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Crear una carpeta de preguntas frecuentes ficticias y enlazar cada respuesta a la nota que la respalda.
- Guardar apuntes públicos de un curso en Markdown y localizar referencias entre conceptos de dos unidades.

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| Tu objetivo encaja con estos ejemplos: Crear una carpeta de preguntas frecuentes ficticias y enlazar cada respuesta a la nota que la respalda.; Guardar apuntes públicos de un curso en Markdown y localizar referencias entre conceptos de dos unidades. | necesitas una instalación sin cuentas ni dependencias adicionales |

**Limitaciones:** Revisar la versión, la licencia y los requisitos del README. La revisión es documental y no acredita una instalación ejecutada. Empieza con notas públicas o inventadas. Deja desactivada la sincronización y la importación de sesiones mientras verificas permisos y procedencia.

## Stack y modelos

- **Stack:** Python, Makefile, pyproject.toml
- **Etiquetas:** `documentos` `Markdown` `búsqueda local` `notas` `grafos`
- **Modo de instalación sugerido:** 📖 **Referencia** — léelo o clónalo; no lo instales de entrada

## Enlaces

- 🐙 GitHub: [GoogleCloudPlatform/knowledge-compiler](https://github.com/GoogleCloudPlatform/knowledge-compiler)
- 🌐 Web: <https://googlecloudplatform.github.io/knowledge-compiler/>

## Fuentes y alcance de revisión

Acceso revisado el 2026-12-26. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/GoogleCloudPlatform/knowledge-compiler/blob/main/README.md)
- [Fuente 2](https://github.com/GoogleCloudPlatform/knowledge-compiler/blob/v1.4.6/README.md)
- [Fuente 3](https://github.com/GoogleCloudPlatform/knowledge-compiler/blob/v1.4.6/pyproject.toml)
- [Fuente 4](https://github.com/GoogleCloudPlatform/knowledge-compiler/releases/tag/v1.4.6)
- [Fuente 5](https://github.com/GoogleCloudPlatform/knowledge-compiler/actions/runs/51650001267)
- [Fuente 6](https://googlecloudplatform.github.io/knowledge-compiler/demo.html)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
