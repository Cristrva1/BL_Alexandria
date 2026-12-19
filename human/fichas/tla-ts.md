[🏠 Inicio](../README.md) › [🧑‍💻 Entender código y comprobar su calidad](../categorias/07-inteligencia-de-c-digo-datos-entrenamiento.md) › Calidad, seguridad y benchmarks de código

# 📚 TLA-ts

> Convierte ejemplos de TypeScript o JavaScript a TLA+ para comprobar reglas de estado, como que un contador se mantenga en un rango.

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 948 | Licencia propia basada en MIT | TLA | 2026-12-19 |

**Ejecución** 🏠 local · **Rol** 📚 librería/SDK · **Setup** 🟡 medio

**Nivel:** 2 Intermedio — preparación media; requiere programar con él

**Puntuación de calidad** 50/100 · métricas del 2026-12-19 · [cómo se calcula](../calidad.md)

## ¿Qué es?

Una herramienta para representar código TypeScript como un modelo de estados y estudiar qué resultados pueden aparecer.

## ¿Qué hace?

Transforma funciones y variables en acciones y estados. Muestra la representación generada y permite buscar casos donde una regla deja de cumplirse.

## ¿Cómo lo hace?

La herramienta convierte el código a TLA+ y usa un comprobador de modelos para recorrer los estados que cubre la especificación.

## ¿Con qué otros repos se combina?

| Repo | Para qué juntarlos | Orden de instalación y cuidados |
|---|---|---|
| [Spec Kit](spec-kit.md) | Ayuda a expresar qué regla debe conservar el sistema antes de traducirla a un modelo. | — |
| [Vitest](vitest.md) | Comprueba casos de ejecución del código que complementan las propiedades del modelo. | — |
| [e2e](e2e.md) | Comprueba cómo se manifiestan en la interfaz los estados esperados del sistema. | — |

