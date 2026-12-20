[🏠 Inicio](../README.md) › [🔍 Analizar software y comprobar su seguridad](../categorias/16-analisis-de-software-y-seguridad.md) › Nube, contenedores e IaC

# 📂 Clouds Against Humanity

> Guía práctica de seguridad en la nube que explica redes privadas, permisos y costes a partir de una infraestructura de ejemplo.

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 5.7k | Apache-2.0 | Python | 2026-12-20 |

**Ejecución** 🏠 local · **Rol** 📂 catálogo/recurso · **Setup** 🟢 fácil

**Nivel:** 1 Básico — material de consulta: se lee, no se instala

**Puntuación de calidad** 56/100 · métricas del 2026-12-20 · [cómo se calcula](../calidad.md)

## ¿Qué es?

Un repositorio didáctico sobre cómo diseñar y proteger un entorno de nube propio.

## ¿Qué hace?

Explica redes, acceso privado, gestión de secretos y límites de gasto. Publica diagramas y pruebas para estudiar las decisiones del proyecto.

## ¿Cómo lo hace?

Combina una wiki con configuraciones de OpenTofu, controles de permisos y ejemplos de costes que se pueden leer por etapas.

## ¿Con qué otros repos se combina?

| Repo | Para qué juntarlos | Orden de instalación y cuidados |
|---|---|---|
| [Checkov](checkov.md) | Añade una revisión de políticas a tus propios archivos de infraestructura antes de desplegar. | — |
| [Trivy](trivy.md) | Permite revisar imágenes o configuraciones propias como complemento al ejercicio sobre infraestructura. | — |
| [Wazuh](wazuh.md) | Sirve de referencia para estudiar la recopilación de alertas en una arquitectura propia. | — |

Estado en GitHub: activo · último push 2026-12-20 · licencia declarada Apache-2.0 (consultado el 2026-12-20).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-12-20); no se instaló ni ejecutó. Fuentes: [1](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/blob/main/README.md) · [2](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/wiki/Start-Here-If-You-Are-New) · [3](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/wiki/CI-Tests-and-Cost-Gate) · [4](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/blob/main/requirements-dev.txt) · [5](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/blob/main/LICENSE) · [6](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/security/advisories) · [7](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/actions/runs/46647100963)</sub>

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | Sin clave propia de API de IA en la ruta básica. La wiki y el ejercicio introductorio se pueden usar en el navegador sin clave de API. |
| Claude Code | Integración no documentada |
| Codex | Integración no documentada |
| Antigravity | Integración no documentada |
| Modelos locales | La función básica no necesita un modelo. El ejercicio inicial se hace a mano. Las pruebas de infraestructura que describe el proyecto pueden usar proveedores simulados. |
| Coste | El coste depende del proveedor o la ruta. Lectura y primer ejercicio gratuitos. El despliegue en proveedores externos puede generar cargos y requiere conocer cuotas, servicios y cuentas. |
| Equipo | Equipo normal; revisar dependencias. Navegador y papel o editor para la primera prueba. Consulta los requisitos del repositorio antes de instalar herramientas. |

La guía funciona sin cuenta de IA. Las herramientas de código pueden ayudar a leerla desde su propio cliente.

## Cómo empezar

Material para leer. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- Software o sistemas propios o con autorización, y un entorno de prueba separado del uso real.

1. Abre Start Here If You Are New en la wiki y lee la explicación inicial y el apartado Following along.
2. Dibuja una red de prueba con un servicio interno. Marca quién puede entrar, dónde guardarías los secretos y qué regla impediría el acceso público.
3. Abre la sección CI Tests and Cost Gate. Anota una comprobación de seguridad y una de gasto que querrías ver antes de crear recursos.
4. Si decides practicar con herramientas instaladas, empieza por las pruebas con proveedores simulados que documenta la wiki. Consulta los planes actuales antes de crear cuentas o recursos.

Comando de entrada seleccionado y presente en la fuente revisada; consulta la instalación completa y sus requisitos. No se ha ejecutado este proyecto.

[Instrucciones originales de instalación](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/blob/main/README.md)

[Abrir la web o descarga indicada por el autor](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/wiki/Start-Here-If-You-Are-New)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar Clouds Against Humanity para mi objetivo y necesito pasos guiados. Lee https://github.com/ChiefGyk3D/Clouds-Against-Humanity/blob/main/README.md. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Lee la guía inicial y dibuja una red de prueba con una zona privada y un único acceso autorizado..

**Qué comprobar:** Puedes señalar quién entra, qué recurso protege la regla de red y qué comprobarías antes de autorizar el gasto..

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Dibujar una red para una app ficticia e indicar cómo llegaría el equipo al servicio interno.
- Leer un plan de ejemplo y anotar qué recurso nuevo podría generar una tarifa.

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| Tu objetivo encaja con estos ejemplos: Dibujar una red para una app ficticia e indicar cómo llegaría el equipo al servicio interno.; Leer un plan de ejemplo y anotar qué recurso nuevo podría generar una tarifa. | necesitas una aplicación lista para ejecutar en lugar de material de consulta |

**Limitaciones:** Revisar la versión, la licencia y los requisitos del README. La revisión es documental y no acredita una instalación ejecutada. Las pruebas activas requieren un alcance autorizado y un entorno adecuado. Los costes de la arquitectura ilustran el caso del autor. Antes de desplegar, consulta las tarifas y valida el plan y el gasto de los recursos de tu propia cuenta.

## Stack y modelos

- **Stack:** Python
- **Etiquetas:** `seguridad defensiva` `nube` `infraestructura` `costes`
- **Modo de instalación sugerido:** 📖 **Referencia** — léelo o clónalo; no lo instales de entrada

## Enlaces

- 🐙 GitHub: [ChiefGyk3D/Clouds-Against-Humanity](https://github.com/ChiefGyk3D/Clouds-Against-Humanity)

## Fuentes y alcance de revisión

Acceso revisado el 2026-12-20. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/blob/main/README.md)
- [Fuente 2](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/wiki/Start-Here-If-You-Are-New)
- [Fuente 3](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/wiki/CI-Tests-and-Cost-Gate)
- [Fuente 4](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/blob/main/requirements-dev.txt)
- [Fuente 5](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/blob/main/LICENSE)
- [Fuente 6](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/security/advisories)
- [Fuente 7](https://github.com/ChiefGyk3D/Clouds-Against-Humanity/actions/runs/46647100963)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
