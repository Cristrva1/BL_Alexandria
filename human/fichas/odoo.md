[🏠 Inicio](../README.md) › [🤖 CRM, ventas y marketing](../categorias/18-crm-ventas-marketing.md) › CRM, ERP y soporte al cliente

# 👥 Odoo

> Suite ERP y CRM de código abierto con módulos de ventas, inventario, contabilidad y web.

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 55.8k | LGPL-3.0 | Python | 2026-11-10 |

**Ejecución** 🏠 local · **Rol** ⚙️ plataforma · **Setup** 🔴 pesado

**Nivel:** 3 Avanzado — preparación pesada

**Puntuación de calidad** 65/100 · métricas del 2026-12-15 · [cómo se calcula](../calidad.md)

> **Licencia revisada el 2026-11-16:** LGPL-3.0. La edición Enterprise no está en este repositorio. Fuente: [LICENSE](https://github.com/odoo/odoo/blob/20.0/LICENSE). GitHub la marca como NOASSERTION.

## ¿Qué es?

Suite de aplicaciones de negocio web de código abierto de Odoo S.A. La edición comunitaria del repositorio se publica bajo LGPL v3 y convive con una edición Enterprise de pago; es un proyecto maduro (desde 2004) con desarrollo diario y ramas por versión.

## ¿Qué hace?

Incluye apps de CRM, creador de sitios web, eCommerce, inventario, proyectos, facturación y contabilidad, punto de venta, recursos humanos, marketing y fabricación. Cada app funciona sola, pero al instalar varias se integran en un ERP completo. Casos típicos: gestión comercial y de inventario de pymes, facturación y tienda en línea conectadas.

## ¿Cómo lo hace?

La aplicación web usa módulos de Python sobre PostgreSQL. La guía de instalación desde código de Odoo 20 exige PostgreSQL 16 o posterior. Para esa edición, Odoo documenta JSON-2 como reemplazo de las interfaces externas XML-RPC y JSON-RPC en desuso. Antes de seleccionar una integración de terceros, confirma qué protocolo admite su versión concreta.

## ¿Con qué otros repos se combina?

| Repo | Para qué juntarlos | Orden de instalación y cuidados |
|---|---|---|
| [activepieces](activepieces.md) | Activepieces tiene una pieza oficial `odoo` para usar Odoo en flujos. | Odoo en marcha con sus credenciales; después añade la pieza `odoo` en un flujo de Activepieces. |
| [metabase](metabase.md) | Dashboards sobre la base PostgreSQL de Odoo sin tocar la aplicación (combinación por arquitectura). | Conecta Metabase con un usuario de solo lectura, idealmente a una réplica, para no cargar la base de producción. |
| [Botpress](botpress.md) | Botpress Cloud tiene una integración oficial con Odoo para que un bot consulte o registre datos. | Odoo accesible por internet con usuario de API; luego activa la integración en el Hub de Botpress. |

**Notas:** Alternativa (elige una): erpnext. Algunas apps solo existen en la edición Enterprise.

Estado en GitHub: activo · último push 2026-11-16 · licencia declarada no estándar (NOASSERTION) (consultado el 2026-11-15).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-11-15); no se instaló ni ejecutó. Fuentes: [1](https://github.com/odoo/odoo/blob/20.0/README.md) · [2](https://github.com/odoo/odoo/blob/20.0/LICENSE) · [3](https://www.odoo.com/documentation/19.0/administration/on_premise/source.html) · [4](https://github.com/activepieces/activepieces/tree/main/packages/pieces/community/odoo) · [5](https://github.com/odoo/odoo/blob/1bcd3d7dd296bb72b02d5f07f97d026e1feaeb6d/odoo/release.py#L15) · [6](https://www.odoo.com/documentation/20.0/administration/on_premise/source.html) · [7](https://www.odoo.com/documentation/20.0/developer/reference/external_api.html)</sub>

## Ver similares

Grupo **CRM y ERP auto-hospedados**: Odoo ocupa la posición 3 de 5 (alternativa). Orden por puntuación de calidad; revisa «Cuándo elegirlo» antes de decidir: no todos cubren lo mismo.

| # | Repo | Puntuación | Cuándo elegirlo |
|---:|---|---:|---|
| 1 | [twenty-main](twenty-main.md) ⭐ recomendado | 79 | Si quieres un CRM moderno tipo Salesforce/HubSpot, auto-hospedado. |
| 2 | [ERPNext](erpnext.md) | 72 | Si quieres un ERP 100 % abierto para manufactura, contabilidad y RR. HH. |
| 3 | **Odoo** (esta ficha) | 65 | Si quieres un ERP completo y modular (contabilidad, inventario, CRM) con gran ecosistema. |
| 4 | [EspoCRM](espocrm.md) | 53 | Si quieres un CRM ligero y personalizable en PHP. |
| 5 | [SuiteCRM](suitecrm.md) | 45 | Si vienes de SugarCRM o necesitas un CRM clásico con muchos módulos. |

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | API de IA opcional. Community, Enterprise y alojamiento tienen condiciones distintas; apps y servicios AI pueden añadir costes |
| Claude Code | Integración no documentada |
| Codex | Integración no documentada |
| Antigravity | Integración no documentada |
| Modelos locales | Modelo local no documentado. La edición determina módulos y licencia; instalar el repositorio Community no incluye todas las funciones comerciales |
| Coste | El coste depende del proveedor o la ruta. Community, Enterprise y alojamiento tienen condiciones distintas; apps y servicios AI pueden añadir costes |
| Equipo | Preparación según la ruta elegida. Edición y versión elegidas; servidor y PostgreSQL; negocio ficticio |

La edición determina módulos y licencia; instalar el repositorio Community no incluye todas las funciones comerciales

## Cómo empezar

Requiere preparación técnica. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- Edición y versión elegidas
- servidor y PostgreSQL
- negocio ficticio

1. Abre la guía original enlazada y elige tu sistema y la ruta de aplicación, plugin o código fuente que corresponda.
2. Prepara los requisitos de la lista y sigue esa ruta paso a paso en un entorno de prueba. Esta ficha no propone un comando cuando no se seleccionó uno verificable.
3. Configura la cuenta, el proveedor o los modelos de la ruta elegida según Acceso y costes. Comprueba qué servicio recibirá tus datos y qué consumo puede generar.

Sin comando de instalación literal en el README ni en la documentación revisada el 2026-11-16: ver README oficial. No se deduce ningún comando por el nombre del repo.

[Instrucciones originales de instalación](https://www.odoo.com/documentation/master/administration/install/install.html)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar Odoo para mi objetivo y necesito pasos guiados. Lee https://www.odoo.com/documentation/master/administration/install/install.html. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Crea un contacto y una oportunidad ficticios y recorre sus etapas sin emitir documentos reales.

**Qué comprobar:** Puedes comprobar campos, etapas y permisos del flujo.

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Evaluar un CRM para un negocio
- Estudiar cómo se conectan ventas e inventario

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| Tu objetivo encaja con estos ejemplos: Evaluar un CRM para un negocio; Estudiar cómo se conectan ventas e inventario | Necesitas funciones o garantías fuera del alcance descrito; revisa los límites y requisitos antes de elegirlo |

**Limitaciones:** La edición determina módulos y licencia; instalar el repositorio Community no incluye todas las funciones comerciales

## Stack y modelos

- **Stack:** Edición y versión elegidas; servidor y PostgreSQL; negocio ficticio
- **Etiquetas:** `crm` `python` `postgres`
- **Modo de instalación sugerido:** ⏳ **Diferir** — pesado: solo si llega a finalista

## Alternativas (elige una)

| Repo | ⭐ | Qué hace |
|---|---:|---|
| [ERPNext](erpnext.md) | 41.3k | ERP libre (GPL-3.0) sobre Frappe con contabilidad, inventario, CRM, nómina y manufactura. |
| [SuiteCRM](suitecrm.md) | 5.9k | CRM open source clásico (fork de SugarCRM): contactos, oportunidades, casos y portal en PHP. |
| [EspoCRM](espocrm.md) | 3.6k | CRM web ligero y autoalojable para gestionar contactos, cuentas, oportunidades y actividades, con API REST y personalización sin código. |
| [twenty-main](twenty-main.md) | 60.9k | CRM open-source orientado a equipos técnicos, pensado como alternativa moderna a Salesforce/HubSpot que modelas con tus propios objetos, campos y relaciones. |

## Enlaces

- 🐙 GitHub: [odoo/odoo](https://github.com/odoo/odoo)
- 🌐 Web: <https://www.odoo.com>

## Fuentes y alcance de revisión

Acceso revisado el 2026-11-15. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/odoo/odoo/blob/20.0/README.md)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
