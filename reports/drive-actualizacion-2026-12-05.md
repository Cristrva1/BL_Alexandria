# Revisión editorial del 5 de diciembre de 2026

Esta actualización añade dos técnicas, siete plantillas de prompt, un sitio de aprendizaje y dos repositorios. También amplía siete técnicas, el manual de Codex y cuatro fichas del catálogo. Cada cambio enlaza la documentación original. Alexandría no instaló ni ejecutó los proyectos.

## Novedades

| Recurso | Qué aporta |
|---|---|
| Técnica «Regla de dos» | Un agente no debe reunir en una misma sesión datos no confiables, información privada y la capacidad de enviar datos fuera. Explica cómo autorizar con la identidad del usuario y cómo auditar en solo lectura. [Meta](https://ai.meta.com/blog/practical-ai-agent-security/) · [Simon Willison](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/) · [OWASP](https://api-security.owasp.org/editions/2023/en/0xa1-broken-object-level-authorization) · [MCP](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices) |
| Técnica «Doce términos de ingeniería» | Vocabulario para pedir cambios revisables (idempotencia, reintentos con espera, flags y pruebas por propiedades), con ejemplos de encargo. [Stripe](https://docs.stripe.com/api/idempotent_requests) · [AWS](https://builder.aws.com/content/3EumjoZascWd1oZiEgL8ORlv3qE/timeouts-retries-and-backoff-with-jitter) · [Martin Fowler](https://martinfowler.com/articles/feature-toggles.html) · [Hypothesis](https://hypothesis.readthedocs.io/en/latest/) |
| Siete plantillas de prompt | Auditar qué consume un agente programado, pedir un glosario del oficio, subir el nivel de un encargo sin ampliar su alcance, entender una norma con el artículo citado, comparar estudios, pedir ideas para redes sin datos inventados y responder las preguntas largas de Search Console. Son textos propios que enlazan las publicaciones que los inspiraron. |
| Sitio LLM Visualization | Recorrido en 3D por un modelo tipo GPT desde el navegador, sin cuenta. [Sitio](https://bbycroft.net/llm) |
| Repositorio NVIDIA Auto Ontology | Redacta una ontología de negocio a partir de bases de datos y la sirve a agentes por MCP para responder con su SQL. Revisado en un commit con pruebas en verde, porque la única ejecución de la versión 1.3.0 es una publicación que falló. [README](https://github.com/NVIDIA/auto-ontology/blob/d1bc33e456f7fbfee792e6e7d2d7c681fc8a6755/README.md) · [CI](https://github.com/NVIDIA/auto-ontology/actions/runs/47274669889) |
| Repositorio Auto-Editor | Corta silencios o tramos sin movimiento, transcribe con modelos locales y exporta una línea de tiempo para Kdenlive, Shotcut y otros editores. Sin clave de pago, el render se reduce a 3200×1800 como máximo y exportar líneas de tiempo con varias fuentes exige clave. [README](https://github.com/WyattBlue/auto-editor/blob/5a4a5ee992eb45afaebbdc798ef7cfebd180c33f/README.md) · [Límites en el código](https://github.com/WyattBlue/auto-editor/blob/5a4a5ee992eb45afaebbdc798ef7cfebd180c33f/src/license.nim) |

## Ampliaciones

| Recurso | Qué cambia |
|---|---|
| Modo advisor de Claude Code | Costo, consumo del plan, proveedores donde no está disponible y cómo desactivarlo. [Documentación de Claude Code](https://code.claude.com/docs/en/advisor) |
| Hooks Stop | Equivalente en Antigravity y un revisor de aserciones en solo lectura antes de aceptar una entrega. [Documentación de Antigravity](https://antigravity.google/docs/hooks/) |
| Meta Ads antes de gastar | Definición oficial de fatiga creativa. [Documentación de Meta](https://developers.facebook.com/documentation/ads-commerce/marketing-api/ads-webhooks/creative-fatigue) |
| Documentar antes de automatizar | La prueba del flujo ya no remite a n8n, retirado del catálogo, y usa la prueba y publicación de Activepieces. [Activepieces](https://www.activepieces.com/docs/flows/publishing-flows) |
| SEO de páginas casi posicionadas | Filtro de consultas largas con expresión regular en Search Console. [Ayuda de Google](https://support.google.com/webmasters/answer/17011165) |
| Reducir el consumo de agentes programados | Paso inicial que remite a la nueva plantilla de auditoría. |
| Describir el problema y el dominio | Enlace a la técnica de los doce términos. |
| Manual de Codex | Codex Cloud: entorno por defecto, creación y publicación de un entorno, y sus límites. [Documentación de OpenAI](https://learn.chatgpt.com/docs/environments/cloud-environments) |
| Fichas de NotebookLM (dos clientes no oficiales) | Ruta oficial de Gemini Notebook API y su servidor MCP, en vista previa pública, gratuita con límites y solo para cuentas personales. [Documentación de Google](https://developers.google.com/notebook/docs) |
| Ficha de skills de Matt Pocock | Flujo completo de preparación, interrogatorio, especificación, tickets e implementación, con una primera prueba guiada. [README](https://github.com/mattpocock/skills/blob/f72828b1963140a33111a18bb3c4c64ebac305bc/README.md) |
| Ficha de agent-skills de Addy Osmani | 26 skills, 10 comandos, `/build auto` e instalación en Codex y Antigravity. [README](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/README.md) |

## Pendiente

- Los nombres oficiales de los estados de Meta sobre contenido limitado y saturación no se añadieron: su página de ayuda exige iniciar sesión.
- google-gemini/demolab sigue en espera porque su repositorio no tiene una integración continua que ejecute pruebas.

El catálogo pasa de 974 a 976 repositorios. Esta revisión no retiró repositorios.
