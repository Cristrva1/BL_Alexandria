[🏠 Inicio](../README.md) › [🎬 Editar, grabar y generar video](../categorias/12-audio-voz-video.md) › Edición, grabación y subtítulos

# 🖥️ VHS

> Graba demostraciones reproducibles de terminal desde un guion de texto y las exporta como GIF, MP4 o WebM.

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 21.6k | MIT | Go | 2026-12-08 |

**Ejecución** 🏠 local · **Rol** 🖥️ app · **Setup** 🟢 fácil

**Nivel:** 1 Básico — preparación sencilla

**Puntuación de calidad** 61/100 · métricas del 2026-12-08 · [cómo se calcula](../calidad.md)

## ¿Qué es?

Grabador de terminal que crea demostraciones a partir de instrucciones de texto.

## ¿Qué hace?

Reproduce acciones, pausas y ajustes de la terminal para exportar demostraciones a varios formatos.

## ¿Cómo lo hace?

Lee el guion, reproduce los pasos en el shell y utiliza FFmpeg para codificar las salidas de video.

## ¿Con qué otros repos se combina?

| Repo | Para qué juntarlos | Orden de instalación y cuidados |
|---|---|---|
| [FFmpeg](ffmpeg.md) | Codifica y convierte la grabación de terminal a un formato que puedas reproducir o editar. | Prepara FFmpeg en la ruta de ejecutables antes de renderizar con VHS. |
| [remotion](remotion.md) | Integra la grabación como un clip dentro de un video explicativo. | Genera primero el clip y después impórtalo al proyecto de Remotion. |
| [Slidev](slidev.md) | Inserta el GIF de terminal en una presentación de documentación. | Exporta y revisa el GIF antes de referenciarlo desde una diapositiva. |

Estado en GitHub: activo · último push 2026-12-08 · última versión publicada v2.0.0 (2026-12-04) · licencia declarada MIT (consultado el 2026-12-08).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-12-08); no se instaló ni ejecutó. Fuentes: [1](https://github.com/charmbracelet/vhs/blob/main/README.md) · [2](https://github.com/charmbracelet/vhs/blob/v2.0.0/README.md) · [3](https://github.com/charmbracelet/vhs/releases/tag/v2.0.0) · [4](https://github.com/charmbracelet/vhs/security/advisories)</sub>

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | Sin clave propia de API de IA en la ruta básica. La primera prueba funciona sin cuenta ni clave de API. |
| Claude Code | Integración no documentada |
| Codex | Integración no documentada |
| Antigravity | Integración no documentada |
| Modelos locales | La función básica no necesita un modelo. La función básica se ejecuta en el equipo sin un modelo de IA. |
| Coste | Sin pago a un modelo en la ruta básica. MIT. Un archivo local se puede generar sin cuenta, tarifa de IA o alojamiento. |
| Equipo | Equipo normal; revisar dependencias. Binarios para Windows, macOS y Linux. VHS 2 utiliza FFmpeg y un shell disponible en el equipo. |

Claude Code, Codex o Antigravity pueden ayudar a preparar el ejercicio. La ejecución local usa la herramienta instalada.

## Cómo empezar

Requiere preparación técnica. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- VHS 2.0.0, un shell del equipo y FFmpeg disponible.

1. Descarga el binario 2.0.0 para tu sistema en la publicación oficial y comprueba su suma. Añade VHS y FFmpeg a la ruta de ejecutables siguiendo la guía.
2. Crea demo.tape en una carpeta de prueba. Usa el guion mínimo del README oficial como referencia y elige un texto inventado que pueda mostrarse en pantalla.
3. Ejecuta el comando de la guía en esa carpeta. Abre el GIF y revisa que muestre el texto esperado.
4. Revisa el archivo .tape antes de repetir o compartir la demo. Las acciones del guion se ejecutan en tu terminal.

**Entrada documentada (consulta la sintaxis original):**

```
vhs demo.tape
```

El comando aparece en el README de la versión. El ZIP oficial de Windows generó un GIF con la cinta sintética.

[Instrucciones originales de instalación](https://github.com/charmbracelet/vhs/blob/v2.0.0/README.md)

[Abrir la web o descarga indicada por el autor](https://github.com/charmbracelet/vhs/releases/tag/v2.0.0)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar VHS para mi objetivo y necesito pasos guiados. Lee https://github.com/charmbracelet/vhs/blob/v2.0.0/README.md. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Prepara demo.tape con una sola acción inocua que imprima un texto ficticio y genera el GIF en tu carpeta de prueba..

**Qué comprobar:** El archivo GIF se abre y muestra la secuencia de terminal. Puedes repetirla con el mismo guion..

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Grabar un GIF corto para explicar el uso de una herramienta de terminal.
- Volver a grabar la misma secuencia para una nueva versión de una guía.

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| Tu objetivo encaja con estos ejemplos: Grabar un GIF corto para explicar el uso de una herramienta de terminal.; Volver a grabar la misma secuencia para una nueva versión de una guía. | Para grabar cara, voz y escritorio completo, usa un grabador de pantalla general. |

**Limitaciones:** Revisar la versión, la licencia y los requisitos del README. La revisión es documental y no acredita una instalación ejecutada. Usa un guion propio o revisa las acciones de un .tape de terceros antes de ejecutarlo. Evita mostrar claves o carpetas privadas en la grabación.

## Stack y modelos

- **Stack:** Go, Dockerfile, Makefile, go.mod
- **Etiquetas:** `terminal` `gif` `documentación` `demostración`
- **Modo de instalación sugerido:** 📖 **Referencia** — léelo o clónalo; no lo instales de entrada

## Enlaces

- 🐙 GitHub: [charmbracelet/vhs](https://github.com/charmbracelet/vhs)

## Fuentes y alcance de revisión

Acceso revisado el 2026-12-08. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/charmbracelet/vhs/blob/main/README.md)
- [Fuente 2](https://github.com/charmbracelet/vhs/blob/v2.0.0/README.md)
- [Fuente 3](https://github.com/charmbracelet/vhs/releases/tag/v2.0.0)
- [Fuente 4](https://github.com/charmbracelet/vhs/security/advisories)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
