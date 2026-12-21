[🏠 Inicio](../README.md) › [🎨 Diseñar y construir interfaces web](../categorias/09-dise-o-ui-frontend.md) › Diseño visual, canvas y builders

# 🖥️ OP Studio (antes OpenPencil)

> Editor visual de escritorio para diseñar pantallas y prototipos vectoriales, crear escenas 3D editables y exportarlas como archivos GLB.

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 7.8k | MIT | Rust | 2026-12-21 |

**Ejecución** 🔀 híbrido · **Rol** 🖥️ app · **Setup** 🟡 medio · **MCP** 🔌 sí

**Nivel:** 2 Intermedio — preparación media; app o instalador listo para usar

**Puntuación de calidad** 61/100 · métricas del 2026-12-21 · [cómo se calcula](../calidad.md)

## ¿Qué es?

Aplicación de diseño vectorial y prototipado con editor nativo y un espacio de trabajo tridimensional.

## ¿Qué hace?

Permite diseñar pantallas, editar figuras tridimensionales y sacar un modelo a formato GLB para continuar en otra aplicación.

## ¿Cómo lo hace?

Combina un lienzo de capas con el editor 3D Stage. El documento .op conserva la edición y la exportación GLB genera una copia del modelo.

## ¿Con qué otros repos se combina?

| Repo | Para qué juntarlos | Orden de instalación y cuidados |
|---|---|---|
| [blender](blender.md) | Importa el GLB de prueba para inspeccionar el modelo y continuar su edición en una aplicación 3D. | — |
| [three.js](three-js.md) | Carga el GLB exportado con el cargador glTF para mostrar el modelo en una página. | — |
| [react-three-fiber](react-three-fiber.md) | Muestra la escena exportada dentro de un componente React que renderice el modelo GLB. | — |

Estado en GitHub: activo · último push 2026-12-21 · última versión publicada v0.10.0 (2026-12-20) · licencia declarada MIT (consultado el 2026-12-21).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-12-21); no se instaló ni ejecutó. Fuentes: [1](https://github.com/ZSeven-W/op-studio/releases/tag/v0.10.0) · [2](https://github.com/ZSeven-W/op-studio/blob/v0.10.0/README.md) · [3](https://github.com/ZSeven-W/op-studio/blob/v0.10.0/docs/3d-stage.md) · [4](https://github.com/ZSeven-W/op-studio/blob/v0.10.0/docs/security/antivirus-false-positives.md) · [5](https://github.com/ZSeven-W/op-studio/blob/v0.10.0/Cargo.lock) · [6](https://github.com/ZSeven-W/op-studio/security/advisories) · [7](https://github.com/ZSeven-W/op-studio/actions/runs/50814042265)</sub>

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | API de IA opcional. La edición manual y la exportación del ejemplo no requieren una clave de API de IA. Los perfiles de IA tienen sus propios requisitos. |
| Claude Code | Herramienta MCP para el agente |
| Codex | Herramienta MCP para el agente |
| Antigravity | Integración no documentada |
| Modelos locales | La función básica no necesita un modelo. El editor y el archivo de prueba se usan en el equipo sin cargar modelos. La ficha no acredita inferencia local en los perfiles de IA. |
| Coste | El coste depende del proveedor o la ruta. La descarga de escritorio con licencia MIT y la prueba manual son gratuitas. El uso de un modelo alojado o de un agente se rige por el acceso que elijas. |
| Equipo | Preparación según la ruta elegida. Elige un binario de escritorio para tu arquitectura. En Windows, comprueba el requisito de Visual C++. La documentación consultada no fija un mínimo de memoria o GPU para la escena. |

El repositorio documenta el servidor MCP para Claude Code y Codex. La sesión y el acceso del cliente se configuran por separado. No se verificó una configuración para Antigravity.

## Cómo empezar

Aplicación con interfaz. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- Un sistema compatible y una copia de datos o archivos para la primera prueba.

1. Abre GitHub Releases y elige el archivo de escritorio de la versión v0.10.0 para tu sistema y arquitectura. En macOS hay DMG para Apple Silicon e Intel. En Linux, elige AppImage o DEB según tu distribución.
2. En Windows puedes elegir el ZIP de escritorio y extraerlo a una carpeta de prueba. El proyecto indica que el ZIP requiere el Visual C++ Redistributable de Microsoft. Compara la huella SHA-256 del archivo con la que publica el mantenedor y detente si tu sistema lo bloquea.
3. Abre el editor y crea un documento vacío. En la barra, pulsa el icono de cubo para abrir 3D Stage. Añade una figura básica, muévela y guarda el documento .op.
4. Vuelve a abrir el .op y comprueba que la figura sigue siendo editable. Usa Export GLB si quieres llevar una copia del modelo a otra herramienta.

Comando de entrada seleccionado y presente en la fuente revisada; consulta la instalación completa y sus requisitos. No se ha ejecutado este proyecto.

[Instrucciones originales de instalación](https://github.com/ZSeven-W/op-studio/blob/main/README.md)

[Abrir la web o descarga indicada por el autor](https://github.com/ZSeven-W/op-studio/releases/tag/v0.10.0)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar OP Studio (antes OpenPencil) para mi objetivo y necesito pasos guiados. Lee https://github.com/ZSeven-W/op-studio/blob/main/README.md. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Crea una escena ficticia con un cubo, guarda el .op y usa Export GLB..

**Qué comprobar:** Puedes reabrir la escena editable y localizar el archivo .glb exportado..

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Diseñar la maqueta de una página con dos variantes y guardar sus capas editables.
- Crear una escena con una figura de prueba y exportarla para revisarla en Blender.

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| Tu objetivo encaja con estos ejemplos: Diseñar la maqueta de una página con dos variantes y guardar sus capas editables.; Crear una escena con una figura de prueba y exportarla para revisarla en Blender. | necesitas una instalación sin cuentas ni dependencias adicionales |

**Limitaciones:** Revisar la versión, la licencia y los requisitos del README. La revisión es documental y no acredita una instalación ejecutada. El mantenedor documenta alertas del antivirus en algunos instaladores de Windows. Conserva activas tus protecciones y omite el binario si persiste el aviso. Con MCP, usa una copia de prueba sin notas privadas.

## Stack y modelos

- **Stack:** Rust, Cargo.toml
- **Etiquetas:** `diseño de interfaz` `prototipo` `vectorial` `escenas 3D` `GLB`
- **Modo de instalación sugerido:** 📖 **Referencia** — léelo o clónalo; no lo instales de entrada

## Enlaces

- 🐙 GitHub: [ZSeven-W/op-studio](https://github.com/ZSeven-W/op-studio)
- 🌐 Web: <https://op.zseven.tech>

## Fuentes y alcance de revisión

Acceso revisado el 2026-12-21. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/ZSeven-W/op-studio/releases/tag/v0.10.0)
- [Fuente 2](https://github.com/ZSeven-W/op-studio/blob/v0.10.0/README.md)
- [Fuente 3](https://github.com/ZSeven-W/op-studio/blob/v0.10.0/docs/3d-stage.md)
- [Fuente 4](https://github.com/ZSeven-W/op-studio/blob/v0.10.0/docs/security/antivirus-false-positives.md)
- [Fuente 5](https://github.com/ZSeven-W/op-studio/blob/v0.10.0/Cargo.lock)
- [Fuente 6](https://github.com/ZSeven-W/op-studio/security/advisories)
- [Fuente 7](https://github.com/ZSeven-W/op-studio/actions/runs/50814042265)
- [Fuente 8](https://github.com/ZSeven-W/op-studio/blob/main/README.md)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
