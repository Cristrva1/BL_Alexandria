[🏠 Inicio](../README.md) › [🗂️ Organizar notas, archivos y servicios personales](../categorias/15-notas-archivos-y-servicios-personales.md) › Herramientas y organización personal

# 🖥️ cleanyourtv

> Herramienta para revisar y retirar aplicaciones preinstaladas de dispositivos Android TV o Google TV mediante ADB.

## Cuándo elegir esta ficha

La etapa de revisión de apps ADB se solapa. Conservar el perfil TV mientras sus listas y flujo cubran dispositivos específicos.

Revisión documental del 2026-11-27. [Fuente 1](https://github.com/Gathin23/cleanyourtv/blob/be6087056a1c7d4f08f3f1cc778d92374d86ef27/README.md) · [Fuente 2](https://api.github.com/repos/Gathin23/cleanyourtv) · [Fuente 3](https://github.com/Gathin23/cleanyourtv/commit/be6087056a1c7d4f08f3f1cc778d92374d86ef27)

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 57.9k | MIT | Python | 2026-11-14 |

**Ejecución** 🏠 local · **Rol** 🖥️ app · **Setup** 🟡 medio

**Nivel:** 2 Intermedio — preparación media

**Puntuación de calidad** 72/100 · métricas del 2026-12-15 · [cómo se calcula](../calidad.md)

> **Licencia revisada el 2026-11-16:** MIT. La fuente Outfit incluida usa SIL OFL 1.1. Fuente: [LICENSE](https://github.com/Gathin23/cleanyourtv/blob/main/LICENSE). GitHub la marca como NOASSERTION.

## ¿Qué es?

Kit para quitar bloatware y anuncios de televisores Android TV y Google TV con ayuda de un agente de programación, creado por @Gathin23. El repo incluye un archivo LICENSE MIT, aunque GitHub muestra NOASSERTION. Es muy reciente (creado el 17 de octubre de 2026); el README enlaza patrocinios (0G Private Computer).

## ¿Qué hace?

Permite desactivar determinados servicios y aplicaciones preinstaladas en televisores Android compatibles y cambiar el lanzador. El proyecto anuncia 549 modelos de 149 marcas y reúne listas aportadas por colaboradores. Esa cifra no garantiza que una versión concreta del televisor sea compatible. Para Tizen, webOS, Roku, Vizio y VIDAA ofrece orientación aparte.

## ¿Cómo lo hace?

Se activa la depuración (USB o red) en el televisor y un agente (Claude Code, Codex, Gemini CLI, entre otros) sigue las instrucciones del repo, ejecuta ADB y compila el lanzador con build-tools de Android. También existe un procedimiento manual con los mismos comandos y apps comunitarias para móvil y escritorio. Desactivar paquetes del sistema puede romper funciones; revisa la lista antes de aplicarla.

## ¿Con qué otros repos se combina?

| Repo | Para qué juntarlos | Orden de instalación y cuidados |
|---|---|---|
| [Claude Code](claude-code.md) | Agente que ejecuta el procedimiento, citado en el README como compatible. | Instala el agente y las herramientas de Android (ADB, build-tools) y abre el repo con él. |
| [Codex CLI](codex.md) | Alternativa de agente citada en el README. | Instala Codex CLI y sigue el inicio rápido del repo. |
| [AdGuardHome](adguardhome.md) | Bloquear por DNS los dominios de telemetría y anuncios que queden activos. (combinación por arquitectura) | Pon AdGuard Home como DNS de la red antes o después de limpiar el televisor. |
| [optimizerDuck](optimizerduck.md) | Combinación recíproca: optimizerDuck lo enlaza como «Misma filosofía para el televisor Android. (combinación por arquitectura)». | Orden indicado desde optimizerDuck: Úsalos por separado, cada uno en su plataforma. |
| [universal-android-debloater-next-generation](universal-android-debloater-next-generation.md) | Combinación recíproca: universal-android-debloater-next-generation lo enlaza como «Misma técnica (ADB, `pm`) para televisores Android. (combinación por arquitectura)». | Orden indicado desde universal-android-debloater-next-generation: Úsalos por separado con el mismo ADB instalado. |

**Notas:** Sin alternativas declaradas. Discrepancia de licencia entre GitHub (NOASSERTION) y el archivo LICENSE (MIT). Da acceso ADB al agente solo mientras dure la tarea.

Estado en GitHub: activo · último push 2026-11-15 · última versión publicada v3.5.0 (2026-11-14) · licencia declarada no estándar (NOASSERTION) (consultado el 2026-11-15).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-11-15); no se instaló ni ejecutó. Fuentes: [1](https://github.com/Gathin23/cleanyourtv/blob/main/README.md) · [2](https://cleanyour.tv) · [3](https://github.com/Gathin23/cleanyourtv/blob/30b33f18004ff56db85a6c015cdfa75e6cf711fd/README.md#L19) · [4](https://github.com/Gathin23/cleanyourtv/blob/30b33f18004ff56db85a6c015cdfa75e6cf711fd/README.md#L125-L130)</sub>

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | Sin clave propia de API de IA en la ruta básica. Los scripts no requieren LLM; un agente que te asista tiene sus propios límites; hardware y herramientas son independientes |
| Claude Code | Integración documentada por el proyecto |
| Codex | Integración documentada por el proyecto |
| Antigravity | Integración documentada por el proyecto |
| Modelos locales | La función básica no necesita un modelo. La ruta Antigravity documentada es CLI; quitar paquetes depende del modelo y puede afectar funciones; la revisión de paquetes precede a cualquier cambio |
| Coste | El coste depende del proveedor o la ruta. Los scripts no requieren LLM; un agente que te asista tiene sus propios límites; hardware y herramientas son independientes |
| Equipo | Preparación según la ruta elegida. TV propia Android/Google TV; misma red; ADB autorizado; Python; JDK 17–22 y Android SDK para launcher |

La ruta Antigravity documentada es CLI; quitar paquetes depende del modelo y puede afectar funciones; la revisión de paquetes precede a cualquier cambio

## Cómo empezar

Requiere preparación técnica. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- TV propia Android/Google TV
- misma red
- ADB autorizado
- Python
- JDK 17–22 y Android SDK para launcher

1. Abre las instrucciones originales enlazadas y elige tu sistema operativo y una sola ruta de instalación.
2. Prepara los requisitos de la lista en una carpeta o entorno de prueba. Descargar código y tener el programa funcionando son pasos diferentes.
3. Sigue la entrada documentada de abajo y los pasos restantes de la guía; sustituye rutas y valores de ejemplo por los de tu entorno. Si es un comando del agente, úsalo dentro de ese agente.

**Entrada documentada (bash):**

```
git clone https://github.com/Gathin23/cleanyourtv
```

Comando copiado literalmente de el README (sección «Quick start»); revisado el 2026-11-16, no ejecutado por Alexandría. Adapta rutas, puertos y variables a tu entorno y sigue el resto de la guía original.

[Instrucciones originales de instalación](https://github.com/Gathin23/cleanyourtv/blob/main/README.md)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar cleanyourtv para mi objetivo y necesito pasos guiados. Lee https://github.com/Gathin23/cleanyourtv/blob/main/README.md. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Empieza por identificar modelo y guardar la lista de paquetes, sin aplicar una lista de otro televisor.

**Qué comprobar:** Puedes reconocer paquetes y preparar una selección revisable para tu modelo.

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Revisar apps preinstaladas de una TV propia
- Planificar un launcher sin perder funciones necesarias

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| Tu objetivo encaja con estos ejemplos: Revisar apps preinstaladas de una TV propia; Planificar un launcher sin perder funciones necesarias | Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo |

**Limitaciones:** La ruta Antigravity documentada es CLI; quitar paquetes depende del modelo y puede afectar funciones; la revisión de paquetes precede a cualquier cambio

## Stack y modelos

- **Stack:** TV propia Android/Google TV; misma red; ADB autorizado; Python; JDK 17–22 y Android SDK para launcher
- **Etiquetas:** `personal` `app` `python`
- **Modo de instalación sugerido:** 📖 **Referencia** — léelo o clónalo; no lo instales de entrada

## Enlaces

- 🐙 GitHub: [Gathin23/cleanyourtv](https://github.com/Gathin23/cleanyourtv)
- 🌐 Web: <https://cleanyour.tv>

## Fuentes y alcance de revisión

Acceso revisado el 2026-11-15. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/Gathin23/cleanyourtv/blob/main/README.md)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