Estado en GitHub: activo · último push 2026-12-19 · última versión publicada tla@0.0.22 (2026-12-18) · licencia declarada NOASSERTION (consultado el 2026-12-19).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-12-19); no se instaló ni ejecutó. Fuentes: [1](https://github.com/aidenybai/tla-ts/blob/main/README.md) · [2](https://github.com/aidenybai/tla-ts/blob/b4b4eda4d855bceedcb71a73c81e2450c77d8e2c/README.md) · [3](https://github.com/aidenybai/tla-ts/blob/b4b4eda4d855bceedcb71a73c81e2450c77d8e2c/LICENSE) · [4](https://github.com/aidenybai/tla-ts/blob/b4b4eda4d855bceedcb71a73c81e2450c77d8e2c/.node-version) · [5](https://tla-ts.com/playground) · [6](https://github.com/aidenybai/tla-ts/actions/runs/50494531840) · [7](https://github.com/aidenybai/tla-ts/releases/tag/tla%400.0.22) · [8](https://www.npmjs.com/package/tla/v/0.0.22) · [9](https://github.com/aidenybai/tla-ts/security/advisories)</sub>

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | Sin clave propia de API de IA en la ruta básica. La primera prueba y la comprobación con la CLI no requieren una clave de IA. |
| Claude Code | Integración no documentada |
| Codex | Integración no documentada |
| Antigravity | Integración no documentada |
| Modelos locales | La función básica no necesita un modelo. La traducción y la comprobación de estados no requieren un modelo de IA. |
| Coste | Sin pago a un modelo en la ruta básica. La demostración es pública. La licencia basada en MIT exige autorización previa para ciertos usos de entrenamiento o evaluación de IA y para ofrecer el software como servicio comercial. |
| Equipo | Equipo normal; revisar dependencias. Navegador para la demostración. Node.js y npm para la ruta local. El repositorio fija Node 26.13.1 en la revisión de código consultada. |

La documentación propone usar asistentes para preparar archivos. La herramienta se ejecuta como CLI y no documenta una integración de sesión con esos clientes.

## Cómo empezar

Pieza para un proyecto de código. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- Un entorno de desarrollo compatible con el lenguaje y los requisitos del README.

1. Abre Playground desde el navegador. Empieza con el ejemplo que ya trae de un contador de reacciones.
2. Busca la condición neverNegative en el editor. Después localiza el fragmento de la misma condición en la vista TLA+. Puedes empezar observando el ejemplo sin cuenta ni instalación.
3. Para la ruta local, instala Node.js y npm. Sigue la sección Install del README de la versión revisada y guarda su ejemplo como counter.ts en una carpeta de prueba.
4. Ejecuta el comando de entrada en esa carpeta. Revisa la propiedad comprobada y las acciones del ejemplo antes de aplicarlo a un proyecto mayor.

**Entrada documentada (consulta la sintaxis original):**

```
npx tla counter.ts
```

Comando de entrada seleccionado y presente en la fuente revisada; consulta la instalación completa y sus requisitos. No se ha ejecutado este proyecto.

[Instrucciones originales de instalación](https://github.com/aidenybai/tla-ts/blob/main/README.md)

[Abrir la web o descarga indicada por el autor](https://tla-ts.com/playground)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar TLA-ts para mi objetivo y necesito pasos guiados. Lee https://github.com/aidenybai/tla-ts/blob/main/README.md. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Abre el ejemplo de Playground y busca neverNegative en los dos paneles..

**Qué comprobar:** El panel TypeScript muestra la condición original y el panel TLA+ muestra el código generado para esa condición..

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Ver cómo las acciones de sumar y quitar una reacción se representan en un modelo de estados.
- Modelar una cola ficticia y comprobar una regla que limita su tamaño en escenarios pequeños.

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| Tu objetivo encaja con estos ejemplos: Ver cómo las acciones de sumar y quitar una reacción se representan en un modelo de estados.; Modelar una cola ficticia y comprobar una regla que limita su tamaño en escenarios pequeños. | buscas una aplicación lista y no quieres preparar un proyecto de código |

**Limitaciones:** Revisar la versión, la licencia y los requisitos del README. La revisión es documental y no acredita una instalación ejecutada. Trabaja con ejemplos sintéticos y revisa qué cubre la especificación. Consulta la licencia del repositorio antes de usar el código en evaluaciones de IA o en un servicio comercial.

## Stack y modelos

- **Stack:** TLA, package.json
- **Etiquetas:** `TypeScript` `TLA+` `estados` `calidad`
- **Modo de instalación sugerido:** 📖 **Referencia** — léelo o clónalo; no lo instales de entrada

## Enlaces

- 🐙 GitHub: [aidenybai/tla-ts](https://github.com/aidenybai/tla-ts)
- 🌐 Web: <https://tla-ts.com/>

## Fuentes y alcance de revisión

Acceso revisado el 2026-12-19. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/aidenybai/tla-ts/blob/main/README.md)
- [Fuente 2](https://github.com/aidenybai/tla-ts/blob/b4b4eda4d855bceedcb71a73c81e2450c77d8e2c/README.md)
- [Fuente 3](https://github.com/aidenybai/tla-ts/blob/b4b4eda4d855bceedcb71a73c81e2450c77d8e2c/LICENSE)
- [Fuente 4](https://github.com/aidenybai/tla-ts/blob/b4b4eda4d855bceedcb71a73c81e2450c77d8e2c/.node-version)
- [Fuente 5](https://tla-ts.com/playground)
- [Fuente 6](https://github.com/aidenybai/tla-ts/actions/runs/50494531840)
- [Fuente 7](https://github.com/aidenybai/tla-ts/releases/tag/tla%400.0.22)
- [Fuente 8](https://www.npmjs.com/package/tla/v/0.0.22)
- [Fuente 9](https://github.com/aidenybai/tla-ts/security/advisories)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
