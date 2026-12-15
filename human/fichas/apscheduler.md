[🏠 Inicio](../README.md) › [🧑‍💻 Entender código y comprobar su calidad](../categorias/07-inteligencia-de-c-digo-datos-entrenamiento.md) › CLIs y SDKs de desarrollo

# 📚 APScheduler

> Programa funciones Python para un horario, un intervalo o una fecha concreta dentro de una aplicación propia.

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 7.7k | MIT | Python | 2026-11-22 |

**Ejecución** 🏠 local · **Rol** 📚 librería/SDK · **Setup** 🟡 medio

**Nivel:** 2 Intermedio — preparación media; requiere programar con él

**Puntuación de calidad** 56/100 · métricas del 2026-11-26 · [cómo se calcula](../calidad.md)

## ¿Qué es?

Un planificador de tareas que se integra en un programa Python.

## ¿Qué hace?

Llama a una función una vez, a intervalos regulares o según un calendario. Por ejemplo, puede actualizar un dato cada minuto.

## ¿Cómo lo hace?

Un planificador conserva los disparadores y llama a funciones cuando llega su hora.

Estado en GitHub: activo · último push 2026-11-21 · última versión publicada 3.11.3 (2026-06-28) · licencia declarada MIT (consultado el 2026-11-22).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-11-22); no se instaló ni ejecutó. Fuentes: [1](https://github.com/agronholm/apscheduler/blob/a37e6c970419a29588818dd91bd2052776849b2b/README.rst) · [2](https://apscheduler.readthedocs.io/en/3.x/userguide.html) · [3](https://github.com/advisories/GHSA-9cfw-f3f9-7mm7) · [4](https://github.com/agronholm/apscheduler/blob/master/LICENSE.txt)</sub>

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | Sin clave propia de API de IA en la ruta básica. La primera prueba descrita no llama a un modelo generativo ni exige una clave de IA. |
| Claude Code | Integración no documentada |
| Codex | Integración no documentada |
| Antigravity | Integración no documentada |
| Modelos locales | La función básica no necesita un modelo. La función básica no depende de un modelo de lenguaje. No se presenta como un asistente de IA autónomo. |
| Coste | Sin pago a un modelo en la ruta básica. Sin pago a un modelo en esta ruta; los recursos, cuentas externas o despliegue elegidos pueden tener costes. |
| Equipo | Equipo normal; revisar dependencias. Python y una versión estable 3.x conforme a su guía. |

Poder usar un agente para instalar código no acredita que su suscripción ejecute esta aplicación.

## Cómo empezar

Pieza para un proyecto de código. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- Python y una versión estable 3.x conforme a su guía.

1. Instala APScheduler 3.x en el entorno de prueba siguiendo el tutorial y configura el planificador en segundo plano de esa rama.
2. Sigue la guía 3.x y programa una función de prueba que imprima la hora.
3. Comprueba el resultado: la función se ejecuta en el intervalo elegido y deja una marca visible.

La primera prueba se propone; no se ejecutó el proyecto.

[Instrucciones originales de instalación](https://apscheduler.readthedocs.io/en/3.x/userguide.html)

[Abrir la web o descarga indicada por el autor](https://apscheduler.readthedocs.io/en/3.x/userguide.html)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar APScheduler para mi objetivo y necesito pasos guiados. Lee https://apscheduler.readthedocs.io/en/3.x/userguide.html. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Sigue la guía 3.x y programa una función de prueba que imprima la hora..

**Qué comprobar:** El registro muestra dos horas consecutivas separadas por el intervalo elegido, con el almacén en memoria..

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Actualizar un dato local cada minuto.
- Programar un recordatorio interno una vez al día.

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| tu aplicación sigue en ejecución y necesita activar una función a una hora concreta | necesitas repartir los trabajos entre procesos que consumen una cola |

**Limitaciones:** Haz la primera prueba solo con el almacén en memoria. GHSA-2r6w-vc63-g3hx afecta a los almacenes persistentes de 3.x y no indica parche; las preversiones 4.0.0a1 a 4.0.0a6 tienen un aviso distinto. Los horarios de la prueba en memoria se pierden al cerrar el proceso. La revisión fue documental. No se probaron la instalación ni los binarios.

## Stack y modelos

- **Stack:** Python, docker-compose.yml, pyproject.toml
- **Modo de instalación sugerido:** 📖 **Referencia** — léelo o clónalo; no lo instales de entrada

## Enlaces

- 🐙 GitHub: [agronholm/apscheduler](https://github.com/agronholm/apscheduler)
- 🌐 Web: <https://apscheduler.readthedocs.io/>

## Fuentes y alcance de revisión

Acceso revisado el 2026-11-22. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/agronholm/apscheduler/blob/a37e6c970419a29588818dd91bd2052776849b2b/README.rst)
- [Fuente 2](https://apscheduler.readthedocs.io/en/3.x/userguide.html)
- [Fuente 3](https://github.com/advisories/GHSA-9cfw-f3f9-7mm7)
- [Fuente 4](https://github.com/agronholm/apscheduler/blob/master/LICENSE.txt)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
