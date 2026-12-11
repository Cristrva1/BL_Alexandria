[🏠 Inicio](../README.md) › [🎬 Audio, transcripción, voz y música](../categorias/29-audio-voz-musica.md) › Transcripción (voz a texto)

# 🖥️ OpenWhispr

> Dicta texto por micrófono y pégalo en el editor que uses. La aplicación de escritorio puede transcribir con un modelo en el equipo.

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 13.1k | MIT | JavaScript | 2026-12-11 |

**Ejecución** 🔀 híbrido · **Rol** 🖥️ app · **Setup** 🟢 fácil

**Nivel:** 1 Básico — preparación sencilla

**Puntuación de calidad** 71/100 · métricas del 2026-12-11 · [cómo se calcula](../calidad.md)

## ¿Qué es?

Una aplicación de escritorio para dictar texto en otras aplicaciones.

## ¿Qué hace?

Transcribe al dejar de pulsar el atajo y puede pegar el resultado en el lugar donde escribes.

## ¿Cómo lo hace?

La ruta local descarga un modelo de reconocimiento de voz para tu sistema. La app usa el permiso de micrófono y, según el sistema, permisos para insertar texto o registrar atajos.

## ¿Con qué otros repos se combina?

| Repo | Para qué juntarlos | Orden de instalación y cuidados |
|---|---|---|
| [Buzz](buzz.md) | Transcribe archivos de audio por separado si la grabación ya existe. | — |
| [whisper.cpp](whisper-cpp.md) | Consulta el motor local de reconocimiento y compáralo con el dictado. | — |
| [Audacity](audacity.md) | Recorta o limpia un audio de prueba antes de volver a transcribirlo. | — |

Estado en GitHub: activo · último push 2026-12-11 · última versión publicada v1.12.6 (2026-12-11) · licencia declarada MIT (consultado el 2026-12-11).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-12-11); no se instaló ni ejecutó. Fuentes: [1](https://github.com/OpenWhispr/openwhispr/releases/tag/v1.12.6) · [2](https://docs.openwhispr.com/guides/dictation) · [3](https://docs.openwhispr.com/guides/local-models) · [4](https://openwhispr.com/pricing) · [5](https://github.com/OpenWhispr/openwhispr/security) · [6](https://docs.openwhispr.com/quickstart)</sub>

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | API de IA opcional. El dictado local no necesita clave. Los proveedores externos configurados por el usuario se autorizan por separado. |
| Claude Code | Integración no documentada |
| Codex | Integración no documentada |
| Antigravity | Integración no documentada |
| Modelos locales | Modelos locales documentados. La guía documenta modelos de reconocimiento de voz descargables, como Whisper y Parakeet, según el sistema. |
| Coste | El coste depende del proveedor o la ruta. El proyecto documenta dictado local gratuito e ilimitado. Las funciones alojadas tienen cuotas y planes propios. |
| Equipo | Memoria y GPU según el modelo. Micrófono y sistema compatible con la edición de escritorio. La disponibilidad y el tamaño del modelo cambian según la plataforma. |

El dictado escribe en campos de texto. Para conectar las notas a un cliente de IA, consulta las otras funciones y sus permisos antes de usarlas.

## Cómo empezar

Requiere preparación técnica. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- Un entorno de instalación o servidor y las dependencias indicadas por el README.

1. Descarga el instalador de escritorio para tu sistema desde la publicación oficial y abre la aplicación.
2. Selecciona el procesamiento local para dictado. Escoge y descarga un modelo que admita español siguiendo la guía de modelos.
3. Autoriza el micrófono. Consulta el permiso de accesibilidad de macOS o los requisitos de pegado de tu sistema solo si necesitas escribir en otras aplicaciones.
4. Abre un editor de texto vacío, usa el atajo configurado y dicta una frase inventada. Comprueba el texto antes de pegarlo o enviarlo a otra persona.

Comando de entrada seleccionado y presente en la fuente revisada; consulta la instalación completa y sus requisitos. No se ha ejecutado este proyecto.

[Instrucciones originales de instalación](https://docs.openwhispr.com/guides/local-models)

[Abrir la web o descarga indicada por el autor](https://docs.openwhispr.com/guides/local-models)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar OpenWhispr para mi objetivo y necesito pasos guiados. Lee https://docs.openwhispr.com/guides/local-models. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Con el modelo local descargado, dicta una frase en un editor en blanco..

**Qué comprobar:** Aparece la frase en texto y puedes corregirla antes de usarla..

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Apuntar una idea sin teclear mientras mantienes abierto un editor de texto.
- Dictar y corregir en español el borrador de una nota con contenido inventado.

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| Tu objetivo encaja con estos ejemplos: Apuntar una idea sin teclear mientras mantienes abierto un editor de texto.; Dictar y corregir en español el borrador de una nota con contenido inventado. | necesitas una instalación sin cuentas ni dependencias adicionales |

**Limitaciones:** Revisar la versión, la licencia y los requisitos del README. La revisión es documental y no acredita una instalación ejecutada. Revisa qué modo procesa el audio y en qué campo queda el cursor. El permiso de accesibilidad y la grabación de reuniones tienen alcances distintos.

## Stack y modelos

- **Stack:** JavaScript, package.json
- **Etiquetas:** `dictado` `transcripción` `voz local`
- **Modo de instalación sugerido:** 📖 **Referencia** — léelo o clónalo; no lo instales de entrada

## Enlaces

- 🐙 GitHub: [OpenWhispr/openwhispr](https://github.com/OpenWhispr/openwhispr)
- 🌐 Web: <https://openwhispr.com>

## Fuentes y alcance de revisión

Acceso revisado el 2026-12-11. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/OpenWhispr/openwhispr/blob/main/README.md)
- [Fuente 2](https://github.com/OpenWhispr/openwhispr/releases/tag/v1.12.6)
- [Fuente 3](https://docs.openwhispr.com/guides/dictation)
- [Fuente 4](https://docs.openwhispr.com/guides/local-models)
- [Fuente 5](https://openwhispr.com/pricing)
- [Fuente 6](https://github.com/OpenWhispr/openwhispr/security)
- [Fuente 7](https://docs.openwhispr.com/quickstart)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
