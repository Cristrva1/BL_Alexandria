[🏠 Inicio](../README.md) › [🧠 Aprender IA y escribir mejores prompts](../categorias/19-aprender-ia-prompts.md) › Guías, cursos y cookbooks

# 🧠 500-AI-Agents-Projects

> Colección de casos de uso y agentes autocontenidos, junto con enlaces a implementaciones externas.

## Cuándo elegir esta ficha

La colección mezcla referencias externas y ejemplos propios. El número del título no equivale a una cantidad verificada de aplicaciones ejecutables. Awesome LLM Apps sirve para comparar ejemplos con código.

Revisión documental del 2026-12-14. [Fuente 1](https://github.com/ashishpatel26/500-AI-Agents-Projects) · [Fuente 2](https://github.com/Shubhamsaboo/awesome-llm-apps) · [Fuente 3](https://raw.githubusercontent.com/ashishpatel26/500-AI-Agents-Projects/e48f78ccf182746d4f01e2093fe2ccd884269656/README.md) · [Fuente 4](https://api.github.com/repos/ashishpatel26/500-AI-Agents-Projects) · [Fuente 5](https://github.com/ashishpatel26/500-AI-Agents-Projects/commit/e48f78ccf182746d4f01e2093fe2ccd884269656)

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 39.9k | MIT | Python | 2026-11-14 |

**Ejecución** 🔀 híbrido · **Rol** 📂 catálogo/recurso · **Setup** 🟢 fácil

**Nivel:** 1 Básico — material de consulta: se lee, no se instala

**Puntuación de calidad** 59/100 · métricas del 2026-12-15 · [cómo se calcula](../calidad.md)

## ¿Qué es?

Colección (MIT) de @ashishpatel26 con casos de uso y proyectos de agentes de IA organizados por industria y framework. Su título promete más de 500, pero el 5 de diciembre de 2026 las tablas del README enlazaban unos 110 y la carpeta `agents/` tenía una veintena de agentes. Es activa (último commit el 6 de noviembre de 2026).

## ¿Qué hace?

Recopila casos de uso por sector (salud, finanzas, educación y otros) con enlaces a implementaciones externas. Incluye una carpeta `agents/` con agentes autocontenidos ejecutables. Cubre los frameworks principales: CrewAI, Agno, LangGraph y AutoGen son los más citados. Sirve para explorar ideas y comparar enfoques, no como base de producción.

## ¿Cómo lo hace?

Cada agente de `agents/` tiene su propio `requirements.txt` y `.env.example`: se entra en la carpeta, se instala y se ejecuta, sin configuración de monorepo. Los enlaces externos apuntan a repositorios de terceros de calidad y mantenimiento variables.

## ¿Con qué otros repos se combina?

| Repo | Para qué juntarlos | Orden de instalación y cuidados |
|---|---|---|
| [crewAI](crewai.md) | Framework más citado en la colección. | Instálalo en el entorno del agente que lo use. |
| [LangGraph](langgraph.md) | Otro framework recurrente en los ejemplos. | Instálalo en el entorno del agente correspondiente. |
| [Agno](agno.md) | Framework usado en muchos de los agentes listados. | Instálalo según el requirements del ejemplo. |

**Notas:** Sin alternativas declaradas. crewai, langgraph y agno son alternativas entre sí: elige uno por proyecto.

Estado en GitHub: activo · último push 2026-11-06 · licencia declarada MIT (consultado el 2026-11-15).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-11-15); no se instaló ni ejecutó. Fuentes: [1](https://github.com/ashishpatel26/500-AI-Agents-Projects/blob/main/README.md)</sub>

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | API de IA opcional. La lista es libre; ejecutar cada implementación tiene costes y requisitos propios |
| Claude Code | Depende del recurso o la configuración |
| Codex | Depende del recurso o la configuración |
| Antigravity | Depende del recurso o la configuración |
| Modelos locales | Modelos locales documentados. En diciembre de 2026 incluye una veintena de agentes autocontenidos en `agents/` además de enlaces externos; mencionar un proyecto de Claude Code no hace compatible todo el directorio |
| Coste | El coste depende del proveedor o la ruta. La lista es libre; ejecutar cada implementación tiene costes y requisitos propios |
| Equipo | Preparación según la ruta elegida. Navegador; dependencias y proveedor de un agente elegido |

En diciembre de 2026 incluye una veintena de agentes autocontenidos en `agents/` además de enlaces externos; mencionar un proyecto de Claude Code no hace compatible todo el directorio

## Cómo empezar

Requiere preparación técnica. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- Navegador
- dependencias y proveedor de un agente elegido

1. Abre las instrucciones originales enlazadas y elige tu sistema operativo y una sola ruta de instalación.
2. Prepara los requisitos de la lista en una carpeta o entorno de prueba. Descargar código y tener el programa funcionando son pasos diferentes.
3. Sigue la entrada documentada de abajo y los pasos restantes de la guía; sustituye rutas y valores de ejemplo por los de tu entorno. Si es un comando del agente, úsalo dentro de ese agente.
4. Configura la cuenta, el proveedor o los modelos de la ruta elegida según Acceso y costes. Comprueba qué servicio recibirá tus datos y qué consumo puede generar.

**Entrada documentada (bash):**

```
git clone https://github.com/ashishpatel26/500-AI-Agents-Projects.git
```

Comando copiado literalmente de el README (sección «⚡ Quick Start»); revisado el 2026-11-16, no ejecutado por Alexandría. Adapta rutas, puertos y variables a tu entorno y sigue el resto de la guía original.

[Instrucciones originales de instalación](https://github.com/ashishpatel26/500-AI-Agents-Projects/blob/main/README.md)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar 500-AI-Agents-Projects para mi objetivo y necesito pasos guiados. Lee https://github.com/ashishpatel26/500-AI-Agents-Projects/blob/main/README.md. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Selecciona el agente de investigación web y revisa su .env.example sin añadir credenciales todavía.

**Qué comprobar:** Puedes enumerar fuentes de datos, modelo y permisos necesarios.

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Encontrar una idea de agente para un sector
- Comparar un ejemplo local con uno por API

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| quieres encontrar ideas por sector y revisar la fuente original de cada proyecto | necesitas un curso ordenado o un conjunto de aplicaciones ya verificadas y listas para ejecutar |

**Limitaciones:** En diciembre de 2026 incluye una veintena de agentes autocontenidos en `agents/` además de enlaces externos; mencionar un proyecto de Claude Code no hace compatible todo el directorio

## Stack y modelos

- **Stack:** Navegador; dependencias y proveedor de un agente elegido
- **Etiquetas:** `guias` `ai-agents` `genai` `python`
- **Modo de instalación sugerido:** 📖 **Referencia** — léelo o clónalo; no lo instales de entrada

## Enlaces

- 🐙 GitHub: [ashishpatel26/500-AI-Agents-Projects](https://github.com/ashishpatel26/500-AI-Agents-Projects)
- 🌐 Web: <https://ashishpatel26.github.io/500-AI-Agents-Projects/>

## Fuentes y alcance de revisión

Acceso revisado el 2026-11-15. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/ashishpatel26/500-AI-Agents-Projects/blob/main/README.md)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
