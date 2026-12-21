[🏠 Inicio](../README.md) › [🎨 Animación, gráficos y creación 3D](../categorias/26-animacion-graficos-3d.md) › Animación y 3D

# 🔻 react-three-fiber

> Renderer de React para three.js que expresa escenas 3D como componentes declarativos y reactivos.

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 33.7k | MIT | TypeScript | 2026-06-23 |

**Ejecución** 🏠 local · **Rol** 📚 librería/SDK · **Setup** 🟡 medio

**Nivel:** 2 Intermedio — preparación media; requiere programar con él

**Puntuación de calidad** 77/100 · métricas del 2026-12-15 · [cómo se calcula](../calidad.md)

## ¿Qué es?

react-three-fiber (@react-three/fiber), renderer de React para three.js, de pmndrs. Licencia MIT.

## ¿Qué hace?

Expresa escenas 3D como componentes declarativos y reutilizables que reaccionan al estado y participan del ecosistema React, sin capa de abstracción extra ni pérdida de rendimiento. Funciona también en React Native.

## ¿Cómo lo hace?

Se instala con `npm install three @types/three @react-three/fiber`. El ecosistema de pmndrs añade drei, rapier y postprocesado.

## ¿Con qué otros repos se combina?

| Repo | Para qué juntarlos | Orden de instalación y cuidados |
|---|---|---|
| [three.js](three-js.md) | Motor subyacente. | Instala three junto a R3F. |
| [react-three-rapier](react-three-rapier.md) | Física Rapier para R3F. | Instala `@react-three/rapier`. |
| [motion](motion.md) | Animación de UI alrededor del canvas. (combinación por arquitectura) | Combina en la misma app. |
| [threejs-skills](threejs-skills.md) | Combinación recíproca: threejs-skills lo enlaza como «Versión cubierta (9.8, con drei 10.7)». | Orden indicado desde threejs-skills: Fija las versiones indicadas. |
| [webgl-noise](webgl-noise.md) | Combinación recíproca: webgl-noise lo enlaza como «Shaders personalizados en R3F. (combinación por arquitectura)». | Orden indicado desde webgl-noise: Usa un shaderMaterial con las funciones. |
| [OP Studio (antes OpenPencil)](op-studio.md) | Combinación recíproca: OP Studio (antes OpenPencil) lo enlaza como «Muestra la escena exportada dentro de un componente React que renderice el modelo GLB». | Orden indicado desde OP Studio (antes OpenPencil): sin orden específico |

**Notas:** Sin alternativas declaradas.

Estado en GitHub: activo · último push 2026-10-21 · última versión publicada v9.8.2 (2026-10-15) · licencia declarada MIT (consultado el 2026-11-15).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-11-15); no se instaló ni ejecutó. Fuentes: [1](https://github.com/pmndrs/react-three-fiber/blob/master/readme.md)</sub>

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | Sin clave propia de API de IA en la ruta básica. Sin API de IA; modelos, texturas y alojamiento son independientes |
| Claude Code | Integración no documentada |
| Codex | Integración no documentada |
| Antigravity | Integración no documentada |
| Modelos locales | La función básica no necesita un modelo. Es un renderer React sobre Three.js; hay que alinear la versión de React y Fiber y no es un editor 3D para uso directo |
| Coste | Sin pago a un modelo en la ruta básica. Sin API de IA; modelos, texturas y alojamiento son independientes |
| Equipo | Preparación según la ruta elegida. React; Three.js; versiones compatibles; navegador |

Es un renderer React sobre Three.js; hay que alinear la versión de React y Fiber y no es un editor 3D para uso directo

## Cómo empezar

Pieza para un proyecto de código. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- React
- Three.js
- versiones compatibles
- navegador

1. Abre las instrucciones originales enlazadas y elige tu sistema operativo y una sola ruta de instalación.
2. Prepara los requisitos de la lista en una carpeta o entorno de prueba. Descargar código y tener el programa funcionando son pasos diferentes.
3. Sigue la entrada documentada de abajo y los pasos restantes de la guía; sustituye rutas y valores de ejemplo por los de tu entorno. Si es un comando del agente,úsalo dentro de ese agente.

**Entrada documentada (bash):**

```
npm install three @types/three @react-three/fiber
```

Instalación revisada en documentos; no ejecutada por Alexandría. Los comandos conservan la sintaxis del autor: adapta la activación del entorno y las variables a tu sistema.

[Instrucciones originales de instalación](https://github.com/pmndrs/react-three-fiber/blob/master/readme.md)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar react-three-fiber para mi objetivo y necesito pasos guiados. Lee https://github.com/pmndrs/react-three-fiber/blob/master/readme.md. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Monta una escena con un cubo y cambia una propiedad mediante estado de React.

**Qué comprobar:** Puedes observar la actualización declarativa del objeto.

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Crear un configurador 3D
- Construir una escena React interactiva

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| Tu objetivo encaja con estos ejemplos: Crear un configurador 3D; Construir una escena React interactiva | Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo |

**Limitaciones:** Es un renderer React sobre Three.js; hay que alinear la versión de React y Fiber y no es un editor 3D para uso directo

## Stack y modelos

- **Stack:** React; Three.js; versiones compatibles; navegador
- **Etiquetas:** `ui` `design` `typescript`
- **Modo de instalación sugerido:** 📖 **Referencia** — léelo o clónalo; no lo instales de entrada

## Enlaces

- 🐙 GitHub: [pmndrs/react-three-fiber](https://github.com/pmndrs/react-three-fiber)
- 🌐 Web: <https://docs.pmnd.rs/react-three-fiber>

## Fuentes y alcance de revisión

Acceso revisado el 2026-11-15. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/pmndrs/react-three-fiber/blob/master/readme.md)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
