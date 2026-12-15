[🏠 Inicio](../README.md) › [🔍 Analizar software y comprobar su seguridad](../categorias/16-analisis-de-software-y-seguridad.md) › Tráfico, rendimiento y pruebas

# 🖥️ Caido

> Proxy de pentest web moderno (alternativa a Burp): core HTTP gratis (Basic); Individual/Team/Enterprise de pago. No es open source.

## Cuándo elegir esta ficha

El propio GitHub de Caido distribuye versiones y roadmap. Basic limita proyectos y flujos. Para funciones de suscripción la autenticación tiene dependencia de internet. El proveedor también documenta modo invitado.

Referencia de consulta del catálogo.

Revisión documental del 2026-11-27. [Fuente 1](https://www.caido.io/pricing/) · [Fuente 2](https://github.com/caido/caido/commit/cb9d78c420e1493353bb975f6b3d31327a8cdc28) · [Fuente 3](https://docs.caido.io/app/concepts/offline)

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 2.7k | — | Shell | 2026-11-16 |

**Ejecución** 🏠 local · **Rol** 🖥️ app · **Setup** 🟢 fácil

**Nivel:** 1 Básico — preparación sencilla

**Puntuación de calidad** 39/100 · métricas del 2026-12-15 · [cómo se calcula](../calidad.md)

> ⚠️ **Licencia y costes:** Caido no es open source. El acceso al software se rige por los términos de su proveedor. Consulta el plan vigente para conocer los límites y precios. La alternativa de código abierto del catálogo es ZAP.

## ¿Qué es?

Software propietario de Caido Labs para revisión de aplicaciones web. Las funciones disponibles dependen de las condiciones del plan.

## ¿Qué hace?

Intercepta, inspecciona y reenvía HTTP/S para AppSec.

## ¿Cómo lo hace?

Descarga desde el dashboard; este repo es branding/roadmap/plugins.

## ¿Con qué otros repos se combina?

| Repo | Para qué juntarlos | Orden de instalación y cuidados |
|---|---|---|
| [Nuclei](nuclei.md) | Tras mapear con Caido, Nuclei escanea. | Caido → Nuclei. |
| [ffuf](ffuf.md) | Fuzzing junto al proxy. | Caido + ffuf. |

## Usado por

Repos que lo citan en sus combinaciones sin que figuren arriba (2). La lista se genera automáticamente; el motivo está en la ficha de cada uno.

[OWASP Noir](noir.md) · [WebGoat](webgoat.md)

**Notas:** Revisión de licencia del 14 de diciembre de 2026. Los términos de Caido rigen el software. La página pública de seguimiento y las condiciones particulares de sus complementos tienen alcances distintos.

Estado en GitHub: activo · último push 2026-11-13 · última versión publicada v0.59.1 (2026-11-13) (consultado el 2026-11-16).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-11-16); no se instaló ni ejecutó. Fuentes: [1](https://github.com/caido/caido#readme) · [2](https://caido.io/) · [3](https://caido.io/pricing) · [4](https://www.caido.io/legal/terms-software/) · [5](https://github.com/caido/caido/blob/cb9d78c420e1493353bb975f6b3d31327a8cdc28/README.md#L21-L30)</sub>

## Ver similares

Grupo **Proxies de pruebas de aplicaciones web**: Caido ocupa la posición 2 de 2 (alternativa). Orden por puntuación de calidad; revisa «Cuándo elegirlo» antes de decidir: no todos cubren lo mismo.

| # | Repo | Puntuación | Cuándo elegirlo |
|---:|---|---:|---|
| 1 | [ZAP (Zed Attack Proxy)](zaproxy.md) ⭐ recomendado | 74 | Si quieres un proxy interceptor y escáner gratuito y de código abierto para revisar tus propias aplicaciones web. |
| 2 | **Caido** (esta ficha) | 39 | Si tu equipo ya usa Caido y acepta un producto propietario (no es código abierto); revisa sus planes en su web antes de adoptarlo. |

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | Sin clave propia de API de IA en la ruta básica. La función básica es software o material que no necesita llamar a un modelo de IA. |
| Claude Code | Integración no documentada |
| Codex | Integración no documentada |
| Antigravity | Integración no documentada |
| Modelos locales | La función básica no necesita un modelo. La función básica no depende de un modelo de lenguaje. No se presenta como un asistente de IA autónomo. |
| Coste | Sin pago a un modelo en la ruta básica. No exige consumo de un modelo en esa ruta. Revisar licencia, alojamiento, cuentas y servicios externos. |
| Equipo | Equipo normal; revisar dependencias. Comprueba sistema operativo, memoria, disco y dependencias de la distribución elegida. |

Poder usar un agente para instalar código no acredita que su suscripción ejecute esta aplicación.

## Cómo empezar

Requiere preparación técnica. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- Un entorno de instalación o servidor y las dependencias indicadas por el README.
- Software o sistemas propios o con autorización, y un entorno de prueba separado del uso real.

1. Elige la instalación documentada: aplicación, paquete, contenedor o despliegue desde código.
2. Prepara sus dependencias y configura el acceso y los servicios descritos en la ficha.
3. Arranca un ejemplo pequeño y verifica el resultado antes de importar datos, conectar servicios reales o programar tareas.

Sin comando de instalación literal en el README ni en la documentación revisada el 2026-11-16: ver README oficial. No se deduce ningún comando por el nombre del repo.

[Instrucciones originales de instalación](https://github.com/caido/caido/blob/main/README.md)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar Caido para mi objetivo y necesito pasos guiados. Lee https://github.com/caido/caido/blob/main/README.md. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Crea cuenta en dashboard.caido.io, descarga el cliente Basic y apunta el proxy al lab..

**Qué comprobar:** Tráfico HTTP visible en Caido..

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- interceptar tráfico de una app de lab
- reproducir requests en un ejercicio web

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| Tu objetivo encaja con estos ejemplos: interceptar tráfico de una app de lab; reproducir requests en un ejercicio web | necesitas una instalación sin cuentas ni dependencias adicionales |

**Limitaciones:** Revisar la versión, la licencia y los requisitos del README. La revisión es documental y no acredita una instalación ejecutada. Las pruebas activas requieren un alcance autorizado y un entorno adecuado. Uso exclusivo sobre sistemas propios o con autorización escrita y dentro del alcance acordado. Acceder sin permiso a sistemas ajenos es delito en la mayoría de países (en México, Código Penal Federal, arts. 211 bis 1 a 211 bis 7); revisa la ley local antes de cada encargo. No es open source. Basic gratis limitado; Individual/Team/Enterprise de pago. Repo GitHub ≠ código del producto.

## Stack y modelos

- **Stack:** Shell
- **Etiquetas:** `security`
- **Modo de instalación sugerido:** 📖 **Referencia** — léelo o clónalo; no lo instales de entrada

## Alternativas (elige una)

| Repo | ⭐ | Qué hace |
|---|---:|---|
| [ZAP (Zed Attack Proxy)](zaproxy.md) | 16.2k | Escáner de seguridad de aplicaciones web (antes OWASP ZAP, ahora ZAP by Checkmarx) con proxy interceptor, araña y escaneo activo. |

## Enlaces

- 🐙 GitHub: [caido/caido](https://github.com/caido/caido)
- 🌐 Web: <https://caido.io>

## Fuentes y alcance de revisión

Acceso revisado el 2026-11-16. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/caido/caido/blob/main/README.md)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
