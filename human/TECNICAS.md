# Técnicas, ideas y recomendaciones

Generado desde `data/techniques.json`. Textos propios de Alexandría a partir de publicaciones y documentación pública. Las cifras citadas por terceros se atribuyen a su fuente. Cada técnica probada indica el alcance de la comprobación.

Revisión: 2027-01-02.

## Diez reglas para empezar

1. **Empieza por una prueba pequeña.** Elige una tarea que puedas comprobar en minutos antes de conectar varias herramientas.
2. **Separa quién construye de quién ejecuta.** El agente que te ayuda a instalar no es el modelo ni la cuenta que usará tu aplicación. Revisa cada coste por separado.
3. **Pide un plan antes de editar.** Que el agente explique qué va a cambiar y por qué. Aprueba el plan y después déjalo ejecutar.
4. **Verifica con hechos.** Una prueba, una compilación o una captura demuestran el resultado. «Debería funcionar» no lo demuestra.
5. **Guarda las reglas duraderas en un archivo.** AGENTS.md o CLAUDE.md con cómo arrancar, cómo probar y qué no tocar. Breve y al día.
6. **Trabaja en una rama o una copia.** Así puedes revisar los cambios y volver atrás sin miedo.
7. **Nunca pegues claves en el chat.** Usa variables de entorno o el gestor del proveedor, y configura límites de gasto.
8. **Explica el porqué, no solo el qué.** Cuenta para qué sirve la tarea y quién la usará. El agente decide mejor cuando conoce el objetivo.
9. **Usa el modelo adecuado para cada fase.** Uno potente para planificar o revisar y uno económico para el trabajo mecánico.
10. **Comprueba fuentes y fechas.** Planes, precios y comandos cambian. Confirma en la documentación oficial antes de pagar o instalar.

## 🤖 Trabajar con agentes de código

Instrucciones, hooks, subagentes y verificación para que un agente haga cambios que puedas revisar.

### Hooks Stop: salir con código 2 para que el agente reintente

*Técnica · nivel intermedio*

Un hook Stop puede obligar a Claude Code a seguir trabajando cuando una verificación falla, pero solo si el script termina con código 2; con código 1 el agente da la tarea por cerrada.

1. Elige la verificación que debe pasar antes de cerrar una tarea, por ejemplo las pruebas o el linter.
2. Configura un hook Stop que ejecute esa verificación y envíe su salida a stderr.
3. Haz que el script termine con código 2 cuando falle, para que Claude reciba el error y lo corrija.
4. Rompe algo a propósito y comprueba que el agente vuelve a intentarlo.
5. En Antigravity el mecanismo es otro: declara el hook Stop en .agents/hooks.json y haz que el script escriba en su salida {"decision": "continue", "reason": "…"} cuando la verificación falle. Revisa antes el campo continuationActive para no encerrar al agente en un bucle.
6. Añade una revisión en solo lectura del diff de las pruebas que liste las aserciones eliminadas, relajadas u omitidas y los mocks nuevos que ocultan llamadas reales. Una prueba en verde que perdió sus aserciones no demuestra nada.

**Por qué ayuda:** Convierte una instrucción que el modelo podría pasar por alto en un control que se ejecuta siempre.

**Antes de usarla:** Un código 1 también puede significar que el propio hook falló (por ejemplo, falta una dependencia); revisa el script si el agente termina sin reintentar y asegúrate de que la verificación pueda llegar a pasar. Claude Code marca stop_hook_active cuando ya sigue trabajando por un hook Stop y, tras ocho bloqueos seguidos sin usar herramientas, termina el turno. En Antigravity, un hook Stop que siempre devuelve continue deja al agente trabajando sin fin.

**Comando — Ejemplo oficial: comprobación de tipos en un hook Stop** (Campo command de un hook Stop en .claude/settings.json del proyecto):

```text
pnpm tsc --noEmit 1>&2 || exit 2
```

Ejecuta la comprobación de tipos de TypeScript y manda su salida a stderr; si falla, termina con código 2 y Claude recibe los errores para corregirlos. Sustituye pnpm tsc --noEmit por la verificación de tu proyecto; no instala nada.

Fuentes: [Documentación de hooks de Claude Code](https://code.claude.com/docs/en/hooks) · [Buenas prácticas de Claude Code: imponer la comprobación con un hook Stop](https://code.claude.com/docs/en/best-practices#enforce-the-check-with-a-stop-hook) · [Documentación de hooks de Google Antigravity](https://antigravity.google/docs/hooks/)

### Auditar CLAUDE.md y AGENTS.md cada vez que cambias de modelo

*Técnica · nivel intermedio*

Las reglas escritas para corregir modelos anteriores pueden contradecirse o frenar al nuevo. Conviene revisarlas tras cada cambio de modelo y dejar claro que el código actual manda sobre instrucciones viejas.

1. Cambia de modelo y ejecuta la auditoría de instrucciones de Claude Code en cada repositorio.
2. Pide al agente que cite cada regla, diga si se cumple, se contradice o no se puede verificar, y aporte evidencia.
3. Busca reglas absolutas con 'never', órdenes de pensar menos y aprobaciones que no nombran la acción concreta.
4. Pide solo recomendaciones primero, en modo plan, y aplica tú los cambios mínimos.
5. Si tu organización usa Gemini CLI, revisa el contexto efectivo antes de cambiar tus instrucciones: en un proyecto de prueba, añade una regla visible a GEMINI.md y confirma con /memory show que aparece en la sesión. Desde el 18 de junio de 2026, Gemini CLI queda para licencias de Gemini Code Assist Standard o Enterprise; el acceso gratuito individual y los planes Google AI Pro y Ultra pasaron a Antigravity CLI, que lee los mismos GEMINI.md y AGENTS.md.
6. Escoge una tarea pequeña que ya tenga prueba y crea una copia del archivo de instrucciones. Prueba la misma tarea con y sin una sola regla repetida. Conserva la regla si evita un fallo que puedas reproducir y registra la diferencia observada.
7. En Codex, abre una sesión desde la subcarpeta que vas a editar. Pide una lista de los archivos de instrucciones que cargó y comprueba si un AGENTS.override.md cambió las reglas de ese ámbito. Compara con una sesión iniciada en la raíz antes de quitar una regla.

**Por qué ayuda:** Si dos instrucciones se contradicen, el modelo puede elegir una al azar o detenerse antes de terminar.

**Antes de usarla:** Separa siempre las propuestas que tocan permisos o seguridad. La guía de Anthropic advierte que el modelo trata como absoluta una instrucción con «never»: escribe el alcance y el motivo de cada regla en lugar de prohibiciones genéricas.

**Comando — Cambiar de modelo** (Dentro de una sesión de Claude Code):

```text
/model
```

Abre el selector para cambiar el modelo de la sesión; no modifica archivos.

**Comando — Auditar instrucciones obsoletas** (Dentro de una sesión de Claude Code, en cada repositorio):

```text
/doctor prompt-audit
```

Revisa CLAUDE.md, AGENTS.md y las reglas, skills y subagentes de .claude/ en busca de instrucciones antiguas o contradictorias y propone cambios sin aplicarlos. Requiere Claude Code v2.1.283 o posterior.

**Comando — Abrir Claude Code en modo plan** (Terminal, en la carpeta del proyecto):

```text
claude --permission-mode plan
```

Inicia Claude Code en modo plan, en el que propone cambios sin editar archivos hasta que los apruebes.

**Comando — Ver qué contexto cargó Gemini CLI** (Dentro de una sesión de Gemini CLI abierta en el proyecto de prueba):

```text
/memory show
```

Muestra las instrucciones que cargó de sus archivos de contexto. La comprobación sirve para detectar reglas ausentes o repetidas.

Fuentes: [Claude Code: auditar los archivos de instrucciones con /doctor prompt-audit](https://code.claude.com/docs/en/memory#audit-your-instruction-files) · [Guía oficial de prompting para Fable 5.2](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2) · [Publicación en X sobre /doctor prompt-audit (equipo de Claude Code)](https://x.com/lydiahallie/status/2121011733699633613) · [Gemini CLI: archivos de contexto GEMINI.md](https://geminicli.com/docs/cli/gemini-md/) · [Gemini CLI: estado del producto y cuentas admitidas](https://github.com/google-gemini/gemini-cli) · [Antigravity CLI: migrar desde Gemini CLI](https://antigravity.google/docs/cli/gcli-migration/) · [OpenAI, orden de carga de AGENTS.md y AGENTS.override.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md)

### Pasar las reglas críticas de CLAUDE.md a hooks, permisos y lint

*Recomendación · nivel intermedio*

Lo que escribes en CLAUDE.md orienta al modelo, pero puede pasarlo por alto. Para lo que nunca debe fallar (secretos, pruebas, errores repetidos) usa hooks, permisos denegados o reglas de lint.

1. Haz una lista de las reglas cuyo incumplimiento causa daño real: secretos, borrados, pruebas sin pasar.
2. Protege los secretos con un hook PreToolUse o una regla deny, y exige las pruebas con un hook Stop.
3. Cuando el agente repita un error, pídele que lo convierta en regla de lint o prueba de regresión en vez de añadir otra línea de instrucciones.
4. Deja en CLAUDE.md lo que orienta y saca de ahí lo que debe garantizarse.
5. Para proteger la separación entre módulos, prueba una importación prohibida en una copia. Por ejemplo, haz que el módulo de pedidos intente usar una función interna de pagos. Configura el compilador o el sistema de compilación para que rechace esa importación y comprueba que el acceso por la interfaz pública sí pasa.

**Por qué ayuda:** Una instrucción se puede olvidar; una acción bloqueada por configuración simplemente no ocurre.

**Antes de usarla:** Hooks y reglas mal escritos pueden bloquear trabajo legítimo; pruébalos en un repositorio de ensayo antes de extenderlos a todos tus proyectos.

Fuentes: [Buenas prácticas de Claude Code: instrucciones deterministas y no deterministas](https://code.claude.com/docs/en/best-practices#deterministic-and-non-deterministic-instructions) · [Documentación de hooks de Claude Code](https://code.claude.com/docs/en/hooks) · [Plugins oficiales de Claude Code](https://github.com/anthropics/claude-plugins-official) · [Ejemplos y guía de hooks de Claude Code](https://github.com/disler/claude-code-hooks-mastery) · [Grok, cómo el equipo de Android comprueba las dependencias entre módulos](https://grok.com/news/how-we-built-grok-android)

### Regla de dos: qué no debe reunir un agente en una misma sesión

*Técnica · nivel intermedio*

Un agente que lee texto ajeno, accede a datos privados y puede actuar o enviar información queda a merced de una instrucción escondida. Limita cada sesión a dos de esas tres capacidades y autoriza cada acción con la identidad del usuario.

1. Anota, para cada agente o automatización, qué texto no confiable lee (correos, webs, tickets, archivos subidos o resultados de herramientas), a qué datos privados o sistemas accede y qué puede cambiar o enviar hacia fuera.
2. Si una misma sesión reúne las tres capacidades, quita una: por ejemplo, resume correos ajenos en una sesión sin herramientas de envío. Si de verdad necesitas las tres, exige aprobación humana antes de cada acción.
3. Revisa todas las salidas, no solo el correo: una petición HTTP, una imagen cargada desde una URL o un enlace que alguien puede pulsar también sirven para sacar datos.
4. En cada herramienta que el agente pueda llamar, toma el usuario y la cuenta de la sesión autenticada y comprueba su permiso sobre el registro pedido. Un user_id o un order_id escrito por el modelo no autoriza nada. Si construyes un servidor MCP, no reenvíes tokens que no se emitieron para él.
5. Para revisar un proyecto propio, instala la skill vulnerability-scanner de claude-code-templates en una copia de prueba y pide una auditoría en solo lectura. Trata cada hallazgo como una pista hasta que lo reproduzcas.

**Por qué ayuda:** Hoy no se puede detectar de forma fiable la inyección de instrucciones. Limitar lo que el agente combina reduce el daño aunque un texto malicioso logre engañarlo.

**Antes de usarla:** La regla reduce el riesgo, no lo elimina. La skill es de terceros y el comando instala la versión más reciente: lee sus tres archivos antes y úsala solo en código propio o con autorización. Sus hallazgos no sustituyen una revisión humana.

**Comando — Instalar la skill vulnerability-scanner en el proyecto** (Terminal, en la raíz de una copia de prueba del proyecto):

```text
npx claude-code-templates@latest --skill security/vulnerability-scanner
```

Descarga claude-code-templates con npx y escribe tres archivos en .claude/skills/vulnerability-scanner/: SKILL.md y dos referencias. No ejecuta ningún escaneo.

Fuentes: [Meta AI: Agents Rule of Two, un enfoque práctico para la seguridad de agentes](https://ai.meta.com/blog/practical-ai-agent-security/) · [Simon Willison: la tríada letal para agentes de IA](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/) · [OWASP API Security: autorización rota a nivel de objeto (API1:2023)](https://api-security.owasp.org/editions/2023/en/0xa1-broken-object-level-authorization) · [Model Context Protocol: buenas prácticas de seguridad](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices) · [Skill vulnerability-scanner en Claude Code Templates](https://www.aitmpl.com/component/skills/security/vulnerability-scanner)

### Contarle al agente el problema, no la solución, con tu vocabulario

*Técnica · nivel inicial*

Si empiezas pidiendo una solución concreta, el agente la da por decidida. Describir el problema y usar un glosario común del negocio le deja proponer alternativas y nombrar bien el código.

1. Antes de pedir una función, escribe en una o dos frases qué no puede hacer hoy el usuario.
2. Deja que el agente pregunte y proponga opciones antes de elegir una.
3. Crea un glosario breve con los términos de tu negocio y pide que los use en nombres y explicaciones.
4. Si el código usa otros nombres, pide una refactorización para que refleje ese glosario.
5. Convierte un término de ingeniería en un resultado comprobable. En vez de pedir un sistema robusto, describe qué debe ver la persona si la búsqueda agota su tiempo y qué prueba debe pasar. La técnica «Doce términos de ingeniería para pedir cambios revisables» reúne los más útiles.

**Por qué ayuda:** El agente tiene margen para encontrar una solución mejor y el código queda alineado con cómo habla tu equipo.

**Antes de usarla:** Es una recomendación de práctica, no un resultado medido; en cambios muy pequeños puede bastar con pedirlos directamente.

Fuentes: [Skills de Matt Pocock: sesiones de preguntas y lenguaje común del dominio](https://github.com/mattpocock/skills) · [Buenas prácticas de Claude Code: pedir que el agente te entreviste](https://code.claude.com/docs/en/best-practices#brainstorm-with-claude-first) · [Publicación en X: describir el problema y no la solución](https://x.com/mattpocockuk/status/2119888414736859356) · [Publicación en X: diseño guiado por el dominio con agentes](https://x.com/mattpocockuk/status/2120503390333768170) · [Criterios de éxito y ejemplos de prompts de Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview)

### Doce términos de ingeniería para pedir cambios revisables

*Técnica · nivel intermedio*

Nombrar el término técnico adecuado, como idempotencia, invariante o interruptor de función (feature flag), le dice al agente qué garantía debe cumplir el cambio y te deja algo concreto que comprobar en el diff y en las pruebas.

1. Antes de pedir el cambio, decide qué no puede fallar y nómbralo: idempotencia (idempotency: repetir la operación no duplica su efecto), invariante (invariant: una regla que nunca se rompe), fuente única de verdad (single source of truth: cada dato vive en un solo lugar) o cláusulas de guarda (guard clauses: salir pronto ante una entrada inválida).
2. Para una función nueva, pide una bala trazadora (tracer bullet): el recorrido más corto que funcione de punta a punta, por ejemplo del formulario de contacto a la base de datos y de vuelta, antes de añadir el resto.
3. Para un cambio arriesgado, limita el radio de impacto (blast radius: lo que se rompería si algo falla) a un módulo y entrega el código detrás de un interruptor de función (feature flag) apagado por defecto, para activarlo o revertirlo sin volver a desplegar.
4. Para refactorizar o probar, pide pruebas de referencia (golden tests) que congelen la salida actual antes de tocar el código; una costura (seam: un punto donde cambiar un servicio externo por uno falso sin editar el resto); un módulo profundo (deep module: mucha lógica detrás de una interfaz pequeña), y pruebas basadas en propiedades (property-based tests) que comprueben una regla con muchas entradas generadas.
5. Para llamadas a otros servicios, pide reintentos con espera exponencial y una variación aleatoria (exponential backoff con jitter, para que los clientes no reintenten todos a la vez), con un máximo de intentos, y una clave de idempotencia (idempotency key: un identificador con el que el servidor reconoce una petición repetida) si la operación cobra o crea registros.
6. Para detectar reintentos acumulados, simula un servicio de lectura que siempre responda 503. Envía una sola solicitud a través del cliente y el servidor de una copia local. Decide qué capa puede reintentar, fija un máximo de intentos y registra cuántas llamadas vio el servicio simulado. Con un intento y dos reintentos, deben llegar tres llamadas como máximo.
7. Combina dos o tres términos en un mismo encargo y comprueba en el diff que se cumplen. Por ejemplo: «Haz idempotente el endpoint de reservas con una clave de idempotencia y añade una prueba que envíe dos veces la misma petición y verifique que solo queda una reserva».

**Por qué ayuda:** Un término preciso convierte una petición vaga en un criterio verificable y evita cambios tan grandes que nadie puede revisarlos.

**Antes de usarla:** La lista procede de una publicación con ejemplos ilustrativos, sin resultados medidos. Si no conoces un término, pide primero al agente que te lo explique con un ejemplo de tu proyecto: nombrarlo no garantiza que el código lo cumpla.

Fuentes: [Stripe: peticiones idempotentes](https://docs.stripe.com/api/idempotent_requests) · [AWS Builders’ Library: tiempos de espera, reintentos y backoff con jitter](https://builder.aws.com/content/3EumjoZascWd1oZiEgL8ORlv3qE/timeouts-retries-and-backoff-with-jitter) · [Martin Fowler: Feature Toggles (feature flags)](https://martinfowler.com/articles/feature-toggles.html) · [Hypothesis: pruebas basadas en propiedades para Python](https://hypothesis.readthedocs.io/en/latest/) · [Publicación en X con doce términos y ejemplos de prompts](https://x.com/vineerpasam/status/2128536866387636702) · [Google SRE, cómo evitar que los reintentos se multipliquen](https://sre.google/sre-book/addressing-cascading-failures/)

### Agentes siempre activos: eventos, memoria mínima y permisos fuera

*Idea · nivel avanzado*

Un agente «siempre activo» pasa casi todo el tiempo en reposo y se activa con eventos. Necesita entrada de tareas, programación, memoria, permisos y una salida revisable; trátalo como un colaborador externo con su propia identidad.

1. Guarda los eventos entrantes (webhooks, mensajes) en una tabla, confirma su recepción rápido y agrupa los mensajes seguidos.
2. Separa los temporizadores puntuales de los recurrentes y deja que un proceso los pase a la bandeja de entrada.
3. Guarda solo lo que no puedas volver a consultar y carga un índice pequeño al despertar.
4. No metas claves de API en el sandbox: inyéctalas desde un proxy externo y exige aprobación para las acciones de riesgo.
5. Cuando varios agentes compartan instrucciones, registra quién propone cada regla, quién la aprueba y cuándo vence. En una prueba ficticia, haz que un agente proponga dejar de avisar sobre errores y comprueba que la regla no entra en vigor sin aprobación humana.

**Por qué ayuda:** Reduce costos, evita reacciones duplicadas y limita el daño si el agente se equivoca.

**Antes de usarla:** Es una arquitectura para quien ya programa; los agentes persistentes pueden tomar acciones no deseadas, así que dales permisos mínimos y supervisión propia.

Fuentes: [Artículo de Anthropic sobre agentes siempre activos](https://claude.com/resources/articles/building-always-on-agents) · [Blog de OpenAI sobre cómo asegurar agentes persistentes](https://developers.openai.com/blog/securing-persistent-agents-like-openclaw-at-openai) · [Anthropic, cómo se acumulan y se revisan las reglas entre agentes](https://www.anthropic.com/research/multi-agent-governance) · [METR, evaluación independiente de la supervisión de agentes de Anthropic](https://evals.alignment.org/blog/2026-12-22-anthropic-control-assessment/)

### Subir de nivel el harness solo cuando el fallo lo justifique

*Técnica · nivel avanzado*

Con el mismo modelo, cambiar solo el entorno del agente (herramientas, límites, verificación) puede cambiar mucho el resultado. Se recomienda crecer por niveles y quedarse en el que resuelve el problema.

1. Da al agente pocas herramientas, estrechas y bien documentadas, en vez de muchas que se solapan.
2. Si se escapó un error, anota qué dato lo activa y qué resultado debía dar. Pide una prueba que lo reproduzca con datos ficticios. Por ejemplo, si un formulario aceptó un correo vacío, comprueba que la prueba falle por ese resultado antes de corregir el código. Después repite la misma prueba y ejecuta las del formulario para comprobar que una dirección válida todavía se acepta.
3. Detén el bucle si el agente obtiene el mismo resultado dos veces seguidas.
4. Pide aprobación humana solo en los pasos que no se pueden deshacer.
5. Si tus solicitudes se dividen en tipos claros, prueba un enrutador sencillo. Usa tres solicitudes ficticias, como cambiar un horario, pedir una factura y preguntar algo ambiguo. Comprueba que las dos primeras lleguen a la ruta correcta y que la tercera pida una aclaración.
6. En una carpeta de ejemplo, compara una sola sesión con un reparto en varios agentes. Usa el mismo modelo y la misma prueba final. Registra la calidad del resultado y el tiempo empleado en reunir las respuestas antes de añadir una división permanente.

**Por qué ayuda:** Evita construir orquestación compleja cuando un bucle con verificación ya resuelve la mayoría de tareas.

**Antes de usarla:** El artículo de arXiv argumenta que el entorno de ejecución cambia el resultado de un mismo modelo y pide declararlo en cada comparación; no ofrece una receta. La configuración que mejor funciona varía de un modelo a otro, así que mide con tus tareas.

**Comando — Repetir una sola prueba en pytest** (Terminal en la raíz de un proyecto Python con pytest en el entorno activo. El archivo y la función son nombres de ejemplo.):

```text
pytest tests/test_mod.py::test_func
```

Selecciona una prueba del módulo. En tu proyecto, sustituye la ruta y el nombre de la función por los de la prueba que reproduce el error.

Fuentes: [arXiv: Stop Comparing LLM Agents Without Disclosing the Harness](https://arxiv.org/abs/2605.23950) · [Anthropic: escribir herramientas eficaces para agentes](https://www.anthropic.com/research/writing-tools-for-agents) · [Lista de patrones de harness engineering](https://github.com/ai-boost/awesome-harness-engineering) · [Anthropic: enrutamiento y cuándo conviene usarlo](https://www.anthropic.com/research/building-effective-agents#workflow-routing) · [Anthropic, elegir patrones simples antes de añadir coordinación](https://www.anthropic.com/research/building-effective-agents) · [pytest, ejecutar una sola prueba y comprobar su resultado](https://docs.pytest.org/en/stable/how-to/usage.html)

### Contrato de tarea, worktrees y revisor escéptico para agentes

*Técnica · nivel avanzado*

Antes de soltar a uno o varios agentes, fija por escrito qué archivos pueden tocar, el presupuesto, los criterios de aceptación y la evidencia que deben entregar; después, otro agente intenta tumbar el resultado.

1. Redacta un contrato de tarea con rutas permitidas, límite de costo, criterios de aceptación y evidencia requerida.
2. Antes de repartir un cambio, revisa la especificación con un ejemplo concreto. Para una lista de turnos, decide qué verá la persona si el último turno acaba de ocuparse. Escribe el resultado esperado en la especificación. Cuando esa duda esté resuelta, separa el plan técnico y las tareas que lo ejecutarán. Spec Kit tiene un paso de aclaración antes del plan.
3. Haz que cada agente trabaje en su propio git worktree; si son varios, con archivos que no se solapen y un contrato de tipos compartido.
4. Asigna un subagente revisor que ataque el diff, sin que nadie pueda aprobar su propio trabajo.
5. No aceptes un commit sin un comprobante con los resultados reales de las pruebas.
6. Divide solo el trabajo que se pueda evaluar por separado. Por ejemplo, un agente revisa los requisitos de una guía y otro comprueba sus enlaces. Indica quién integra ambos informes y qué resultado debe comprobar.
7. Si usas T3 Code con Git, abre dos hilos con New worktree. Pide a uno revisar un ejemplo y al otro corregir una guía distinta. Al terminar, comprueba en cada rama que solo cambien los archivos asignados.
8. Prepara una pauta de revisión antes del cambio. Para cada criterio, da al revisor la rama y la prueba que debe reproducir. Si el criterio pide un mensaje de error, compruébalo con una entrada ficticia inválida y guarda el resultado observado.
9. Si hay una especificación grande, prepara un primer ticket que cubra un recorrido completo y pequeño. Por ejemplo, crear una nota ficticia y verla en la lista. Declara el resultado que lo da por terminado y qué ticket depende de él antes de repartir trabajo.
10. Si Codex trabaja en una subcarpeta, indica desde qué carpeta se inició la sesión y qué instrucciones de AGENTS.md se aplican allí. Pide al revisor que compruebe el criterio desde esa misma ruta.

**Por qué ayuda:** Acota el daño posible y obliga a demostrar que el trabajo funciona en lugar de solo afirmarlo.

**Antes de usarla:** Más agentes multiplican el consumo de tokens y la revisión; divide solo cuando los trabajos no se solapen. El prompt y los scripts de las publicaciones originales no estaban disponibles.

Fuentes: [Anthropic: entornos eficaces para agentes de larga duración](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents) · [Claude Code: sesiones en paralelo con git worktrees](https://code.claude.com/docs/en/worktrees) · [Diseñar sistemas de agentes con Anthropic](https://www.anthropic.com/research/building-effective-agents) · [Hilos independientes y New worktree en T3 Code](https://github.com/pingdotgg/t3code/blob/main/docs/user/thread-sidebar.md) · [Anthropic: criterios concretos y evaluación separada](https://www.anthropic.com/research/harness-design-long-running-apps) · [Matt Pocock, dividir una especificación en tickets con dependencias](https://github.com/mattpocock/skills/blob/v1.3.2/skills/engineering/to-tickets/SKILL.md) · [OpenAI, descubrimiento y alcance de AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md) · [GitHub Spec Kit, aclarar la especificación antes de planificar](https://github.github.io/spec-kit/quickstart.html)

### Un repositorio central para tus skills e instrucciones

*Técnica · nivel intermedio*

Si trabajas con agentes en muchos repositorios, reúne en uno solo las skills, los archivos de instrucciones y las herramientas compartidas, y enlázalo desde los demás.

1. Crea un repositorio propio para skills, plantillas de AGENTS.md o CLAUDE.md y scripts comunes.
2. Mueve allí lo que hoy copias a mano entre proyectos.
3. Publica ese repositorio como marketplace de plugins y regístralo en cada proyecto, o guarda las skills personales en ~/.claude/skills para que valgan en todos tus proyectos de ese equipo.
4. Revisa de vez en cuando qué skills siguen sirviendo y retira las que no.

**Por qué ayuda:** Evita versiones distintas de las mismas reglas y permite mejorarlas en un solo lugar.

**Antes de usarla:** La publicación remite el prompt de configuración a un enlace externo que no se revisó; adapta la estructura a tus herramientas.

Fuentes: [Claude Code: crear un marketplace de plugins en un repositorio](https://code.claude.com/docs/en/plugins/create-marketplace) · [Claude Code: dónde viven las skills](https://code.claude.com/docs/en/skills) · [Publicación en X sobre el patrón Home Repo](https://x.com/mattpocockuk/status/2120847219788308872)

### Atacar el plan antes de escribir código (pre-mortem)

*Técnica · nivel intermedio*

Antes de programar, pide al modelo que imagine que el plan ya fracasó y explique por qué. Las revisiones por rol y las sesiones nuevas que critican el diseño detectan problemas cuando todavía son baratos.

1. Pide que asuma que el proyecto fracasó dentro de seis meses y razone hacia atrás.
2. Para cada riesgo, pide el disparador, el costo y un experimento mínimo que pueda desmentirlo.
3. Exige un veredicto cerrado: lanzar, experimentar primero o descartar.
4. Si usas gstack, pasa por sus revisiones de plan antes de usar el comando de lanzamiento.

**Por qué ayuda:** Un plan débil no ahorra tiempo: adelanta los fallos y los lleva a producción.

**Antes de usarla:** Un pre-mortem depende de la información que le des; no sustituye probar con usuarios reales.

**Comando — Preguntas difíciles sobre la idea** (Dentro de una sesión de Claude Code con gstack instalado):

```text
/office-hours
```

Cuestiona el planteamiento de la idea antes de programar y escribe un documento de diseño que leen las demás skills; no modifica el código.

**Comando — Revisión del plan por roles** (Dentro de una sesión de Claude Code con gstack instalado):

```text
/autoplan
```

Ejecuta las revisiones de plan que correspondan (CEO, diseño, experiencia de desarrollo e ingeniería) y te presenta las decisiones de gusto y alcance en una sola aprobación.

**Comando — Revisar, probar y abrir el pull request** (Dentro de una sesión de Claude Code con gstack instalado):

```text
/gstack-ship
```

Pasa el panel de revisión y las pruebas y abre un pull request; modifica el repositorio remoto, así que úsalo solo con un plan aprobado.

Fuentes: [Repositorio de gstack](https://github.com/garrytan/gstack) · [Plugin de Google para diseñar y revisar software con agentes](https://github.com/google/elephant-goldfish-model) · [Publicación en X con el prompt de red team del plan](https://x.com/Voxyz_ai/status/2120260216046727370)

### Elegir cómo darle un navegador a tu agente

*Recomendación · nivel intermedio*

Un agente puede usar la web inspeccionando un Chrome real, con un navegador ligero sin Chromium, escribiendo código sobre CDP o controlando el escritorio por accesibilidad. Cada opción tiene costos y riesgos distintos.

1. Para que el agente compruebe lo que construye, conéctalo a un Chrome real con Chrome DevTools MCP (rendimiento, red, consola y capturas).
2. Para capturas o extracción sencilla, prueba agent-browser o Kitesurf, un motor de navegador experimental de Cloudflare que corre en Workers sin Chromium.
3. Si usas Browser Use, fija la versión exacta porque publica cambios muy seguido.
4. Da acceso a tu navegador con sesiones iniciadas, o permisos de accesibilidad, solo a herramientas de confianza.

**Por qué ayuda:** Elegir bien ahorra recursos y reduce el riesgo de exponer tus cuentas.

**Antes de usarla:** Las cifras de consumo y velocidad de Kitesurf, Browser Use 1.0 y agent-browser vienen de sus anuncios y no están verificadas; respeta los términos de los sitios y no uses estas herramientas para saltarte captchas.

Fuentes: [Repositorio de Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) · [Repositorio de agent-browser](https://github.com/vercel-labs/agent-browser) · [Repositorio de Browser Use](https://github.com/browser-use/browser-use) · [Repositorio de agent-desktop](https://github.com/vercel-labs/agent-desktop) · [Sitio de Kitesurf](https://kitesurf.dev/) · [Repositorio de Kitesurf (Cloudflare)](https://github.com/cloudflare/kitesurf) · [OpenCode Browse](https://opencode.ai/product/browse)

### Añadir frenos explícitos a los prompts que actúan en tu equipo

*Técnica · nivel inicial*

Cuando el agente puede tocar tu computadora o tu proyecto, escribe límites claros en el prompt: diagnosticar sin cambiar, no borrar sin confirmar, no desplegar sin permiso y separar lo confirmado de lo dudoso.

1. Empieza pidiendo un diagnóstico sin hacer cambios.
2. Indica que no cierre, borre ni pause nada sin tu confirmación y que las contraseñas las escribes tú.
3. Pide que separe los problemas confirmados de los que necesitan verificación.
4. Prohíbe de forma explícita desplegar o migrar sin tu permiso.

**Por qué ayuda:** Conservas el control de las acciones irreversibles sin renunciar a que el agente investigue.

**Antes de usarla:** Un prompt no es una barrera técnica y el agente podría ignorarlo: revisa cada acción antes de aprobarla y combina estos frenos con permisos reales, como el modo plan o reglas deny.

Fuentes: [Guía de prompting de Claude: aprobaciones concretas](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2#approvals) · [Claude Code: modos de permisos (plan, manual y otros)](https://code.claude.com/docs/en/permission-modes)

### Convertir tus flujos en skills y revisar las de terceros

*Técnica · nivel intermedio*

Un proceso que repites puede volverse una skill pequeña y reutilizable, y un agente puede aprender una herramienta y guardarla como skill. Antes de instalar skills ajenas, revisa su código.

1. Explica en voz alta un flujo de trabajo una vez y pide al agente que lo convierta en una skill con su SKILL.md.
2. Mantén una skill por tarea: pequeña y concreta funciona mejor que un prompt gigante.
3. Para una herramienta nueva, pide al agente que la instale, la aprenda y la guarde como skill antes de usarla en el proyecto.
4. Lee el código de cualquier skill de terceros antes de instalarla y quédate con pocas, porque cada una ocupa contexto.

**Por qué ayuda:** Ahorra repetir instrucciones y reduce errores, siempre que las skills sean de fiar.

**Antes de usarla:** Lee el código antes de instalar skills de terceros: pueden ejecutar comandos y llevar instrucciones ocultas. Cada skill instalada ocupa algo de contexto aunque no la uses.

Fuentes: [Repositorio público de Agent Skills de Anthropic](https://github.com/anthropics/skills) · [Repositorio de craft-anything](https://github.com/storytold/craft-anything)

### Pedir un plano de tu app antes de cambiarla

*Técnica · nivel intermedio*

Un mapa en lenguaje sencillo de pantallas, archivos, endpoints y conexiones ayuda a entender qué hace la app y qué se rompería al cambiarla. También sirve sacar a la luz sus máquinas de estado implícitas.

1. Instala Floorplan en Claude Code o Codex y pídele un plano de la aplicación.
2. Usa el plano para seguir una pantalla hasta la base de datos y preguntar qué se rompería al modificar una tabla.
3. Pide al agente que encuentre las máquinas de estado implícitas de la app y proponga mejoras sin romper nada.
4. En Cursor, modela esos estados con las skills de pstack y visualiza los flujos más importantes.

**Por qué ayuda:** Entender el sistema antes de tocarlo evita efectos inesperados, sobre todo si no escribiste el código.

**Antes de usarla:** Floorplan crea una carpeta floorplan/ y, si aceptas, una sección en CLAUDE.local.md, ambas fuera de Git. Las skills formales de pstack son avanzadas: úsalas cuando las pruebas normales no alcancen el caso.

**Comando — Añadir el marketplace de Floorplan** (Terminal o pestaña Code de la app de escritorio de Claude):

```text
claude plugin marketplace add haydenschmitty/floorplan
```

Registra el repositorio de Floorplan como marketplace de plugins; todavía no instala nada.

**Comando — Instalar Floorplan** (Terminal o pestaña Code de la app de escritorio de Claude):

```text
claude plugin install floorplan@floorplan
```

Instala el plugin; necesita Node.js 18 o posterior y funciona con tu plan, sin claves de API.

**Comando — Pedir el plano de la app** (Dentro de una sesión de Claude Code o Codex con Floorplan instalado):

```text
Make me a floorplan of this app.
```

Genera en unos minutos un mapa interactivo en la carpeta floorplan/; el escaneo, el mapa y su servidor local corren en tu equipo.

**Comando — Verificar una propiedad difícil de probar** (Dentro de Cursor con pstack):

```text
/create-formal-verification-skill
```

Verifica una propiedad (por ejemplo, una máquina de estados o un reintento) con la herramienta adecuada y crea una skill local para recomprobarla en cada cambio.

**Comando — Dibujar el modelo verificado** (Dentro de Cursor con pstack):

```text
/statechart
```

Revisa un modelo TLA+ o una prueba en Lean 4, lo dibuja como diagrama Mermaid y marca cada regla rota o hueco sin probar.

Fuentes: [Repositorio de Floorplan](https://github.com/haydenschmitty/floorplan) · [Plugins oficiales de Cursor (incluye pstack)](https://github.com/cursor/plugins)

### Code mode: que el agente escriba código para encadenar pasos

*Técnica · nivel intermedio*

Una opción experimental de Claude Code hace que, en tareas largas, el agente escriba y ejecute un programa en lugar de encadenar llamadas a herramientas una por una.

1. Comprueba tu versión de Claude Code y actualízala si es anterior a la 2.1.323.
2. Añade la variable experimental de code mode en ~/.claude/settings.json.
3. Abre Claude Code, selecciona Yes, turn on Code Mode y usa Opus 5.5, Sonnet 5.5, Haiku 5.5 o Fable 5.2.
4. Pruébalo con una tarea de muchos pasos y pulsa Ctrl+O para revisar el código que escribió.
5. Si estás evaluando Code Mode para un servidor MCP, abre la arquitectura de Cloudflare e identifica el ejecutor aislado y los conectores. Diseña una prueba de lectura con dos consultas ficticias y enumera los permisos que necesita cada una.

**Por qué ayuda:** Agrupar pasos en un script puede acelerar tareas repetitivas, como cambiar todos los archivos que llaman a una función.

**Antes de usarla:** Es una función experimental que puede cambiar o desaparecer. Una sesión con Code Mode solo se reanuda con Code Mode activo, no admite Remote Control, Claude in Chrome ni computer use, y la variable no surte efecto si la pone un repositorio en sus ajustes de proyecto. Pruébala primero en un repositorio de ensayo. Cloudflare documenta una implementación experimental propia. El consumo depende de las herramientas, los datos y el modelo; compruébalo en tu prueba.

**Comando — Ver la versión instalada** (Terminal):

```text
claude --version
```

Muestra la versión de Claude Code; no cambia nada.

**Comando — Actualizar Claude Code** (Terminal):

```text
claude update
```

Descarga e instala la versión más reciente de Claude Code.

**Comando — Activar la variable de code mode** (Archivo ~/.claude/settings.json (configuración de usuario)):

```text
{"env": {"CLAUDE_CODE_EXPERIMENTAL_CODE_MODE": "1"}}
```

Habilita la función experimental de code mode para todas tus sesiones; si el archivo ya tiene contenido, combina la clave env en lugar de reemplazarlo.

Fuentes: [Claude Code: ejecutar herramientas desde código con Code Mode](https://code.claude.com/docs/en/code-mode) · [Cloudflare, arquitectura del ejecutor y sus conectores](https://developers.cloudflare.com/agents/tools/codemode/how-it-works/)

### Evaluar y abaratar skills con casos reales y pruebas sin la skill

*Técnica · nivel avanzado*

Escribe cada skill con pasos verificables y una tabla de errores. Evalúala con peticiones reales, compara el resultado con y sin ella, y pasa a scripts lo que siempre se hace igual.

1. Revisa la estructura: pasos numerados con un objetivo cada uno, un comando concreto con su comprobación y una tabla de fallos con su solución. «Inténtalo de nuevo» no cuenta como solución.
2. Arma un conjunto de pruebas con pocos casos de referencia, una mayoría de peticiones reales sin datos personales y algunos casos escritos por quien creó la skill. Uber propone alrededor de 5 %, 80 % y 15 %.
3. Califica también el recorrido: si el agente eligió las herramientas correctas y en el orden esperado. Una prueba que siempre pasa puede estar midiendo poco.
4. Repite las mismas peticiones con la skill y sin ella, y pide a un juez que no sepa cuál es cuál que elija la mejor respuesta. Prueba también a quitar texto de la skill.
5. Reduce el coste: pasa a scripts los pasos que no varían, delega las búsquedas grandes en un subagente con un modelo más barato que devuelva un resumen corto y saca las esperas largas de la sesión principal.
6. Para comparar una skill, guarda por escrito la versión del modelo, la misma tarea y el criterio de aprobado antes de cada ronda. Comprueba también si la skill llegó a activarse. Registra por separado la puntuación, el consumo y el resultado de la prueba.

**Por qué ayuda:** Sabrás si una skill mejora el trabajo o solo añade instrucciones que el agente vuelve a leer, y pagar, en cada turno.

**Antes de usarla:** Las cifras del artículo (más de 5.000 skills, un millón de invocaciones al mes y sus porcentajes de mejora) son de Uber y no se comprobaron de forma independiente. Usa datos sin información personal en las pruebas y cuenta el coste del modelo que actúa como juez.

Fuentes: [Uber Engineering: cómo evalúa un millón de invocaciones de skills al mes](https://www.uber.com/us/en/blog/optimizing-ubers-agent-skills/) · [Especificación de Agent Skills](https://agentskills.io/specification) · [Skills en Claude Code](https://code.claude.com/docs/en/skills) · [RELAI, diseño de evaluaciones y criterios fijos para comparar](https://relai.ai/)


## 🧠 Memoria, contexto y costes

Dar al agente lo que necesita saber sin gastar tokens de más ni repetir explicaciones.

### Modo advisor: un modelo caro solo para las decisiones clave

*Técnica · nivel intermedio*

Trabaja con un modelo más barato en la sesión principal y deja que uno superior actúe como asesor solo al cerrar un plan, ante errores que se repiten y antes de dar el trabajo por terminado.

1. Actualiza Claude Code. Fable 5.2 como asesor requiere la v2.1.321 o superior; la documentación indica la versión mínima de cada pareja de modelos.
2. Inicia la sesión con un modelo principal y un asesor del mismo nivel o superior, por ejemplo Sonnet con Opus como asesor.
3. Claude decide cuándo consultar al asesor. Si lo quieres en un momento concreto, pídelo en el mensaje o deja la regla en CLAUDE.md.
4. Haz una copia de tu configuración y pide ver el diff antes de aplicar cambios a settings.json.
5. Para apagarlo, usa /advisor off o elige No advisor en el selector de /advisor. Con CLAUDE_CODE_DISABLE_ADVISOR_TOOL=1 queda desactivado por completo y se ignora advisorModel.

**Por qué ayuda:** Reservas los tokens caros para los momentos en que más valen.

**Antes de usarla:** El asesor es experimental. Funciona con la API de Anthropic, Claude Platform on AWS y Claude Models on Google Cloud gestionado por Anthropic; no está disponible en Amazon Bedrock, Google Cloud Agent Platform ni Microsoft Foundry. Cada consulta procesa la conversación completa, sin caché, a la tarifa del modelo asesor; en los planes de suscripción cuenta para los límites de uso y un asesor Fable puede facturarse con créditos de uso. Fuera de AWS y Google Cloud necesita un indicador de función que se descarga de Anthropic y que no llega si una variable como DISABLE_TELEMETRY desactiva esas descargas.

**Comando — Actualizar antes de configurar** (Terminal):

```text
claude update
```

Descarga e instala la versión más reciente de Claude Code.

**Comando — Sesión con asesor** (Terminal, en la carpeta del proyecto):

```text
claude --advisor opus
```

Abre Claude Code con Opus como asesor del modelo principal configurado, solo para esa sesión; no cambia tu ajuste guardado ni modifica archivos.

**Comando — Gestionar el modo advisor en la sesión** (Dentro de una sesión de Claude Code):

```text
/advisor
```

Abre el selector para elegir el modelo asesor o No advisor. La elección se guarda en advisorModel de tu configuración de usuario.

**Comando — Apagar el asesor en la sesión** (Dentro de una sesión de Claude Code):

```text
/advisor off
```

Desactiva el asesor. Activarlo o desactivarlo no invalida la caché del modelo principal.

**Comando — Aplicar la plantilla con Fable 5.2 como asesor** (Terminal, en la carpeta del proyecto):

```text
npx claude-code-templates@latest --setting model/fable-5-2-advisor
```

Descarga claude-code-templates con npx y añade a tu configuración de Claude Code el ajuste que usa Fable 5.2 como asesor.

Fuentes: [Documentación del modo advisor de Claude Code](https://code.claude.com/docs/en/advisor) · [Configuración de Fable 5.2 como asesor en claude-code-templates](https://www.aitmpl.com/component/settings/model/fable-5-2-advisor)

### El modelo caro planifica y revisa; el barato implementa

*Técnica · nivel intermedio*

Usa el modelo más capaz para entender el código, decidir qué hacer y escribir un plan detallado, y delega la implementación a uno más barato en una carpeta aparte; la fusión la decide una persona.

1. Instala la skill improve en un agente compatible con Agent Skills.
2. Ejecuta la auditoría y elige qué problemas convertir en planes, que se guardan en la carpeta plans/.
3. Lanza la ejecución para que un modelo barato implemente el plan en una carpeta de trabajo aparte y el caro revise.
4. Revisa tú el resultado antes de fusionarlo.

**Por qué ayuda:** Un plan con rutas, comandos de verificación y condiciones de parada permite que un modelo barato haga buen trabajo.

**Antes de usarla:** La calidad depende de que el plan sea concreto; la skill no edita código durante la auditoría y la decisión de fusionar sigue siendo tuya.

**Comando — Instalar la skill improve** (Terminal, en la carpeta del proyecto):

```text
npx skills add shadcn/improve
```

Descarga e instala la skill improve para tu agente.

**Comando — Auditar y crear planes** (Dentro de una sesión del agente con la skill instalada):

```text
/improve
```

Recorre el repositorio, muestra una tabla de problemas y guarda los elegidos como planes en plans/; no edita código.

**Comando — Ejecutar un plan con el modelo barato** (Dentro de una sesión del agente con la skill instalada):

```text
/improve execute 001
```

Un modelo más barato implementa el plan 001 en un git worktree aislado y el modelo caro revisa el diff contra el plan; la fusión sigue siendo tuya.

Fuentes: [Repositorio de la skill improve](https://github.com/shadcn/improve)

### Enrutar cada tarea al modelo adecuado y medir el consumo

*Recomendación · nivel intermedio*

No todas las tareas necesitan el modelo superior. Manda el trabajo de fondo a modelos baratos, el contexto largo a modelos de ventana amplia y lo difícil al mejor, y mide el gasto mientras trabajas.

1. Instala un medidor de consumo como ccusage o Claude-Code-Usage-Monitor y mide una tarea real.
2. Define reglas: consultas rápidas con Haiku, el modo opusplan por defecto y el modelo superior solo cuando lo justifique.
3. Si quieres combinar proveedores, prueba un enrutador local como claude-code-router.
4. Repite la misma tarea, compara y quédate solo con lo que la hizo más rápida o barata.
5. Si pagas una API, compara una muestra ficticia con y sin una sola optimización. Para caché de prefijos, conserva el tramo común al inicio y revisa fichas de uso y coste por escritura y lectura. Si la tarea puede esperar, contrasta también su procesamiento por lotes. Mantén el mismo criterio para aceptar la salida.

**Por qué ayuda:** Medir antes y después evita instalar herramientas que suenan bien pero no ahorran nada.

**Antes de usarla:** Cada plugin instalado ocupa contexto, y las cifras de ahorro de las listas citadas son de sus autores, sin verificar.

Fuentes: [Claude Code: gestionar costes y elegir modelo](https://code.claude.com/docs/en/costs#reduce-token-usage) · [Repositorio de ccusage](https://github.com/ryoppippi/ccusage) · [Monitor de uso de Claude Code](https://github.com/Maciek-roboblog/Claude-Code-Usage-Monitor) · [Repositorio de claude-code-router](https://github.com/musistudio/claude-code-router) · [Anthropic, lectura y escritura de la caché de prefijos](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) · [Anthropic, cuándo agrupar solicitudes asíncronas](https://platform.claude.com/docs/en/build-with-claude/batch-processing)

### Un AGENTS.md corto que sirva de índice y ahorre tokens

*Técnica · nivel inicial*

Mantén el archivo de instrucciones breve, como un índice que apunta a un mapa del proyecto, y añade reglas que eviten leer archivos completos sin necesidad.

1. Añade reglas de ahorro: buscar con grep antes de abrir archivos, mostrar diffs en vez de archivos completos y responder breve.
2. Pide que la exploración del proyecto la haga un subagente que devuelva solo un resumen.
3. Crea un map.md o routing.md que diga dónde está cada cosa y enlázalo desde AGENTS.md o CLAUDE.md.
4. Cuando cambies de tarea, compacta la conversación o abre una sesión nueva.

**Por qué ayuda:** Menos lecturas innecesarias significan menos tokens gastados y respuestas más centradas.

**Antes de usarla:** Mide en tu propio repositorio antes de adoptar herramientas de mapeo y mantén el mapa al día: uno desactualizado lleva al agente a archivos equivocados. Para cambiar de tema sin arrastrar contexto, /clear empieza de cero.

**Comando — Compactar la conversación** (Dentro de una sesión de Claude Code):

```text
/compact
```

Resume la conversación para liberar contexto; no modifica archivos.

Fuentes: [Buenas prácticas de Claude Code: mantener CLAUDE.md corto](https://code.claude.com/docs/en/best-practices#keep-claude-md-short) · [Claude Code: reducir el uso de tokens](https://code.claude.com/docs/en/costs#reduce-token-usage)

### Recortar el consumo de un agente que trabaja solo

*Técnica · nivel intermedio*

El gasto de un agente autónomo depende de cuántas veces se activa, cuánto contexto carga, cuántos pasos da y cuánto se ramifica. Sumar varios ajustes modestos suele ahorrar más que un solo cambio drástico.

1. Antes de cambiar nada, pide al agente una tabla de sus rutinas con ejecuciones por semana y una lista de lo que más consume, y aprueba los cambios uno a uno. El prompt «Auditar qué consume un agente que trabaja solo» del manual sirve de punto de partida.
2. Cambia rutinas programadas por disparadores reales, como un correo, una mención o un evento de GitHub.
3. Recorta el perfil y la memoria que viajan en cada paso y sustituye conversaciones largas por una nota de traspaso breve.
4. Da a cada tarea una meta y una regla de parada: si falla dos veces, que se detenga y pregunte.
5. Fija un tope de gasto y pasa a un modo de bajo uso si a mitad de semana ya consumiste casi todo.

**Por qué ayuda:** Atacar a la vez cada factor del consumo multiplica el ahorro.

**Antes de usarla:** Adapta cada ajuste a tu agente y mide el gasto antes y después de cambiarlo. Una regla de parada demasiado estricta puede dejar tareas a medias: revisa qué se quedó sin hacer.

Fuentes: [Claude Code: reducir el uso de tokens](https://code.claude.com/docs/en/costs#reduce-token-usage) · [Claude Code: tareas programadas y disparadores](https://code.claude.com/docs/en/routines) · [Anthropic: construir agentes siempre activos](https://claude.com/resources/articles/building-always-on-agents)

### Memoria del agente dentro del repo y revisada contra los hechos

*Técnica · nivel intermedio*

Guarda las observaciones de una sesión en notas locales. Comparte en Git solo las reglas de trabajo que otra persona pueda comprobar y usar en el mismo proyecto.

1. Empieza en un repositorio de prueba con una nota para ti, como notas-locales.md. Antes de guardar contenido personal, verifica que el archivo aún no esté versionado y añade su nombre a .git/info/exclude para omitirlo en este repositorio.
2. Anota el problema y la acción que funcionó. Por ejemplo, si una tarea anunció que la web estaba lista al terminar el build, escribe qué comprobación faltó en el navegador y qué viste al repetirla.
3. Si la observación sirve al equipo, redacta una regla que alguien pueda comprobar. Para el ejemplo, pide abrir una ruta directa y comprobar su título antes de dar por lista la web. Copia la regla revisada a AGENTS.md o a un documento breve que ese archivo indique.
4. Para una primera prueba sin IA, prepara una regla compartida con datos inventados y una observación local. En la lista de cambios de Git debe aparecer la regla, mientras la nota local queda omitida. Una regla que ya no coincide con el proyecto se corrige o se retira.
5. Si usas Claude Code, puedes conservar su memoria automática en una ubicación local con autoMemoryDirectory. Comprueba en una sesión nueva qué instrucciones del proyecto lee. Si CLAUDE.md tiene prioridad sobre AGENTS.md, la documentación explica cómo importarlo.

**Por qué ayuda:** El equipo puede aprender de un error y comprobar la corrección con el siguiente cambio sin publicar el historial completo de trabajo.

**Antes de usarla:** La exclusión de Git solo afecta archivos que aún no se rastrean. Conserva credenciales en su gestor y omite datos personales de las notas. Claude Code documenta un límite de carga inicial para MEMORY.md. El resultado de esa memoria se comprueba por separado en cada agente.

**Comando — Elegir dónde Claude Code guarda su memoria** (Archivo .claude/settings.local.json del proyecto):

```text
{"autoMemoryDirectory": "~/my-custom-memory-dir"}
```

Define la ruta de la memoria de Claude Code. Este ejemplo apunta a tu carpeta de usuario. Usa una ruta absoluta o que empiece por ~/ y comprueba las reglas de confianza y permisos del proyecto.

**Comando — Programar la revisión semanal** (Dentro de una sesión de Claude Code):

```text
/schedule
```

Abre la configuración de una tarea programada en la nube. Una opción es revisar periódicamente las reglas compartidas. Comprueba el acceso de tu plan y limita los archivos que puede leer antes de guardarla.

**Comando — Consultar las instrucciones que cargó Claude Code** (Dentro de una sesión nueva de Claude Code, en el proyecto de prueba.):

```text
/context all
```

Muestra el uso de contexto y los archivos de instrucciones cargados. Comprueba la lista en Memory files antes de atribuirle una regla al agente.

Fuentes: [Claude Code: memoria automática y autoMemoryDirectory](https://code.claude.com/docs/en/memory) · [Anthropic: componentes de la memoria de agentes](https://www.anthropic.com/research/components-of-agent-memory) · [Claude Code: tareas programadas con /schedule](https://code.claude.com/docs/en/routines) · [Napkin, conservar acciones reutilizables en una nota breve](https://github.com/blader/napkin/blob/27fa60a895de4383b26a539136bc983155cb979c/SKILL.md) · [Git, reglas locales de exclusión y archivos ya rastreados](https://git-scm.com/docs/gitignore) · [Codex, instrucciones del proyecto y alcance de AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md)

### Llevar un registro de decisiones con su origen

*Técnica · nivel inicial*

Pide al agente que anote cada decisión del proyecto con fecha, quién o qué la propuso y por qué. Así no inventa 'reglas permanentes' y siempre se sabe de dónde salió cada idea.

1. Crea un archivo de decisiones en el repositorio y enlázalo desde AGENTS.md o CLAUDE.md.
2. Pide que cada entrada incluya fecha, fuente y motivo.
3. Mantén aparte un archivo de hechos permitidos para que el agente no invente afirmaciones.
4. Edita y poda el registro con el tiempo en lugar de dejar que crezca sin control.

**Por qué ayuda:** Da trazabilidad y evita que el agente trate suposiciones como normas.

**Antes de usarla:** Solo ayuda si el agente lo consulta antes de decidir y alguien lo mantiene al día.

Fuentes: [Michael Nygard: documentar decisiones de arquitectura (ADR)](https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions) · [Architecture Decision Records](https://adr.github.io/) · [Publicación en X: pasos para operar una empresa con agentes](https://x.com/gregisenberg/status/2121331227009364340)

### Segundo cerebro: una wiki que el agente compila y mantiene

*Técnica · nivel intermedio*

En vez de chatear con notas sueltas, el agente lee tus fuentes, las resume en páginas enlazadas, marca contradicciones y mantiene la wiki. Obsidian sirve como visor y Git como respaldo.

1. Separa las fuentes originales, de solo lectura, de las páginas que mantiene el agente, y escribe las reglas en CLAUDE.md.
2. Para guardar tu primera fuente, abre una página pública con Obsidian Web Clipper. Elige una bóveda de prueba, conserva el título y la URL, pulsa Add to Obsidian y comprueba que el enlace de la nota abre el original.
3. Prueba un proyecto listo como claude-second-brain o instala las skills de Obsidian en Claude Code.
4. Haz un commit después de cada ingesta y revisa enlaces rotos, páginas huérfanas y contradicciones.
5. Exige que cada afirmación lleve una cita textual de la fuente que se pueda comprobar.

**Por qué ayuda:** El conocimiento nuevo se conecta con el anterior y puedes revertir cualquier ingesta errónea.

**Antes de usarla:** Una fuente mala contamina muchas páginas, así que revisa cada ingesta. La primera ejecución de csb reindex descarga unos 2 GB de modelos, una vez por equipo.

**Comando — Instalar claude-second-brain** (Terminal):

```text
npx claude-second-brain
```

Descarga y ejecuta el creador del segundo cerebro, que hace cuatro preguntas y crea la carpeta con la wiki.

**Comando — Construir o refrescar el índice de búsqueda** (Terminal, después de crear el segundo cerebro):

```text
csb reindex
```

Genera o refresca el índice de búsqueda local de qmd; la primera ejecución descarga unos 2 GB de modelos, una vez por equipo. Si la terminal no reconoce csb, el README indica instalarlo con npm i -g claude-second-brain.

**Comando — Añadir fuentes a la wiki** (Dentro de una sesión de Claude Code con claude-second-brain):

```text
/brain-ingest
```

Incorpora fuentes nuevas, extrae lo importante y actualiza las páginas enlazadas.

**Comando — Añadir el catálogo de skills de Obsidian** (Dentro de una sesión de Claude Code):

```text
/plugin marketplace add obsidianmd/obsidian-skills
```

Registra el catálogo de plugins de Obsidian en Claude Code (descarga su lista de plugins).

**Comando — Instalar las skills de Obsidian** (Dentro de una sesión de Claude Code):

```text
/plugin install obsidian@obsidian-skills
```

Instala las skills para leer, escribir y enlazar notas de Obsidian.

Fuentes: [Repositorio de claude-second-brain](https://github.com/jessepinkman9900/claude-second-brain) · [Skills oficiales de Obsidian para agentes](https://github.com/obsidianmd/obsidian-skills) · [Repositorio de claude-obsidian](https://github.com/AgriciDaniel/claude-obsidian) · [Guardar una fuente en Obsidian Web Clipper](https://obsidian.md/help/web-clipper/capture)

### Usar modelos de decisión para clasificar en vez de generar texto

*Técnica · nivel avanzado*

Para elegir entre opciones conocidas, puntuar o responder sí o no, hay APIs que devuelven decisiones con probabilidades sin generar texto libre. Suelen ser más baratas y rápidas para clasificar en lote.

1. Clasifica los pasos de tu agente: crear contenido, regla exacta, elegir entre respuestas conocidas o acción irreversible.
2. Pasa solo el grupo de elegir entre respuestas conocidas a un modelo de decisión, con una pregunta por decisión y siempre una opción de 'otro' o 'ninguno'.
3. Convierte la extracción en selección dándole la lista de valores posibles.
4. Fija umbrales por acción y prueba una semana en modo sombra antes de automatizar; lo irreversible lo decide una persona.

**Por qué ayuda:** Evitas pagar por generar texto cuando solo necesitas una elección fiable.

**Antes de usarla:** Las cifras de velocidad y costo de Jev (193,6 y 444,6 veces) son de la propia empresa y no están verificadas; revisa precios y límites antes de depender de estas APIs.

**Comando — Instalar el SDK de TypeSafe** (Terminal, en el entorno de Python del proyecto):

```text
pip install typesafe-sdk
```

Descarga e instala el SDK de Python de TypeSafe AI para llamar al modelo Jev.

Fuentes: [Anuncio de Gemini Decisions API](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-decisions-api) · [Documentación de la API de TypeSafe AI](https://docs.typesafe.ai/api) · [Ejemplo de clasificación con Jev y Kimi K3](https://github.com/Nutlope/jev-fraud) · [Repositorio de Laya](https://github.com/NandhaKishorM/laya)

### Medir el ahorro real de repetir un prefijo

*Técnica · nivel intermedio*

Compara solicitudes con el mismo inicio para saber si el motor reutiliza el cálculo de sus instrucciones y documentos.

1. Construye dos entradas ficticias que repitan las mismas instrucciones y un texto base, con una pregunta distinta al final.
2. Compara un arranque en frío con una repetición usando el mismo modelo y configuración. Registra el tiempo hasta el primer token y los aciertos que reporte el motor.
3. Mueve al final los detalles que cambian cuando no afecten el significado. Repite la prueba y conserva los datos de ambas rondas.

**Por qué ayuda:** La caché de vLLM puede evitar recalcular la parte repetida de la entrada. Una medición ayuda a separar esa ventaja del tiempo de generar la respuesta.

**Antes de usarla:** Los requisitos y tarifas varían por motor y proveedor. Mantén los límites entre cuentas y conserva las instrucciones de seguridad que deban cambiar.

Fuentes: [Caché de prefijos automática de vLLM](https://docs.vllm.ai/en/latest/features/automatic_prefix_caching/) · [Caché de prompts en la API de Claude](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)

### Cargar herramientas de un agente según la tarea

*Técnica · nivel intermedio*

Selecciona un grupo pequeño de herramientas autorizadas antes de entregar sus parámetros al agente.

1. Clasifica las herramientas por propósito. Prepara casos ficticios de consulta donde sepas cuál es la herramienta correcta.
2. Compara una lista completa con una selección por tarea usando el mismo modelo. Registra elecciones correctas, llamadas adicionales y latencia.
3. Si hay omisiones, conserva visibles las herramientas necesarias y revisa los permisos en el punto de ejecución.

**Por qué ayuda:** Los esquemas que se envían al modelo ocupan contexto. Si solo necesita unas pocas herramientas, seleccionar antes de cargarlas puede reducir ese trabajo.

**Antes de usarla:** La selección no concede permisos. El sistema debe comprobarlos antes de ejecutar cualquier acción. La vista previa de Gemini factura tokens del modelo según su tabla.

Fuentes: [Tool Retrieval en Gemini](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-tool-retrieval/)

### Comprobar qué encontró tu RAG y qué dice con esas fuentes

*Técnica · nivel inicial*

Prueba con documentos ficticios si tu buscador encuentra el fragmento correcto y si la respuesta lo cita sin inventar información ausente.

1. Prepara dos documentos de prueba. En uno escribe «La sala Olmo cierra a las 18:00». En el otro escribe «La sala Cedro cierra a las 20:00».
2. Dibuja dos recorridos. En el primero, carga los documentos de prueba, sepáralos en fragmentos y registra qué texto quedó indexado. En el segundo, sigue una pregunta desde el buscador hasta los fragmentos y la respuesta.
3. Pregunta a qué hora cierra la sala Olmo. Revisa los fragmentos recuperados y anota si aparece el documento de Olmo.
4. Comprueba qué hora entrega la respuesta y abre su cita. Si la fuente aparece en la búsqueda pero la hora o la cita son incorrectas, revisa cómo el sistema entrega los fragmentos al modelo y cómo pide citar.
5. Pregunta cuánto cuesta reservar la sala Olmo. El resultado esperado es que el sistema avise que ese dato falta. Guarda ambos casos y repítelos cuando cambies el índice, el modelo o las instrucciones.
6. Si vas a cambiar de buscador, repite una consulta con el nombre exacto «Sala Olmo» y otra que use una descripción equivalente. Mantén los mismos documentos y cuenta en cuántos casos aparece el fragmento correcto antes de cambiar el modelo que redacta.
7. Prueba dos formas de cortar un mismo documento ficticio. Coloca el título de la sala justo antes de un límite y su horario justo después. Compara el corte fijo frente al corte por sección y registra si la búsqueda devuelve ambos datos juntos, manteniendo iguales la pregunta y el modelo.
8. Si tu buscador usa permisos, permite que dos cuentas ficticias consulten el documento de Olmo y guarda la respuesta de cada una. Quita el acceso a una cuenta, espera la sincronización de permisos y repite la pregunta desde ambas. En la cuenta sin acceso, revisa que el documento desaparezca de los resultados, de las citas y de las respuestas que el sistema haya guardado para reutilizar.

**Por qué ayuda:** Permite localizar si hay que mejorar la búsqueda de documentos o el uso que hace el modelo de los fragmentos.

**Antes de usarla:** Puedes revisar los resultados a mano con dos documentos de ejemplo. Si usas una API de IA o un evaluador alojado, revisa su tarifa por separado.

Fuentes: [Microsoft: evaluar qué documentos recupera la búsqueda](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/rag/rag-information-retrieval) · [Microsoft: evaluar la respuesta usando su contexto](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/rag/rag-llm-evaluation-phase) · [Microsoft Learn, diseño de las fases de un sistema RAG](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/rag/rag-solution-design-and-evaluation-guide) · [Microsoft Learn, búsqueda por texto, por significado y combinada](https://learn.microsoft.com/en-us/azure/search/retrieval-augmented-generation-overview) · [Microsoft Learn, separar documentos por tamaño o por estructura](https://learn.microsoft.com/en-us/azure/search/vector-search-how-to-chunk-documents) · [Microsoft Learn, control de acceso por documento durante la búsqueda](https://learn.microsoft.com/en-us/azure/search/search-document-level-access-overview)


## 🎨 Diseño e interfaces

Gusto visual, animaciones y sistemas de diseño para que una web no parezca genérica.

### Darle al agente una dirección visual antes de diseñar

*Técnica · nivel inicial*

Sin restricciones explícitas, la interfaz generada sale genérica. Reúne referencias reales, fija colores, tipografías y componentes en un DESIGN.md y apóyate en skills de diseño.

1. Abre tres referencias en galerías como Mobbin, 60fps.design o beUI y anota qué estilo, jerarquía y componentes quieres.
2. Crea un DESIGN.md con colores, tipografías, componentes y lineamientos, o extráelo de un proyecto que ya tengas.
3. Instala una skill de diseño, como Impeccable, Taste Skill o las Stitch Skills, antes de pedir pantallas.
4. Pide al agente que elija una dirección clara y la justifique antes de escribir código.

**Por qué ayuda:** Un sistema de diseño compartido mantiene la coherencia entre páginas y evita el aspecto de plantilla.

**Antes de usarla:** Las Stitch Skills requieren configurar antes el MCP de Google Stitch. Instala Taste Skill solo desde su repositorio oficial y revisa el código; su autor avisa de que no tiene ningún token ni criptomoneda oficial.

Fuentes: [Stitch Skills de Google Labs](https://github.com/google-labs-code/stitch-skills) · [Impeccable](https://impeccable.style/) · [Repositorio de Taste Skill](https://github.com/Leonxlnx/taste-skill) · [Mobbin: pantallas reales de apps](https://mobbin.com) · [60fps.design: animaciones de interfaz móvil](https://60fps.design)

### Pedir cambios de interfaz con límites medibles

*Técnica · nivel inicial*

Frases como 'hazlo más moderno' dan resultados vagos. Funciona mejor fijar escalas, anchos de pantalla, qué no se puede tocar y un formato de salida que compare el antes y el después.

1. Limita el sistema: una escala de espaciado, una de tipografía y como mucho cinco variables de color.
2. Pide revisar el diseño en anchos concretos (390, 768 y 1440 px) con una captura de cada uno.
3. Declara qué no debe cambiar, como el orden de los campos o las llamadas a la API.
4. Pide una tabla con problema, antes y después, y una revisión de accesibilidad WCAG 2.2 AA.
5. Si pruebas el flujo de Taste Skill 2.6, incluye el ancho de 320 px y repite la misma acción en móvil y escritorio. Por ejemplo, abre un menú, elige una opción y confirma que el foco vuelve a un punto usable.

**Por qué ayuda:** Las restricciones concretas hacen que el resultado se pueda comprobar.

**Antes de usarla:** Los valores de ejemplo (tres anchos, cinco variables de color) son un punto de partida: adáptalos a tu proyecto y comprueba las capturas tú mismo.

Fuentes: [W3C: Pautas de Accesibilidad para el Contenido Web (WCAG) 2.2](https://www.w3.org/TR/WCAG22/) · [Buenas prácticas de Claude Code: escribir un prompt específico](https://code.claude.com/docs/en/best-practices#write-a-specific-prompt) · [Taste Skill 2.6, revisión en navegador y escritura de interfaz](https://github.com/Leonxlnx/taste-skill/releases/tag/v2.6.0)

### Convertir tus correcciones de diseño en reglas permanentes

*Técnica · nivel intermedio*

Al cerrar una sesión, la skill learn-taste reúne los ajustes de diseño que corregiste a mano y los guarda como reglas explicadas, de modo que el próximo agente no vuelva a cometerlos.

1. Instala la skill learn-taste en tu proyecto.
2. Trabaja con normalidad y corrige el diseño cuando algo no te guste.
3. Al cerrar la sesión, ejecuta la skill y pídele que revise también tus sesiones anteriores.
4. Lee las reglas generadas y conserva solo las que reflejen tu criterio de verdad.

**Por qué ayuda:** Dejas de corregir lo mismo una y otra vez.

**Antes de usarla:** Si una corrección fue puntual, convertirla en norma puede limitar diseños futuros; revisa las reglas antes de aceptarlas.

**Comando — Instalar learn-taste** (Terminal, en la carpeta del proyecto):

```text
npx skills@latest add emilkowalski/skills --skill learn-taste
```

Descarga e instala la skill learn-taste para tu agente.

**Comando — Revisar varias sesiones** (Dentro de una sesión de Claude Code, al final del trabajo):

```text
/learn-taste look at my last 3 sessions too, I keep fixing the same things
```

Analiza las correcciones de la sesión actual y de las tres anteriores y las convierte en reglas con su motivo dentro de DESIGN.md.

Fuentes: [Repositorio de skills que incluye learn-taste](https://github.com/emilkowalski/skills) · [Ficha oficial de la skill learn-taste](https://aiforui.dev/skills/learn-taste)

### Nombrar la animación y el timing al pedírsela al agente

*Técnica · nivel inicial*

No hace falta saber diseñar movimiento, pero sí nombrarlo: fundido cruzado, elemento compartido, magnificación o desenfoque. Con una skill de animación y un timing explícito, el resultado se ve menos rígido.

1. Instala una skill de movimiento, como la de GSAP, la de motion design de LottieFiles o Animate, antes de pedir la animación.
2. Nombra el patrón: fundido cruzado al cambiar de pestaña, elemento compartido de tarjeta a página, iconos que crecen al acercar el cursor o desenfoque para dirigir la mirada.
3. Indica el estilo y la duración de forma específica.
4. Corrige una escena a la vez en lugar de regenerarlo todo.
5. Activa la preferencia de movimiento reducido de tu sistema y repite el recorrido en el navegador. Comprueba que el texto, los enlaces y los botones sigan disponibles cuando desaparece la animación al desplazar la página.
6. Prueba una sola interacción, como abrir el detalle de una tarjeta. Haz que el foco y el título indiquen cuál se abrió. Repite con movimiento reducido y comprueba que, aunque quites el zoom, esos indicadores permitan terminar el recorrido.

**Por qué ayuda:** Un nombre preciso evita interpretaciones vagas y movimientos genéricos.

**Antes de usarla:** Demasiadas animaciones distraen y pueden afectar el rendimiento; respeta la preferencia de movimiento reducido de cada usuario.

Fuentes: [Skills oficiales de GSAP para agentes](https://github.com/greensock/gsap-skills) · [Skill de motion design de LottieFiles](https://github.com/LottieFiles/motion-design-skill) · [Repositorio de skills que incluye Animate](https://github.com/emilkowalski/skills) · [MDN, preferencias de accesibilidad en CSS](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Media_queries/Using_for_accessibility) · [W3C, animación que se activa al interactuar](https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html)

### Detalles que delatan una app hecha con IA y cómo corregirlos

*Recomendación · nivel inicial*

Una app puede funcionar y aun así verse improvisada. Revisa la carga, la cantidad de información por pantalla, los tokens de color, la accesibilidad básica y los mensajes que ve el usuario.

1. Usa pantallas de carga tipo esqueleto en lugar de pantallas en blanco.
2. Reduce opciones y texto por pantalla para no saturar a quien la usa (ley de Hick).
3. Define tokens de diseño para colores, tipografía y jerarquía, y úsalos en todas las pantallas.
4. Comprueba etiquetas en formularios, texto alternativo y contraste, y da respuesta inmediata en los botones para evitar dobles clics.
5. Prueba un formulario con el teclado. Usa Tab y luego Shift+Tab para avanzar y retroceder. Comprueba que siempre ves qué control tiene el foco. Deja un campo obligatorio vacío, pulsa Enter en el botón de envío y comprueba que se indique por escrito el campo que debes corregir.

**Por qué ayuda:** Son ajustes pequeños que cambian mucho la percepción de calidad.

**Antes de usarla:** Son consejos generales, no una auditoría completa; valida la accesibilidad con herramientas específicas y con personas que usen lector de pantalla o teclado.

Fuentes: [Nielsen Norman Group: pantallas esqueleto](https://www.nngroup.com/articles/skeleton-screens/) · [W3C: comprobaciones básicas de accesibilidad](https://www.w3.org/WAI/test-evaluate/easy-checks/) · [W3C WCAG 2.2, foco visible al usar el teclado](https://www.w3.org/TR/WCAG22/#focus-visible) · [W3C WCAG 2.2, identificación de errores en formularios](https://www.w3.org/TR/WCAG22/#error-identification)

### Modern Web Guidance: que el agente use HTML y CSS actuales

*Recomendación · nivel intermedio*

Paquete oficial de guías y skills de Chrome, con Firefox, MDN y Edge, para que los agentes usen funciones web nativas y accesibles en lugar de JavaScript heredado.

1. Instala Modern Web Guidance en tu proyecto front-end antes de pedir componentes al agente.
2. Define el objetivo Baseline del proyecto para que proponga alternativas compatibles.
3. Usa su skill de refactorización o su escáner para detectar código heredado y modernizarlo.
4. Combínalo con Chrome DevTools MCP para que el agente compruebe el resultado en el navegador.
5. Para revisar una app existente, abre la carpeta de prueba y ejecuta el análisis de patrones antiguos indicado abajo. Abre la guía del primer hallazgo y comprueba en qué navegadores puedes usar la alternativa. Guarda tu lista de candidatos antes de cambiar el código.

**Por qué ayuda:** Menos JavaScript propio suele dar páginas más rápidas, accesibles y fáciles de mantener.

**Antes de usarla:** Las mejoras que publica el proyecto en su panel de evaluaciones son mediciones propias, no independientes. El instalador requiere Node.js 22 o posterior. El analizador cubre una selección de patrones de las guías. Usa sus resultados para priorizar una revisión manual.

**Comando — Instalación guiada** (Terminal, en la carpeta del proyecto):

```text
npx modern-web-guidance@latest install
```

Descarga el instalador y añade las guías y skills de Modern Web Guidance para tu agente.

**Comando — Buscar código heredado** (Terminal, en la carpeta del proyecto):

```text
npx modern-web-guidance@latest legacy-scan .
```

Analiza el código en busca de patrones heredados que se pueden modernizar; no instala las skills.

Fuentes: [Blog de Chrome: resumen de Modern Web Guidance](https://developer.chrome.com/blog/modern-web-guidance-recap) · [Repositorio de Modern Web Guidance](https://github.com/GoogleChrome/modern-web-guidance) · [Modern Web Guidance 1.0, alcance del analizador](https://github.com/GoogleChrome/modern-web-guidance/releases/tag/v1.0.0)

### Probar un formulario asistido antes de publicarlo

*Técnica · nivel inicial*

Ensaya un formulario en una página de prueba y comprueba que la persona puede corregir un borrador antes de enviarlo.

1. Define una acción pequeña, como filtrar un catálogo de seis productos inventados. Escribe un resultado esperado para una búsqueda que funciona y otra sin resultados.
2. Recorre el formulario con el teclado sin un asistente. Comprueba que cada etiqueta se entiende, que los errores indican cómo corregirlos y que existe un botón de envío explícito.
3. Si tienes un cliente WebMCP compatible, usa el perfil de prueba del navegador para rellenar un campo. Verifica que puedes cambiar el valor antes del envío y que el resultado coincide con el recorrido manual.

**Por qué ayuda:** La prueba separa la validez del formulario de la integración con el agente. Los dos recorridos dejan un resultado que puedes comprobar.

**Antes de usarla:** Haz la primera prueba con datos ficticios. Conserva el envío manual y el acceso directo para navegadores sin la función experimental.

Fuentes: [Fundamentos de formularios en Chrome](https://developer.chrome.com/docs/modern-web-guidance/guides/forms/forms) · [WebMCP declarativo en Chrome](https://developer.chrome.com/docs/ai/webmcp/declarative-api)


## 🚀 Calidad, seguridad y lanzamiento

Pruebas, rendimiento, carga y riesgos que conviene revisar antes de abrir una app al público.

### Simular a tus primeros usuarios con subagentes antes de lanzar

*Técnica · nivel intermedio*

Quien abandona tu app rara vez cuenta el motivo. Subagentes con perfiles distintos pueden recorrerla en un navegador real y devolverte una lista de problemas ordenada por gravedad.

1. Define perfiles: alguien con prisa, alguien desconfiado que lee la privacidad, alguien en el móvil con internet lento, alguien que no habla inglés y alguien que lo rompe todo.
2. Pide que cada subagente use la app en un navegador real, sin editar código, y tome capturas cuando se confunda.
3. Reúne los hallazgos en una sola lista priorizada y corrige.
4. Repite hasta que todos los perfiles lleguen al final y convierte esos recorridos en pruebas repetibles.

**Por qué ayuda:** Encuentras fallos de comprensión y de flujo antes de que te cuesten usuarios reales.

**Antes de usarla:** Los usuarios simulados no sustituyen a personas reales; herramientas como Breken prometen más (usuarios sintéticos y fallos provocados), pero sus resultados publicados no están verificados.

Fuentes: [Claude Code: subagentes](https://code.claude.com/docs/en/sub-agents) · [Publicación en X: revisión previa al lanzamiento con subagentes](https://x.com/Voxyz_ai/status/2118720058872701273) · [Breken: producción simulada con usuarios sintéticos](https://breken.ai) · [Plugin DSH QA para generar pruebas reproducibles](https://github.com/ZSeven-W/dsh-qa)

### Revisar rendimiento y probar carga antes de lanzar

*Técnica · nivel intermedio*

Que funcione en tu equipo no significa que aguante a 100 personas a la vez. Revisa los cuellos de botella típicos del código generado y simula tráfico con k6 antes de una campaña.

1. Pide al agente que busque escrituras una a una, peticiones en serie y dependencias lentas, y mide con Lighthouse antes y después.
2. Revisa connection pooling, caché, índices en la base de datos y una CDN para imágenes, JS y CSS.
3. Instala k6 y lanza la prueba de ejemplo de 10 usuarios virtuales durante 30 segundos contra tu sitio; sube a 100 solo en un entorno que puedas cargar.
4. Mira la duración de las peticiones y las fallidas, corrige y añade logs y monitoreo.
5. Si la imagen principal domina la descarga, compara su tamaño transferido y su nitidez antes y después de optimizarla. Puedes ofrecer WebP con picture y dejar una imagen de respaldo en img. Verifica qué archivo se descargó en la pestaña Red con la caché desactivada.
6. Si tu app usa PostgreSQL, elige una consulta lenta de solo lectura en una base de prueba. Guarda el plan con EXPLAIN, cambia una sola cosa y compara el nuevo plan. Revisa cuántas filas estima y si usa un índice. Para medir tiempos reales, EXPLAIN ANALYZE ejecuta la consulta.

**Por qué ayuda:** Detectas caídas y lentitud antes de perder ventas o usuarios.

**Antes de usarla:** Lanza pruebas de carga solo contra sitios propios o con permiso, mejor en un entorno de pruebas, porque pueden tumbar el servicio.

**Comando — Instalar k6 en macOS** (Terminal en macOS con Homebrew):

```text
brew install k6
```

Descarga e instala la herramienta de pruebas de carga k6.

**Comando — Instalar k6 en Windows** (Terminal de Windows):

```text
winget install k6 --source winget
```

Descarga e instala k6 con el gestor de paquetes de Windows.

**Comando — Simular 10 usuarios durante 30 segundos** (Terminal, en la carpeta donde está tu script de prueba):

```text
k6 run --vus 10 --duration 30s script.js
```

Envía tráfico real de 10 usuarios virtuales durante 30 segundos al sitio definido en script.js y muestra tiempos y peticiones fallidas. Cambia 10 por el número de usuarios que quieras simular.

Fuentes: [Repositorio de Grafana k6](https://github.com/grafana/k6) · [Grafana k6: ejecutar una prueba](https://grafana.com/docs/k6/latest/get-started/running-k6/) · [Chrome: Lighthouse](https://developer.chrome.com/docs/lighthouse/overview) · [Diagnóstico de entrega de imágenes de Chrome](https://developer.chrome.com/docs/performance/insights/image-delivery) · [Elemento HTML picture y formato de respaldo](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/picture) · [PostgreSQL: leer un plan y medir una consulta](https://www.postgresql.org/docs/current/using-explain.html)

### Revisión de seguridad de una app hecha con agentes

*Técnica · nivel intermedio*

El código generado por agentes suele dejar huecos conocidos en el inicio de sesión y los permisos. Corrígelos con el propio agente y añade un escaneo automático antes de cada despliegue.

1. Pide al agente que saque los tokens de sesión del localStorage, valide el rol de administrador en el servidor y limite los intentos en login y recuperación de contraseña.
2. Activa verificación en dos pasos u OTP en las cuentas sensibles.
3. Si el agente añadió un paquete, compara el nombre exacto que figura en el cambio con el que indica la documentación oficial del proyecto. En el registro de paquetes, comprueba la versión y a qué repositorio está vinculada. Revisa la información de procedencia si está publicada y consulta los avisos conocidos de esa versión antes de instalar.
4. Escanea el código con análisis estático (Semgrep, CodeQL) o con un escáner con IA como Codex Security.
5. Usa revisores que intenten refutar cada hallazgo y quédate solo con lo comprobado.
6. Con dos cuentas ficticias de tu app de prueba, verifica que cada cuenta pueda leer su propio registro y reciba una denegación al pedir el de la otra. Guarda ambos casos en la prueba automatizada del servidor.
7. Abre la versión publicada de OWASP ASVS y elige el control de autorización que corresponda a ese recorrido. Anota la versión del estándar, el identificador del requisito y el enlace a tu prueba. Si cambia el requisito o la aplicación, vuelve a comprobar el caso.

**Por qué ayuda:** Cierras los fallos más comunes antes de que otra persona los encuentre.

**Antes de usarla:** Los pentesters autónomos como Shannon intentan explotar vulnerabilidades: úsalos solo en entornos de prueba autorizados y sobre sistemas propios.

Fuentes: [Repositorio de Codex Security](https://github.com/openai/codex-security) · [Skill de auditoría de seguridad de Cloudflare](https://github.com/cloudflare/security-audit-skill) · [Repositorio de Shannon](https://github.com/KeygraphHQ/shannon) · [Repositorio de open-code-review](https://github.com/alibaba/open-code-review) · [OWASP: comprobar la autorización en cada solicitud](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) · [OWASP, estándar público de verificación de aplicaciones](https://owasp.org/projects/asvs/) · [npm, cómo comprobar de dónde procede un paquete](https://docs.npmjs.com/generating-provenance-statements/) · [OSV-Scanner, avisos conocidos por versión de una dependencia](https://google.github.io/osv-scanner/)

### Lista de comprobación legal y básica antes de publicar una web

*Recomendación · nivel inicial*

Antes de publicar, repasa con el agente lo básico (privacidad, términos, HTTPS, secretos, SEO, formularios) y los riesgos legales típicos: fuentes externas, grabación de sesiones, edad, correos y renovaciones.

1. Pide al agente que revise política de privacidad, términos, secretos de API expuestos, HTTPS, banner de cookies, metadatos, sitemap, favicon, página 404 y enlaces rotos.
2. Comprueba texto alternativo, contraste, versión móvil, validación de formularios, protección antispam, analítica y una llamada a la acción clara.
3. Revisa riesgos legales: fuentes cargadas desde servidores externos, grabación de sesiones activada por defecto, registro sin verificar la edad, correos sin enlace de baja ni dirección y renovaciones poco visibles.
4. Consulta con un profesional qué leyes aplican donde operas.
5. Sin usar el ratón, pulsa Tab y Mayús+Tab para recorrer el menú y el formulario. Comprueba que el foco se ve y avanza en un orden lógico. Guarda un ejemplo de cualquier control al que no puedas llegar.
6. Haz una prueba en el formulario de tu sitio de ensayo. Envía un campo obligatorio vacío, verifica que el texto indique qué falta y corrígelo con datos ficticios. Comprueba que aparece una confirmación clara de que el envío se completó.

**Por qué ayuda:** Muchas sanciones se calculan por visitante, sesión o correo, así que importan aunque todavía no vendas.

**Antes de usarla:** No es asesoría legal: las normas mencionadas (UE, California, COPPA, CAN-SPAM, DMCA) dependen de dónde operes. Por ejemplo, en EE. UU. CAN-SPAM exige un enlace de baja y una dirección postal válida, y COPPA se aplica a servicios dirigidos a menores de 13 años.

Fuentes: [FTC: guía de cumplimiento de CAN-SPAM para empresas](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business) · [FTC: preguntas frecuentes sobre COPPA](https://www.ftc.gov/business-guidance/resources/complying-coppa-frequently-asked-questions) · [Comprobaciones básicas de accesibilidad del W3C](https://www.w3.org/WAI/test-evaluate/easy-checks/) · [W3C: mensajes de error y confirmación en formularios](https://www.w3.org/WAI/tutorials/forms/notifications/)

### Migraciones de base de datos sin tumbar producción

*Técnica · nivel avanzado*

Un agente especializado lee el esquema y las migraciones, detecta bloqueos y cambios incompatibles y prueba la migración en una base temporal antes de darla por buena.

1. Instala el agente database-architect en Claude Code.
2. Pídele que revise el esquema actual y las migraciones existentes antes de proponer cambios.
3. Exige técnicas sin bloqueo, como lock_timeout y la creación de índices concurrente en PostgreSQL.
4. Haz que pruebe la migración en una base de datos temporal antes de aplicarla.

**Por qué ayuda:** Las migraciones están entre los cambios que más fácilmente rompen una aplicación en producción.

**Antes de usarla:** Los ejemplos usan sintaxis de PostgreSQL y en MySQL hay que adaptarlos. CREATE INDEX CONCURRENTLY no puede ir dentro de una transacción, así que ponlo en un archivo de migración propio si tu herramienta envuelve cada archivo.

**Comando — Instalar el agente database-architect** (Terminal, en la carpeta del proyecto):

```text
npx claude-code-templates@latest --agent database/database-architect
```

Descarga claude-code-templates con npx y añade el agente database-architect a la configuración de Claude Code del proyecto.

Fuentes: [Ficha del agente database-architect](https://aitmpl.com/component/agents/database/database-architect) · [PostgreSQL: CREATE INDEX CONCURRENTLY](https://www.postgresql.org/docs/current/sql-createindex.html) · [PostgreSQL: lock_timeout](https://www.postgresql.org/docs/current/runtime-config-client.html)

### Ver qué datos envía tu app y qué código los envía

*Técnica · nivel avanzado*

Graba el tráfico de red de una app propia con mitmproxy y deja que REA, junto con Claude Code, relacione cada petición con el código que la generó.

1. Haz que una app de tu equipo pase por mitmproxy y guarda la sesión como archivo .har.
2. Configura REA con su asistente de instalación.
3. Pide a Claude Code que lea el .har con REA y señale el código detrás de cada petición.
4. Cambia una variable a la vez y pide al agente el contraejemplo que rompería su explicación.

**Por qué ayuda:** Descubres qué datos salen de tu app y desde dónde, algo clave para la privacidad y la depuración.

**Antes de usarla:** Úsalo solo con apps y sesiones propias, guarda ejemplos sin cookies de sesión y recuerda que el análisis puede enviar material a un modelo en la nube.

**Comando — Configurar REA** (Terminal):

```text
npx rea-agents setup
```

Descarga y ejecuta el asistente de configuración de REA para usarlo con tu agente.

Fuentes: [Repositorio de REA](https://github.com/morluto/rea) · [Repositorio de mitmproxy](https://github.com/mitmproxy/mitmproxy)

### Guardar casos reales para probar cada modelo nuevo

*Técnica · nivel intermedio*

Mantén un conjunto de tareas reales con su respuesta correcta y vuelve a ejecutarlo cada vez que cambies de modelo o de configuración, junto con una revisión general del proyecto.

1. Reúne unos 50 casos reales de tu trabajo con la respuesta que esperas.
2. Ejecútalos con cada modelo nuevo y anota aciertos, costo y tiempo por tarea.
3. Usa siempre la misma prueba para comparar modelos entre sí.
4. Pide además una revisión que corrija lo seguro y liste el resto para que lo decidas tú.
5. Si el agente dice que guardó algo, abre el destino de prueba y verifica qué quedó guardado. Con una lista ficticia, pide crear una sola tarea y añade un caso que debe pedir información. Anota si la salida y el estado final coinciden con lo esperado.
6. Para probar una habilidad, prepara dos casos ficticios. En uno, el agente debe activarla y completar la tarea. En el otro, debe continuar sin ella. Con el mismo modelo, registra por separado la activación de la habilidad y el resultado observable.
7. Antes de usar un modelo como evaluador, marca a mano qué respuestas aprueban en una muestra ficticia. Reserva casos distintos para comprobar el acuerdo con tu criterio. Si ambos discrepan, revisa la regla y registra el desacuerdo antes de comparar modelos.

**Por qué ayuda:** Decides con datos propios en lugar de con benchmarks ajenos o impresiones.

**Antes de usarla:** Un conjunto pequeño no lo cubre todo: amplíalo cuando aparezcan fallos nuevos y no lo confundas con una evaluación de seguridad formal.

Fuentes: [Claude: definir criterios de éxito y crear evaluaciones](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests) · [Anthropic: recomendaciones para evaluaciones de seguridad de modelos](https://www.anthropic.com/research/building-strong-safety-evaluations) · [Publicación en X: pasos para operar una empresa con agentes](https://x.com/gregisenberg/status/2121331227009364340) · [Publicación en X: revisar proyectos con cada modelo nuevo](https://x.com/alexalbert__/status/2119884951550386671) · [Anthropic, verificar el resultado que deja un agente](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) · [OpenAI, evaluar habilidades de agentes con pruebas repetibles](https://developers.openai.com/blog/eval-skills) · [OpenAI, buenas prácticas para evaluaciones](https://developers.openai.com/api/docs/guides/evaluation-best-practices) · [Eugene Yan, etiquetas humanas y evaluación de producto](https://eugeneyan.com/writing/product-evals)

### Llevar un PR hasta la fusión con /code-review, /ship y /steward

*Técnica · nivel intermedio*

Revisa tu rama con /code-review antes de subirla, deja que /ship abra el PR y atienda checks y comentarios, y fusiona tú. En equipos, prueba Claude Approvals en modo observe antes de aplicarlo.

1. Actualiza Claude Code y ejecuta /code-review en tu rama antes de subirla. Lee los hallazgos y corrige solo los que entiendas.
2. Comprueba con git status que solo están los archivos que quieres publicar y que ninguno contiene claves. /ship puede crear el commit y subir todo lo pendiente: antes del commit y antes del push muestra unos segundos un aviso para cancelar con Esc y después sigue solo. En un repositorio público no hace commit de los cambios sin confirmar.
3. Ejecuta /ship en un repositorio donde confíes en quien puede fusionar o subir cambios a tu rama. Claude abre el PR, lo revisa y vigila checks, conflictos y comentarios. Si el PR ya existe, usa /steward.
4. Fusiona tú cuando los checks pasen. Lleva a CLAUDE.md solo los comentarios que se repitan en al menos dos PR.
5. En una organización con plan Team o Enterprise, añade .claude/approvals.yml en modo observe. Compara durante unas semanas su decisión con la de tus revisores antes de aplicar la política.

**Por qué ayuda:** Las tareas pequeñas que aparecen después de abrir un PR se resuelven sin perder el hilo, y la decisión de fusionar sigue siendo tuya.

**Antes de usarla:** /ship y /steward consumen el uso de tu sesión y necesitan la versión 2.1.330 de Claude Code, GitHub CLI 2.63 y git 2.38 o posteriores. En Windows nativo no se inicia la vigilancia. Mientras vigila, Claude ejecuta en tu equipo el código que otras personas suban a la rama. Claude Ship (Code Review en la nube, PR Steward y Approvals) es para planes Team y Enterprise y se factura aparte, también en modo observe. Con fusión automática y una política sin aprobación humana, un cambio puede fusionarse sin revisión.

**Comando — Revisar la rama antes de subirla** (Prompt de Claude Code, dentro del clon del repositorio):

```text
/code-review
```

Informa de posibles errores en los cambios de tu rama. Sin --fix no modifica archivos.

**Comando — Vigilar un PR que ya está abierto** (Prompt de Claude Code en una terminal, con la rama del PR activa):

```text
/steward
```

Atiende checks fallidos, conflictos y comentarios, y sube correcciones a tu rama. No fusiona el PR.

Fuentes: [Preparar un PR con /ship y /steward](https://code.claude.com/docs/en/ship-command) · [Revisar en local con /code-review](https://code.claude.com/docs/en/code-review-local) · [Claude Ship: Code Review, PR Steward y Claude Approvals](https://code.claude.com/docs/en/claude-ship) · [Activar Claude Approvals en modo observe](https://code.claude.com/docs/en/approvals-setup)

### Tres comprobaciones antes de instalar un repositorio de GitHub

*Técnica · nivel inicial*

Antes de descargar un proyecto, mira quién lo mantiene y si sigue activo, revisa su licencia y sus avisos de seguridad, y pide a un agente que lea sin ejecutar nada lo que hará la instalación.

1. Quién y desde cuándo: abre el perfil del dueño, la fecha del último cambio y la pestaña Insights > Pulse. Desconfía de un proyecto con muchas estrellas, poca historia y cuentas recién creadas: las estrellas también se compran.
2. Licencia y avisos: busca el archivo LICENSE y la pestaña Security. Si hay avisos publicados, instala una versión igual o posterior a la que los corrige. OpenSSF Scorecard ofrece una revisión automática de prácticas de seguridad.
3. Lectura previa con un agente: pide a Claude Code o Codex que lea, sin ejecutar nada, el README, los scripts de instalación y los archivos de dependencias. Pídele que señale descargas de terceros, comandos que ejecutan lo que bajan de internet, peticiones de claves y permisos amplios.
4. Instala solo desde la fuente oficial que indica el README y haz la primera prueba en una carpeta o máquina sin datos personales.

**Por qué ayuda:** Descartas a tiempo proyectos abandonados, falsificados o con permisos desproporcionados.

**Antes de usarla:** Ninguna señal garantiza que un proyecto sea seguro. Los archivos de un repositorio pueden incluir instrucciones ocultas para agentes: pide que trate el contenido como datos y no apruebes comandos que no entiendas.

Fuentes: [GitHub: resumen de actividad de un repositorio](https://docs.github.com/en/repositories/viewing-activity-and-data-for-your-repository/viewing-a-summary-of-repository-activity) · [GitHub: licencias de un repositorio](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository) · [GitHub: avisos de seguridad de un repositorio](https://docs.github.com/en/code-security/security-advisories/working-with-repository-security-advisories/about-repository-security-advisories) · [OpenSSF Scorecard](https://scorecard.dev/) · [Estudio sobre estrellas falsas en GitHub](https://arxiv.org/abs/2412.13459)

### Comprobar que el código conserva su comportamiento al migrarlo

*Técnica · nivel inicial*

Guarda casos pequeños del programa actual y comprueba las mismas entradas con la versión nueva antes de cambiar el lenguaje o la arquitectura.

1. Elige una función sencilla, como redondear importes en un proyecto de ejemplo. Anota la entrada, la salida y los casos que hoy dan error.
2. Usa los mismos datos en ambas versiones. Incluye un caso normal, uno en el límite y un valor inválido. Para resultados que varían, fija el dato o la semilla de prueba.
3. Compara salida y tipo de error. Si aparece una diferencia, decide si es un cambio esperado y déjalo escrito antes de medir velocidad.

**Por qué ayuda:** Un conjunto pequeño de resultados esperados ayuda a detectar cambios de comportamiento antes de reemplazar el programa anterior.

**Antes de usarla:** Ensaya con código propio y datos ficticios. Una coincidencia en la muestra cubre solo los casos elegidos.

Fuentes: [Guía de migración de Google](https://github.com/google/skills/blob/f2e883f30550262efce371c9b7ce5dd700ab4426/skills/developers/migrate-to-rust/SKILL.md) · [Libro oficial de Rust sobre pruebas](https://doc.rust-lang.org/book/ch11-01-writing-tests.html)

### Distinguir un manuscrito de una prueba formal

*Técnica · nivel inicial*

Registra qué afirma un documento, qué se formalizó y qué se llegó a comprobar para evitar atribuir a una prueba más de lo que demuestra.

1. Elige una afirmación y copia su referencia con la fecha o revisión. Escribe en una línea lo que se afirma y bajo qué condiciones.
2. Busca si el autor aporta una prueba formal. Cuando la encuentres, anota el enlace y si cubre el resultado completo o solo una parte.
3. Si consultas una comprobación, registra su alcance y revisión. Por ejemplo, marca el resultado como manuscrito con enlace a Lean si solo comprobaste que ambos documentos existen.

**Por qué ayuda:** La distinción ayuda a explicar qué evidencia está disponible y a qué afirmación se refiere.

**Antes de usarla:** Un índice de formalizaciones identifica lo que el proyecto ha publicado. El cotejo de enlaces no verifica por sí mismo una demostración.

Fuentes: [Catálogo de formalizaciones de OpenAI](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml) · [Introducción oficial a la demostración en Lean](https://lean-lang.org/theorem_proving_in_lean4/Introduction/)

### Inventariar la criptografía antes de migrar

*Técnica · nivel intermedio*

Localiza dónde se usan certificados, firmas y conexiones cifradas para planear una transición poscuántica con responsables y pruebas.

1. Empieza por un servicio propio en un entorno de prueba. Haz una fila por uso, como el certificado HTTPS de un portal ficticio o la firma de sus actualizaciones.
2. Registra para qué sirve, quién lo mantiene, qué biblioteca o proveedor lo ofrece y cuándo se renueva. Guarda la referencia a la configuración sin copiar claves privadas.
3. Consulta al proveedor sobre algoritmos compatibles y dependencias antes de proponer un cambio. Anota qué equipos o clientes necesitan seguir comunicándose durante la transición.
4. Define una prueba de compatibilidad y un procedimiento de vuelta a la versión anterior. Repite el inventario cuando se incorporen proveedores o componentes.

**Por qué ayuda:** Permite decidir qué investigar primero y descubrir dependencias antes de un cambio en producción.

**Antes de usarla:** Para el primer inventario basta una hoja local. Antes de cambiar parámetros, revisa el alcance de los estándares y la guía del proveedor.

Fuentes: [Proyecto de migración a criptografía poscuántica de NIST](https://pages.nist.gov/nccoe-migration-post-quantum-cryptography/) · [Guía de transición de NIST IR 8547](https://csrc.nist.gov/News/2026/transition-to-pqc-standards-nist-ir-8547)

### Probar qué hace tu app cuando un servicio falla

*Técnica · nivel intermedio*

Simula respuestas de una API en el navegador para comprobar qué ve la persona cuando una consulta funciona y cuando el servicio falla.

1. Elige un recorrido de una app propia, como consultar un catálogo ficticio. Identifica la petición que trae los resultados.
2. En una prueba de Playwright, sustituye esa petición por una respuesta con dos productos de ejemplo. Comprueba que aparecen ambos en pantalla.
3. Repite el recorrido devolviendo un error temporal. Comprueba que aparece un mensaje y una forma de continuar. Guarda los dos casos con el proyecto.
4. Conserva una prueba de integración con el servicio real en un entorno autorizado cuando necesites confirmar su contrato.

**Por qué ayuda:** Los mismos casos se pueden repetir sin depender del proveedor ni gastar su cuota.

**Antes de usarla:** La simulación verifica la reacción de tu app. Si la API cambia de contrato, actualiza la respuesta de prueba y comprueba la integración.

Fuentes: [Simular respuestas HTTP con Playwright](https://playwright.dev/python/docs/mock)

### Probar qué ocurre cuando una API recibe demasiadas peticiones

*Técnica · nivel intermedio*

Dibuja dónde se limita una API y prueba con un servicio ficticio que su respuesta 429 sea comprensible y que el cliente no insista sin límite.

1. Dibuja tres cajas para cliente, puerta de entrada y servicio. Marca en la entrada el lugar donde se comprueba la cantidad de peticiones.
2. En una copia local con datos ficticios, prepara una ruta de consulta que devuelva 200 normalmente y que pueda responder 429 al alcanzar el límite de prueba.
3. Envía tres consultas en la prueba con un límite de dos. Registra cuáles llegaron al servicio y confirma que la tercera obtuvo 429.
4. Cuenta por separado las peticiones que recibe la entrada, las que llegan al servicio y las que activan la operación más costosa de tu prueba. Confirma que la petición rechazada no activa esa operación. Si usas un servicio con cobro por uso, compara esos contadores con lo que factura el proveedor, como peticiones o tiempo de cómputo.
5. Comprueba en la aplicación cliente el mensaje que ve la persona. Si hay reintentos para la consulta, ponles un máximo y verifica que la aplicación se recupera cuando vuelve a haber capacidad.

**Por qué ayuda:** Separa verificar que se aplicó el límite de verificar que alguien puede seguir usando la aplicación después.

**Antes de usarla:** El ejercicio funciona con un servicio local de prueba. Los límites de Amazon API Gateway son objetivos de mejor esfuerzo y el servicio alojado tiene precios propios.

Fuentes: [AWS, cómo se limita la tasa y se responde con 429](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-request-throttling.html) · [Cloudflare Workers, facturación por solicitudes y tiempo de CPU](https://developers.cloudflare.com/workers/platform/pricing/)

### Revisar un cambio grande siguiendo un recorrido

*Técnica · nivel intermedio*

Divide una revisión de GitHub en recorridos que puedas entender y comprobar antes de decidir si integras el cambio.

1. Lee el objetivo de la propuesta y elige un recorrido visible. Para un formulario ficticio, empieza por guardar y volver a abrir el dato.
2. Abre Files changed. Localiza qué cambió en la pantalla, dónde se guarda el dato y qué prueba comprueba el resultado. Marca cada archivo como Viewed después de entenderlo.
3. Anota la acción, el resultado esperado y la evidencia obtenida. Repite con un error sencillo, como enviar el formulario vacío. Deja una observación concreta si falta evidencia.
4. Junto al resultado, anota el SHA, el identificador de la revisión de código que probaste. Si el recorrido se prueba en una vista previa, comprueba que se construyó con ese SHA. Si llega otra revisión que cambia el recorrido, vuelve a probarlo antes de aprobar.

**Por qué ayuda:** Da un orden de lectura a cambios que mezclan interfaz, datos y pruebas. Deja comprobaciones claras para otra persona.

**Antes de usarla:** Si el agente genera un resumen, comprueba los archivos y el resultado. El primer ejercicio puede hacerse con una propuesta local o pública y datos ficticios.

Fuentes: [GitHub, revisar cambios y marcar archivos como vistos](https://docs.github.com/en/pull-requests/how-tos/review-pull-requests/reviewing-proposed-changes-in-a-pull-request) · [Ejemplo de recorrido de un repositorio de Google Cloud](https://github.com/GoogleCloudPlatform/devrel-demos/tree/main/agents/repo-walkthrough) · [Cursor, criterios observables y evidencia](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/06-verify-and-ship.md) · [GitHub, estados de comprobación asociados a cada commit](https://docs.github.com/en/rest/commits/statuses)

### Comprobar un DNS protector en Windows con Quad9

*Técnica · nivel inicial*

El DNS convierte nombres de sitios en direcciones. Quad9 ofrece un servicio gratuito que evita resolver dominios conocidos por distribuir malware o suplantar sitios.

1. Abre la guía de Windows 11. En un equipo personal, anota si la asignación de DNS del adaptador es automática o manual y guarda sus valores. Haz el cambio solo en ese equipo.
2. En la asignación de DNS del adaptador usa el perfil protector de la guía de Quad9. Si Windows lo admite, selecciona DNS over HTTPS y On (automatic template). Consulta el apartado de IPv6 si tu conexión lo usa.
3. Verifica el servicio entrando a on.quad9.net. En PowerShell ejecuta el comando de la ficha. Si configuraste DNS cifrado, la respuesta TXT debe indicar doh. Si indica do53-udp o do53-tcp, la consulta llegó a Quad9 sin cifrar.
4. Abre un sitio normal, por ejemplo example.com. Si se pierde la resolución o una red privada requiere su propio DNS, restaura la asignación previa del adaptador.

**Por qué ayuda:** Un DNS protector reduce la exposición a dominios conocidos. Comprobar la respuesta del resolver permite saber si la configuración que elegiste está activa.

**Antes de usarla:** La consulta directa de example.com a Quad9 se comprobó sin cambiar el DNS del equipo. Los pasos de configuración son una práctica guiada. El servicio no requiere cuenta, tarjeta, suscripción ni IA. En equipos de trabajo, la configuración corresponde a quien administra la red.

**Comando — Identificar el protocolo de DNS recibido por Quad9** (PowerShell en el equipo donde configuraste Quad9):

```text
Resolve-DnsName -Type txt proto.on.quad9.net.
```

Consulta un registro TXT de prueba de Quad9 y permite distinguir HTTPS, TLS y DNS sin cifrar. No cambia tu configuración.

Fuentes: [Quad9, perfiles gratuitos y filtrado](https://docs.quad9.net/services/) · [Quad9, guía de Windows 11 con DNS cifrado](https://docs.quad9.net/Setup_Guides/Windows/Windows_11_(Encrypted)/) · [Quad9, comprobar el resolver y el protocolo](https://docs.quad9.net/FAQs/)


## 🏠 Modelos locales y APIs

Correr modelos en tu equipo, elegir proveedores y aprovechar accesos gratuitos conociendo sus límites.

### Saber qué modelos locales puede mover tu computadora

*Técnica · nivel inicial*

Antes de descargar modelos, mide qué puede ejecutar tu equipo. llmfit analiza CPU, RAM y GPU y ordena los modelos por velocidad y memoria; si falta VRAM, hay técnicas que cargan el modelo por partes.

1. Instala llmfit y deja que detecte tu hardware.
2. Elige del ranking un modelo que quepa con margen en tu memoria.
3. Revisa la VRAM que pide cada modelo antes de montar varios a la vez; en equipos con memoria unificada, cuenta esa memoria compartida.
4. Si quieres probar un modelo mayor que tu VRAM, experimenta con AirLLM (carga por capas) o InferSSD (lee los pesos desde el SSD).

**Por qué ayuda:** Evitas descargar gigas de modelos que luego no corren bien.

**Antes de usarla:** AirLLM e InferSSD pueden ser muy lentos en la práctica (InferSSD depende de un NVMe rápido); prueba con un modelo pequeño antes de descargar uno grande.

**Comando — Instalar llmfit** (Terminal con Homebrew (Mac o Linux)):

```text
brew install llmfit
```

Descarga e instala llmfit, que analiza tu hardware y recomienda modelos locales.

Fuentes: [Repositorio de llmfit](https://github.com/AlexsJones/llmfit) · [Repositorio de AirLLM](https://github.com/lyogavin/airllm) · [Repositorio de InferSSD](https://github.com/wici-ai/inferssd)

### Conectar APIs gratuitas compatibles con OpenAI a tu agente

*Recomendación · nivel intermedio*

Algunos programas ofrecen modelos abiertos gratis con un endpoint compatible con OpenAI, que puedes usar en OpenCode, Cline, Cursor o Claude Code cambiando la URL base y la clave.

1. Regístrate en el programa, por ejemplo AMD AI Developer Program o NVIDIA build, y crea tu API key.
2. En tu cliente, elige un proveedor compatible con OpenAI y pega la URL base y la clave que muestre la consola del programa.
3. Prueba primero una tarea pequeña y mide la latencia.
4. Deja un modelo local con Ollama como respaldo por si el servicio gratuito falla.

**Por qué ayuda:** Permite experimentar con agentes sin pagar tokens al principio.

**Antes de usarla:** La lista de modelos, los límites y la duración de estas ofertas no están verificados; revisa los términos antes de usarlas en producción y no envíes datos sensibles.

**Comando — URL base de NVIDIA build** (Campo de URL base de un cliente compatible con OpenAI):

```text
https://integrate.api.nvidia.com/v1
```

Dirige las peticiones del cliente a la API de NVIDIA; la clave se obtiene en build.nvidia.com y la latencia puede ser alta.

Fuentes: [AMD AI Developer Program](https://developer.amd.com/ai-developer-program) · [NVIDIA build](https://build.nvidia.com)

### Flujos con modelos locales: qué queda en tu equipo y qué no

*Recomendación · nivel inicial*

El SDK de Antigravity, Open WebUI o Vane permiten usar modelos locales sin pagar API. El modelo corre en tu equipo, pero las búsquedas web y otros servicios pueden seguir saliendo a internet.

1. Instala Ollama y un modelo que tu equipo pueda mover.
2. Conecta una interfaz local como Open WebUI para chatear, o Vane si quieres búsquedas con fuentes citadas.
3. Si construyes flujos agénticos, prueba el soporte de modelos locales del SDK de Antigravity y su modo híbrido.
4. Revisa qué partes del flujo siguen llamando a servicios externos.

**Por qué ayuda:** Ganas privacidad y ahorras costos de API sin perder la opción de usar la nube cuando haga falta.

**Antes de usarla:** Correr el modelo en local no vuelve privada toda la pila: en Vane, por ejemplo, las búsquedas web siguen consultando servicios externos.

Fuentes: [Google: soporte de modelos locales en el SDK de Antigravity](https://developers.googleblog.com/introducing-support-for-local-ai-models-in-the-antigravity-sdk/) · [Repositorio de Open WebUI](https://github.com/open-webui/open-webui) · [Repositorio de Vane](https://github.com/ItzCrazyKns/Vane)


## 🎬 Contenido, video e imagen

Guiones, edición, motion design y piezas visuales con ayuda de IA.

### Elegir entre video hecho con código y modelos generativos

*Recomendación · nivel intermedio*

Antes de producir video con un agente, decide si basta con animación hecha en código (HTML, Remotion), que corre en CPU, o si necesitas 3D, físicas o modelos generativos que piden GPU.

1. Enumera qué lleva la pieza: textos animados, pixel art, escenas 3D, personajes o tomas realistas.
2. Si todo es gráfico o tipográfico, describe el video como una página web y renderízalo con HyperFrames o Remotion.
3. Para una escena 3D o generativa, revisa los requisitos de cada motor y mide una muestra en tu equipo antes de renderizar el video completo.
4. Guarda los datos de marca (logos, textos aprobados) aparte del código y revísalos antes de cada render.
5. Antes de instalar una biblioteca de estilos, mira una muestra de Lemo-Opuscar y elige un solo plano que quieras reproducir con tus propios materiales. Si necesitas combinar un objeto 3D con títulos en Remotion, consulta ThreeCanvas. Si necesitas dirigir cámara y luces en una escena completa, prueba ese plano en Blender.
6. Para un plano con voz en HyperFrames, empieza con una grabación de prueba. Anota en segundos el inicio de dos frases y alinea un cambio visual con cada una. Recorre esos instantes en la vista previa antes de renderizar toda la pieza.

**Por qué ayuda:** Evita comprar o alquilar hardware que el proyecto no necesita y hace que los renders sean repetibles.

**Antes de usarla:** Revisa la licencia de cada herramienta (la gratuita de Remotion cubre a personas y equipos de hasta tres) y lee el código de una skill antes de instalarla.

**Comando — Actualizar las skills de HyperFrames** (Terminal, en la carpeta del proyecto):

```text
npx hyperframes skills update
```

Descarga y actualiza las skills de HyperFrames para el agente; necesita Node.js y conexión a internet.

**Comando — Instalar las skills oficiales de Remotion** (Terminal, en la carpeta del proyecto):

```text
npx skills add remotion-dev/skills
```

Descarga desde GitHub las skills oficiales de Remotion y las añade a la configuración del agente.

Fuentes: [Repositorio de HyperFrames](https://github.com/heygen-com/hyperframes) · [Skills oficiales de Remotion](https://github.com/remotion-dev/skills) · [Licencia de Remotion](https://www.remotion.dev/pricing) · [Publicación sobre skills de video y motion](https://x.com/Y0urDumble/status/2119023461267833047) · [Publicación sobre proyectos de motion design](https://x.com/e1genqq/status/2118440874883391727) · [Galería oficial de estilos de Lemo-Opuscar](https://lemomo-ai.github.io/lemo-opuscar/) · [Integrar escenas 3D con ThreeCanvas en Remotion](https://www.remotion.dev/docs/three-canvas) · [Iluminación en el manual de Blender](https://docs.blender.org/manual/en/latest/render/workbench/lighting.html) · [HyperFrames, guía para ajustar animaciones al ritmo](https://hyperframes.heygen.com/lessons/timing)

### Planear un corto animado toma por toma con un agente

*Técnica · nivel intermedio*

Para un corto animado hecho con agentes, escribe un guion breve, divídelo en tomas de una sola idea y deja que el agente revise cada render antes de seguir.

1. Escribe un guion corto; la fuente usa unas 160 palabras para un corto de alrededor de 65 segundos.
2. Divide el guion en tomas, una idea por toma, y anota los momentos clave por fotograma.
3. Pide al agente que renderice y revise cada toma antes de pasar a la siguiente (Blender MCP incluye una herramienta para mirar el render).
4. Usa más esfuerzo de razonamiento para un episodio nuevo y menos para correcciones pequeñas.

**Por qué ayuda:** Trabajar por tomas aísla los errores y evita rehacer el video completo por un detalle.

**Antes de usarla:** La proporción de 160 palabras para unos 65 segundos procede de una publicación y es orientativa; no copies personajes, diseños ni estructura de la referencia.

Fuentes: [Repositorio de Blender MCP](https://github.com/ahujasid/mcp-for-blender) · [Publicación sobre 20 skills creativas y curso 2.5D](https://x.com/Y0urDumble/status/2119793194435027220)

### Descomponer un video plano a plano para aprender su edición

*Técnica · nivel intermedio*

Usa una skill que separa un video en tomas e indica cómo se hizo cada una, para estudiar ritmo, cortes y recursos y aplicarlos a tu propio material.

1. Elige un video de referencia que tengas permiso de analizar o que uses con fines de estudio.
2. Ejecuta la skill para obtener la lista de tomas y saber si cada una fue grabada, generada o hecha en código.
3. Anota patrones: duración de las tomas, transiciones y momentos en que entra el sonido.
4. Aplica esos patrones a una pieza propia sin reproducir el contenido original.

**Por qué ayuda:** Convierte un video que te gusta en una lista concreta de decisiones de edición.

**Antes de usarla:** Descargar y analizar videos ajenos puede chocar con derechos de autor y con las condiciones de la plataforma; úsalo para aprender, no para clonar.

Fuentes: [Repositorio de Rea-video](https://github.com/JuneYaooo/rea-video) · [Comentario sobre la skill REA-Video](https://x.com/rileybrown/status/2119935865933725888)

### Diseñar un logo con brief, tres conceptos y pruebas de uso

*Técnica · nivel inicial*

Una skill guía el diseño de un logo en SVG por fases: brief, investigación, tres conceptos, pruebas en tamaño pequeño y en blanco y negro, y kit final.

1. Instala la skill en Claude Code con los dos comandos del marketplace.
2. Describe nombre, público y personalidad de la marca en lugar de pedir solo un logo bonito.
3. Elige uno de los tres conceptos y pruébalo a 16 píxeles, en blanco y negro y como ícono de app.
4. Pide el kit completo: paleta, variantes, mockups y guía de uso.

**Por qué ayuda:** Las pruebas de uso detectan logos que se ven bien en grande pero fallan pequeños o impresos.

**Antes de usarla:** La IA no confirma que la marca esté libre: verifica originalidad y registro ante la oficina de marcas de tu país (en México, el IMPI).

**Comando — Añadir el marketplace de la skill de logos** (Dentro de una sesión de Claude Code):

```text
/plugin marketplace add kaankiziltug/logo-design-skill
```

Registra el repositorio de GitHub como marketplace de plugins y descarga su catálogo; todavía no instala la skill.

**Comando — Instalar la skill de diseño de logos** (Dentro de una sesión de Claude Code):

```text
/plugin install logo-design@logo-design-skill
```

Descarga e instala el plugin logo-design desde ese marketplace en tu configuración de Claude Code.

Fuentes: [Repositorio de logo-design-skill](https://github.com/kaankiziltug/logo-design-skill) · [Reel con la demostración y la instalación](https://www.instagram.com/reel/De5S7mLRyYf/)

### Guion de video corto con gancho, bucle abierto y reganchos

*Técnica · nivel inicial*

Organiza un video corto en bloques: gancho que nombra al cliente, contexto creíble, una pregunta pendiente, cuerpos con pruebas, reganchos y un único llamado final.

1. Abre con un gancho visual y otro de texto que se complementen y nombren un problema concreto del cliente ideal.
2. Añade contexto o credibilidad y deja planteada una pregunta que responderás más adelante.
3. Desarrolla dos o tres bloques con pruebas y renueva la curiosidad entre uno y otro.
4. Cierra con una sola llamada a la acción y cuida el ritmo de todo el video, no solo del inicio.
5. Lee solo la apertura a una persona y pregúntale qué espera ver a continuación. Si espera una comparación de dos opciones, muestra ambas antes de cerrar. Anota qué prometiste y en qué momento lo entregas.
6. Antes de publicar, revisa un borrador vertical en el teléfono donde se verá. En el editor de Shorts, mueve una frase de prueba para ver las guías visuales y colócala donde los botones y la descripción dejen leerla. Comprueba el primer cuadro y el cierre.

**Por qué ayuda:** Cada bloque da una razón para seguir viendo, lo que sostiene la retención más allá de los primeros segundos.

**Antes de usarla:** El marco viene de un creador que dice haber analizado más de 250 videos; no es un estudio verificado.

Fuentes: [Reel sobre la estructura de nueve partes](https://www.instagram.com/reel/De4NlF9BL6W/) · [Reel sobre gancho visual en CapCut](https://www.instagram.com/reel/DdHQa7sTIfu/) · [Andrew Stanton: crear una expectativa y cumplirla en la historia](https://www.ted.com/talks/andrew_stanton_the_clues_to_a_great_story?view=transcript) · [YouTube, guías visuales al añadir texto y pegatinas a Shorts](https://support.google.com/youtube/answer/16215842?hl=es)

### Diseñar carruseles que se lean hasta la última lámina

*Técnica · nivel inicial*

Un carrusel funciona cuando cada lámina tiene una sola idea, buen contraste, un recorrido de lectura predecible y una secuencia que invita a deslizar.

1. Define la secuencia: gancho, ejemplo, diagrama, información práctica y llamada a la acción.
2. Limita el estilo a dos fuentes y una paleta breve. Prueba un color de fondo, uno de apoyo para bloques y un acento para destacar una acción. Comprueba que el texto tenga contraste con su fondo en cada lámina. Usa 4.5:1 como referencia para texto de tamaño normal y añade una etiqueta si el significado depende del color.
3. Revisa en cada lámina el contraste y el orden de lectura (patrón en F).
4. Usa el formato vertical vigente de la plataforma y cierra con una lámina que valga la pena guardar.

**Por qué ayuda:** Las decisiones de diseño, más que la cantidad de texto, son lo que mantiene a la gente deslizando.

**Antes de usarla:** Instagram admite fotos de hasta 1080 px de ancho con proporciones entre 1,91:1 y 3:4 y recorta las demás; confirma las medidas en su ayuda antes de diseñar, porque cambian.

Fuentes: [Ayuda de Instagram: resolución de las fotos](https://www.facebook.com/help/instagram/1631821640426723) · [Nielsen Norman Group: lectura en patrón F](https://www.nngroup.com/articles/f-shaped-pattern-reading-web-content/) · [W3C WCAG 2.2, contraste mínimo de texto](https://www.w3.org/TR/WCAG22/#contrast-minimum) · [W3C WCAG 2.2, alternativas a las señales que dependen del color](https://www.w3.org/TR/WCAG22/#use-of-color)

### Detectar publicaciones que superan el promedio de su cuenta

*Técnica · nivel intermedio*

Busca ideas comparando cada publicación con el rendimiento habitual de su propia cuenta y lee sus comentarios para extraer preguntas y quejas reales.

1. Reúne cuentas de tu nicho, incluidas cuentas pequeñas.
2. Marca las publicaciones que superan con claridad el promedio de su cuenta.
3. Analiza gancho, formato, duración y llamada a la acción de esas publicaciones.
4. Extrae de los comentarios dudas y objeciones y conviértelas en temas propios.
5. Usa los estudios de plataformas para elegir una hipótesis. Si quieres probar si los compartidos aumentan, compara publicaciones del mismo formato y periodo en tu propia cuenta y anota el tamaño de la muestra. Conserva la media del informe como contexto.

**Por qué ayuda:** Medir contra el promedio de cada cuenta revela formatos que funcionan aunque la cuenta tenga pocos seguidores.

**Antes de usarla:** Las skills citadas son gratuitas, pero sus datos vienen de una API de pago que exige clave propia. Volume también es de pago. Respeta las condiciones de cada red.

Fuentes: [Repositorio de Social Media Research Skills](https://github.com/ScrapeCreators/social-media-research-skills) · [Volume (servicio de pago)](https://tryvolume.app/) · [Publicación sobre las skills de investigación](https://x.com/Fluyeporlaweb/status/2119872903608934402) · [Metricool: Estado de las Redes Sociales 2027 y resultados por plataforma](https://metricool.com/es/estudio-redes-sociales/)

### Que el agente redacte y planifique, pero la persona publique

*Recomendación · nivel intermedio*

Usa skills para escribir publicaciones, planificar la semana y auditar tu perfil, y deja la publicación y las respuestas finales en manos humanas o de un programador oficial.

1. Instala un paquete de skills de redes y prueba primero la auditoría de perfil y el plan semanal.
2. Pasa cada borrador por una revisión que quite las muletillas típicas de la IA.
3. Publica tú o programa con una herramienta como Postiz conectada por los canales oficiales.
4. Evita automatizar comentarios en cuentas ajenas o respuestas sin revisión.
5. Escribe primero un borrador corto. Abre otra sesión y pídele que lo lea como una persona que llega sin contexto. Pide que explique cuál entiende que es tu tesis y señale el primer punto confuso. Revisa el borrador por tu cuenta a partir de esas observaciones.

**Por qué ayuda:** Ahorra tiempo de redacción sin arriesgar la cuenta por actividad automatizada.

**Antes de usarla:** LinkedIn prohíbe los bots y otras redes limitan la automatización; las funciones que comentan o responden solas pueden provocar bloqueos.

Fuentes: [Repositorio de LinkedIn Agent](https://github.com/Jakeschincariol/linkedin-agent-skill) · [Repositorio de instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill) · [Repositorio de Postiz](https://github.com/gitroomhq/postiz-app) · [Felix Rieseberg: usar una sesión separada como primera lectora](https://felixrieseberg.com/the-slop-machine-is-a-great-editor/)

### Revisar un video con un mosaico de fotogramas

*Técnica · nivel inicial*

Reúne muestras de un clip corto en un PNG para revisar encuadres, márgenes y legibilidad en una sola mirada.

1. Elige ocho segundos de un clip propio. Selecciona un fotograma por segundo con el filtro fps de FFmpeg.
2. Escala las muestras a 160 × 90 píxeles si el clip es 16:9. Con tile, colócalas en cuatro columnas y dos filas y guarda un PNG.
3. Abre el archivo. Comprueba que las ocho muestras están en orden y marca dos instantes para revisar dentro del video. El ensayo con un patrón generado produjo un PNG de 640 × 180.

**Por qué ayuda:** Una vista de conjunto ayuda a comparar cambios de encuadre, márgenes y contraste entre momentos del mismo clip.

**Antes de usarla:** El mosaico muestra una selección de fotogramas. Reproduce el video para evaluar el movimiento, los intervalos entre muestras y el audio.

Fuentes: [Filtros de FFmpeg](https://ffmpeg.org/ffmpeg-filters.html#tile)

### Probar un movimiento de cámara en Google Flow

*Técnica · nivel inicial*

Cambia solo el movimiento de cámara en un clip breve para descubrir qué parte del prompt cambia el encuadre.

1. Abre Google Flow en un navegador de escritorio. Revisa si tu cuenta y región tienen acceso y mira cuántos créditos requiere el modelo antes de generar.
2. Empieza con un objeto inventado y sin marcas. Escribe «Una taza azul sobre una mesa blanca, luz suave, cámara fija». Configura un solo resultado con la menor duración disponible en ese modelo.
3. Si el saldo permite una segunda generación, conserva la escena y cambia únicamente «cámara fija» por «la cámara se acerca lentamente». Reproduce los clips y observa si cambió el encuadre y si el objeto conservó su forma.

**Por qué ayuda:** Cambiar una sola instrucción ayuda a detectar si el encuadre se entiende antes de gastar más créditos en escenas largas.

**Antes de usarla:** A la fecha de consulta, Google documenta 50 créditos diarios de Flow sin suscripción para cuentas aptas. Se exige una cuenta con edad verificada y una región admitida. Comprueba el coste del modelo en pantalla y empieza con un objeto ficticio. No hace falta una API ni se genera video en tu equipo.

Fuentes: [Google, primeros pasos, cuentas admitidas y créditos de prueba](https://support.google.com/flow/answer/16353333?hl=en-PT) · [Google, generar clips y describir el movimiento](https://support.google.com/flow/answer/16353334?hl=en)


## 📣 Marketing, SEO y ventas

Anuncios, posicionamiento, analítica y conversaciones de venta con revisión humana.

### Revisar medición y aprendizaje antes de subir el gasto en Meta Ads

*Técnica · nivel intermedio*

Antes de gastar más, confirma que la medición funciona, entiende la atribución y distingue si la caída viene de fatiga creativa o de una audiencia agotada.

1. Verifica que el píxel y la API de conversiones registren los eventos que te importan.
2. Revisa la ventana de atribución y compara CPA, ROAS y MER, además del valor de vida del cliente frente a su costo de adquisición.
3. Empieza con un presupuesto diario pequeño y busca ángulos creativos en las reseñas de tus clientes.
4. Asegura que anuncio y página de destino digan lo mismo y, si el rendimiento cae, separa fatiga creativa de saturación de audiencia. Meta describe la fatiga creativa como una tasa de clics que baja y un costo por acción que sube cuando el mismo público ve la misma pieza; en ese caso prueba otra imagen o video antes de subir el presupuesto.
5. Abre desde un teléfono la URL que configuraste para el anuncio. Comprueba que el texto confirma la oferta y que el botón lleva al siguiente paso esperado.
6. Si tienes un entorno de prueba, recorre el formulario con un dato ficticio y confirma que se ve el mensaje de recepción. Registra dónde se interrumpe el proceso antes de cambiar el anuncio o el presupuesto.
7. Practica con datos ficticios antes de tocar una campaña. Si gastaras 240 unidades y obtuvieras 80 clics y 4 conversiones, el costo promedio por clic sería 3 y el costo por conversión sería 60. Anota qué acción cuenta como conversión y compara ese resultado con el costo por clic.

**Por qué ayuda:** Evita escalar campañas que miden mal o que ya agotaron a su público.

**Antes de usarla:** El recorrido manual comprueba que el destino y la confirmación funcionan. La atribución y el rendimiento se evalúan por separado con las métricas de campaña.

Fuentes: [Normas de publicidad y páginas de destino de Meta](https://business-auth.facebook.com/business/learn/lessons/advertising-standards-best-practices) · [Meta Marketing API: aviso de fatiga creativa](https://developers.facebook.com/documentation/ads-commerce/marketing-api/ads-webhooks/creative-fatigue) · [Reel con diez conceptos de Meta Ads](https://www.instagram.com/reel/DfZ_v5ghHw6/) · [Reel con videos para principiantes en Meta Ads](https://www.instagram.com/reel/DfIt_rVOKJj/) · [Google Ads: costo promedio por clic y medición de conversiones](https://support.google.com/google-ads/answer/14074?hl=es)

### Explicar tu servicio en una página con lenguaje claro

*Técnica · nivel inicial*

Usa las preguntas que hace tu público para escribir un titular concreto y un botón que explique qué ocurre al pulsarlo.

1. Anota tres preguntas frecuentes sin guardar nombres ni datos de contacto. Elige la pregunta que la página debe responder primero.
2. Redacta un titular que diga qué ofreces y para quién. Por ejemplo, «Clases de dibujo para adultos que empiezan» da más contexto que «Desarrolla tu potencial».
3. Escribe el siguiente paso con un verbo y el resultado esperado. Usa «Ver horarios de las clases» si ese enlace abre la lista de horarios.
4. Muestra la página en un teléfono a alguien que no la conoce. Pídele que diga qué se ofrece, para quién y qué pasará al tocar el botón. Revisa las frases en las que se detenga.

**Por qué ayuda:** La persona puede reconocer si el servicio le sirve y decidir cómo continuar.

**Antes de usarla:** La prueba sirve para detectar confusiones. Medir un cambio en ventas requiere datos de la campaña o del sitio.

Fuentes: [Office for National Statistics sobre lenguaje claro](https://service-manual.ons.gov.uk/content/writing-for-users/plain-language) · [Office for National Statistics sobre contenido centrado en las necesidades del público](https://service-manual.ons.gov.uk/content/writing-for-users/user-needs)

### Un creativo distinto para cada audiencia y problema

*Técnica · nivel intermedio*

La entrega de anuncios de Meta depende mucho del creativo. Dale piezas variadas que digan para quién son y qué resuelven, en vez de repetir un anuncio con retoques.

1. Lista tus segmentos de cliente y el problema principal de cada uno.
2. Crea un anuncio por segmento con un mensaje explícito para esa persona.
3. Antes de abrir Ads Manager, elige qué tiene que hacer la persona en cada anuncio. Para dar a conocer una panadería, esboza un video breve del lugar. Para orientar a quien ya la conoce, prepara una pieza que responda una pregunta frecuente. Para pedidos, muestra cómo hacerlos. Escribe una métrica útil al lado de cada boceto y compara el objetivo que ofrece Meta para esa acción.
4. Comprueba en Ads Manager si tu cuenta muestra un indicador de diversidad creativa; los nombres de columnas y menús cambian según la cuenta.
5. Si un conjunto marca diversidad baja, añade variantes visualmente distintas.

**Por qué ayuda:** La variedad ayuda al sistema a emparejar cada pieza con quien la necesita y retrasa la fatiga creativa.

**Antes de usarla:** Meta describe Andromeda en su blog de ingeniería y recomienda diversificar creativos; los nombres de menús y métricas, como un indicador de diversidad creativa, dependen de la cuenta y no se verificaron.

Fuentes: [Meta Engineering: Andromeda, el motor de recuperación de anuncios](https://engineering.fb.com/2024/12/02/production-engineering/meta-andromeda-advantage-automation-next-gen-personalized-ads-retrieval-engine/) · [Meta for Business: diversificación creativa](https://business.meta.com/news/demystifying-creative-diversification/) · [Meta para empresas, objetivos de campaña](https://business-auth.facebook.com/business/ads/ad-objectives)

### Responder rápido a los leads y darles seguimiento automático

*Técnica · nivel intermedio*

Muchas ventas se pierden después del primer mensaje. Reúne los contactos en un solo lugar, responde al instante y programa recordatorios cuando el cliente no contesta.

1. Reúne en un solo CRM los mensajes de WhatsApp, Instagram, Facebook y la web.
2. Extrae de cada mensaje nombre, necesidad y presupuesto, y ubica al contacto en una etapa del embudo.
3. Programa un recordatorio si no hay respuesta 24 horas después de enviar una cotización. En WhatsApp, pasadas 24 horas desde el último mensaje del cliente solo puedes escribirle con una plantilla aprobada.
4. Genera cada mañana un resumen de prospectos calientes y deja el cierre a una persona.
5. Simula una pregunta sobre un producto ficticio sin existencias. La respuesta debe reconocer que faltan existencias y abrir un caso para una persona sin enviar una cotización ni inventar una fecha. Si pruebas la conexión con WhatsApp, usa los recursos de prueba de la API oficial y un destinatario de prueba que controles.

**Por qué ayuda:** La rapidez y la constancia del seguimiento suelen pesar más que conseguir más leads.

**Antes de usarla:** Las cifras de ingresos de los ejemplos no están verificadas; usa integraciones oficiales de WhatsApp y respeta el consentimiento y las leyes de protección de datos.

Fuentes: [Política de mensajes de WhatsApp Business](https://whatsappbusiness.com/es-la/policy/) · [Reel con un CRM que da seguimiento](https://www.instagram.com/reel/De4X0FKRLS-/) · [Reel con un sistema de seguimiento de leads](https://www.instagram.com/reel/De8QN5nJ0As/) · [Guía oficial para probar WhatsApp Cloud API](https://developers.facebook.com/documentation/business-messaging/whatsapp/get-started)

### Seis comprobaciones si tu web no aparece en Google

*Técnica · nivel inicial*

Antes de culpar al algoritmo, revisa lo básico: medición, perfil de empresa, indexación, títulos de página, robots.txt y que el dominio realmente funcione.

1. Instala Google Analytics y crea o completa el perfil de empresa en Google.
2. En Search Console, abre Inspección de URLs y pega la dirección completa de la página en una propiedad verificada. Compara la versión que conoce Google con la prueba en directo para revisar si Google puede acceder después de un arreglo.
3. Incluye en cada título de página el servicio y el nombre del negocio.
4. Comprueba que robots.txt no bloquee todo el sitio y que el dominio no tenga errores de DNS.
5. Si las visitas cambian coincidiendo con una actualización de Google, consulta su panel de estado para confirmar cuándo terminó. Luego compara periodos equivalentes en el informe de rendimiento de Search Console y separa los resultados por página y consulta.
6. Antes de publicar como invitado, revisa que el tema sirva al público habitual del sitio y tenga valor por sí mismo. Consulta la política de abuso de reputación de Google si el motivo principal de alojarlo allí es aprovechar la posición del sitio anfitrión.
7. Si buscas aparecer en las funciones de IA de la Búsqueda de Google, empieza por una página útil que se pueda indexar. Comprueba que la respuesta clave aparezca como texto visible y que un enlace interno lleve a ella. Evita crear un marcado especial solo para ese objetivo.

**Por qué ayuda:** Muchos sitios invisibles fallan en uno de estos pasos sencillos.

**Antes de usarla:** La inspección en directo comprueba el acceso de Google. Una coincidencia de fechas tampoco demuestra qué causó el cambio de tráfico. Evita cambiar todo el sitio por variaciones pequeñas.

Fuentes: [Inspección de URLs en Google Search Console](https://support.google.com/webmasters/answer/9012289/) · [Cómo interpretar una actualización principal de Google](https://developers.google.com/search/docs/ranking/core-updates?hl=es) · [Registro oficial de la actualización de diciembre de 2026](https://status.search.google.com/incidents/AXrqxXXdtSjj3672ux7X) · [Google Search Central: política de abuso de reputación de sitios](https://developers.google.com/search/docs/essentials/spam-policies?hl=es#site-reputation-abuse) · [Google Search Central, optimización para funciones de IA en la Búsqueda](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide?hl=es)

### Mejorar primero las páginas que casi llegan a la primera página

*Técnica · nivel intermedio*

Con los datos de Search Console y el mapa del sitio de la competencia, encuentra huecos y refuerza páginas que ya reciben impresiones en posiciones intermedias.

1. Exporta de Search Console las consultas con impresiones en posiciones 5 a 15 o en la segunda página.
2. Para encontrar preguntas largas, filtra las consultas con la opción Custom (regex) y la expresión ^\S+(\s+\S+){3,}$, que deja las de cuatro palabras o más. Search Console usa la sintaxis RE2.
3. Pide a Claude que detecte qué falta en esas páginas: precios, datos, comparaciones o respuestas directas.
4. Revisa el sitemap.xml público de un competidor para mapear sus temas y ver cuáles no cubres.
5. Reescribe y republica las páginas elegidas y vuelve a medir en unas semanas.
6. Al medir el cambio, filtra la misma página y la misma consulta en Search Console. Compara dos periodos de igual duración y anota clics e impresiones por separado. Registra cuándo publicaste para distinguir los periodos.

**Por qué ayuda:** Actualizar lo que casi funciona suele rendir más que crear contenido nuevo desde cero.

**Antes de usarla:** No copies textos de la competencia y, si conectas un servicio externo a Search Console, revisa qué permisos pide.

Fuentes: [Ayuda de Search Console: filtros avanzados del informe de rendimiento](https://support.google.com/webmasters/answer/17011165) · [Reel sobre analizar el SEO de la competencia](https://www.instagram.com/reel/De95jXvMeT7/) · [Carrusel sobre Claude y Search Console](https://www.instagram.com/p/Des4QLOkzYN/) · [Carrusel con seis hábitos de SEO con IA](https://www.instagram.com/p/DfQKl35CDD2/) · [Google Search Central, comparar periodos y páginas en Search Console](https://developers.google.com/search/docs/monitor-debug/debugging-search-traffic-drops)

### Preparar tus páginas para buscadores con IA (AEO y GEO)

*Técnica · nivel intermedio*

Haz que las respuestas importantes sean fáciles de encontrar y comprueba cómo Google puede acceder a la página. Registra por separado lo que observas en otros asistentes.

1. Comprueba que robots.txt y la configuración de Cloudflare no bloqueen a OAI-SearchBot ni a PerplexityBot.
2. Reescribe el primer párrafo de tus páginas principales para que responda la pregunta de forma directa.
3. Haz a un asistente con búsqueda las preguntas típicas de tus compradores y anota qué fuentes cita.
4. Lleva una hoja con cada palabra clave, el prompt equivalente de un comprador y si apareces en Google, en IA o en ninguno.
5. En Google Search Console, inspecciona una URL propia y confirma que la versión que puede rastrearse muestra la misma información que una persona lee en el navegador. Usa la guía específica de cada otro asistente para revisar sus requisitos.
6. Si la página incluye datos estructurados, como información de un producto que leen los buscadores, compara su nombre, precio y disponibilidad con lo que ve el visitante. Prueba una URL pública propia o un fragmento de código de ejemplo con la herramienta de resultados enriquecidos de Google.
7. Si tu sitio ya usa IndexNow, verifica la propiedad y comunica una sola URL propia que acaba de cambiar a través de la integración. Guarda la respuesta del envío. Comprueba el rastreo y la aparición en resultados por separado.
8. Si tienes un negocio local, compara su horario y datos de contacto en el sitio y en Google Business Profile. Corrige una discrepancia concreta y conserva la fecha de actualización para volver a comprobarla.

**Por qué ayuda:** Relaciona cada cambio de contenido con una comprobación que puedes repetir y evita atribuirle efectos que aún no has medido.

**Antes de usarla:** Google recomienda aplicar sus fundamentos de SEO en Search. La aparición en una respuesta varía por consulta y momento. Un envío a IndexNow comunica un cambio a motores participantes. El acuse no garantiza indexación ni aparición en una respuesta de IA.

Fuentes: [Guía de Google para las funciones de búsqueda con IA](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) · [OpenAI: rastreadores, incluido OAI-SearchBot](https://developers.openai.com/api/docs/bots) · [Perplexity: rastreadores PerplexityBot y Perplexity-User](https://docs.perplexity.ai/docs/resources/perplexity-crawlers) · [IndexNow, documentación de envío de una URL propia](https://www.indexnow.org/documentation) · [Google, directrices de datos estructurados](https://developers.google.com/search/docs/appearance/structured-data/sd-policies) · [Google, prueba de resultados enriquecidos](https://search.google.com/test/rich-results)

### Encontrar dónde abandonan los usuarios con exploraciones de GA4

*Técnica · nivel intermedio*

Las exploraciones de embudo y de rutas de Google Analytics 4 muestran en qué paso se pierden las visitas antes de convertir y qué recorrido siguen.

1. Define los pasos de conversión: llegada, interés, formulario o compra.
2. Crea una exploración de embudo y observa en qué paso cae más gente.
3. Usa la exploración de rutas para ver qué páginas visitan antes de irse.
4. Compara cohortes por fecha de llegada y exporta a BigQuery si necesitas análisis más profundos.

**Por qué ayuda:** Arreglar el paso donde se pierde la gente suele rendir más que comprar más tráfico.

**Antes de usarla:** Requiere eventos bien configurados. La exportación a BigQuery tiene un sandbox sin coste con límites; si los superas o usas la exportación continua, Google Cloud cobra.

Fuentes: [Ayuda de Google Analytics: exploración de embudos de conversión](https://support.google.com/analytics/answer/9327974?hl=es) · [Ayuda de Google Analytics: exploración de rutas](https://support.google.com/analytics/answer/9317498?hl=es) · [Ayuda de Google Analytics: exportación a BigQuery](https://support.google.com/analytics/answer/9358801?hl=es)

### Prospectar con un agente que redacta pero no envía solo

*Técnica · nivel intermedio*

Agentes de código abierto investigan negocios, redactan mensajes personalizados y ayudan a fijar precio y metas, pero cada envío lo aprueba una persona.

1. Define qué vendes, a quién, tu primer precio y una meta semanal de ventas.
2. Empieza por contactos cercanos y tu comunidad antes que por desconocidos.
3. Deja que el agente investigue cada negocio y redacte un mensaje que mencione algo real de él.
4. Revisa y aprueba cada mensaje, con un límite diario de envíos.

**Por qué ayuda:** Combina la rapidez del agente con el criterio humano y reduce el riesgo de parecer spam.

**Antes de usarla:** El correo en frío está regulado (por ejemplo, el RGPD en Europa y leyes antispam locales); revisa la normativa antes de enviar.

Fuentes: [Repositorio de Sellbird (antes Harvey)](https://github.com/ethanplusai/sellbird) · [Repositorio de skills para los primeros clientes](https://github.com/slavingia/skills) · [Reel sobre el coach de primeros clientes](https://www.instagram.com/reel/De7Lmvagio-/)

### Hacer tu sitio consultable por agentes con Search for Agents

*Técnica · nivel intermedio*

Si tu dominio ya pasa por Cloudflare, un interruptor crea un buscador en /.well-known/search que devuelve tus páginas en Markdown para que los agentes las consulten sin rastrear todo el sitio.

1. Confirma que tu dominio usa Cloudflare y revisa el uso mensual incluido en la tabla de precios de AI Search.
2. En el panel, abre el dominio, entra en Overview > Quick Actions y activa Search for Agents. Espera a que termine la indexación.
3. Haz una consulta con una pregunta que tu sitio responda, siguiendo el comando de abajo. Comprueba que la respuesta trae texto de tus páginas.
4. Si quieres que las respuestas en Markdown también lleven los datos de descubrimiento, activa Markdown for Agents. Revisa que tus reglas de bots y del WAF no bloqueen a los agentes que sí quieres admitir.

**Por qué ayuda:** Los agentes leen tu contenido desde una fuente oficial y con menos peticiones que si recorren el sitio página por página.

**Antes de usarla:** La función está en beta. El cobro de AI Search está activo desde el 1 de diciembre de 2026 y cada cuenta tiene un uso incluido limitado al mes. Indexa solo contenido que ya quieras publicar. El buscador devuelve tus textos, no respuestas generadas, y respeta los ajustes de bots y del WAF del dominio.

**Comando — Probar el buscador del sitio** (Terminal. Cambia example.com por tu dominio y la pregunta por una que responda tu sitio):

```text
curl --get "https://example.com/.well-known/search" --data-urlencode "q=How do I verify webhook signatures?"
```

Devuelve en Markdown los fragmentos de tus páginas que responden la consulta.

Fuentes: [Cloudflare: anuncio de Search for Agents](https://developers.cloudflare.com/changelog/post/2026-11-25-search-for-agents/) · [Guía de Search for Agents](https://developers.cloudflare.com/ai-search/how-to/search-for-agents/) · [Límites y precios de AI Search](https://developers.cloudflare.com/ai-search/platform/limits-pricing/) · [Markdown for Agents](https://developers.cloudflare.com/fundamentals/reference/markdown-for-agents/)

### Estimar intención de compra con respuestas libres y similitud semántica

*Técnica · nivel avanzado*

En vez de pedir a un modelo una nota del 1 al 5, pídele una reacción escrita en el papel de un cliente y compárala con frases de referencia mediante embeddings para obtener una distribución de respuestas.

1. Escribe el concepto del producto y varios perfiles de cliente ficticios. Para cada perfil, pide al modelo una reacción breve en texto libre: si lo compraría y por qué.
2. Redacta cinco frases de referencia, una por cada punto de la escala, desde «seguro que no lo compraría» hasta «seguro que lo compraría».
3. Calcula con un modelo de embeddings la similitud de cada reacción con las cinco frases y conviértela en probabilidades por punto. La biblioteca de PyMC Labs implementa este paso.
4. Antes de decidir nada, compara la distribución con una encuesta real pequeña. Cambia la redacción de las frases de referencia y observa cuánto se mueve el resultado.

**Por qué ayuda:** Pedir números directos tiende a concentrar las respuestas en el centro de la escala. Los autores reportan que, en 57 encuestas con 9.300 respuestas humanas, el método alcanzó el 90 % de la fiabilidad test-retest humana.

**Antes de usarla:** El estudio usó encuestas de productos de cuidado personal con respuestas humanas como referencia. Una muestra sintética no sustituye a clientes reales y el resultado depende de cómo redactes las frases de referencia.

Fuentes: [Artículo en arXiv sobre Semantic Similarity Rating](https://arxiv.org/abs/2510.08338) · [Implementación de PyMC Labs](https://github.com/pymc-labs/semantic-similarity-rating)

### Dibujar una campaña antes de invertir

*Técnica · nivel inicial*

Practica con un ejemplo ficticio para distinguir el objetivo, las agrupaciones y los anuncios en Meta Ads y Google Ads antes de configurar presupuesto.

1. Elige un objetivo para un negocio ficticio. Por ejemplo, recibir solicitudes de horario para un taller de dibujo.
2. En Meta, anota el objetivo en la campaña, la audiencia y ubicaciones en el conjunto, y la imagen, el texto y el destino en el anuncio. El presupuesto puede estar en la campaña o en el conjunto, según la configuración.
3. En Google Ads, dibuja la cuenta, la campaña y el grupo de anuncios. Para una campaña de búsqueda, reúne anuncios por tema y apunta qué palabras clave sirven para esa agrupación.
4. Intercambia tu boceto con otra persona. Pídele que identifique dónde cambiarías la audiencia o el tema y dónde corregirías el texto de un anuncio.

**Por qué ayuda:** Ayuda a cambiar el nivel correcto al comparar resultados o corregir una campaña.

**Antes de usarla:** El boceto se puede hacer en papel sin cuenta ni gasto. Los ajustes y niveles visibles dependen del tipo de campaña.

Fuentes: [Estructura de campañas de Meta Ads Manager](https://en-gb.facebook.com/business/m/ads-manager-guide/creating-ads) · [Estructura de cuenta y campañas de Google Ads](https://support.google.com/google-ads/answer/1704396?hl=es)

### Escribir un anuncio con AIDA y un beneficio comprobable

*Técnica · nivel inicial*

Escribe cuatro frases para atraer atención, sostener interés, mostrar un beneficio con evidencia y proponer una acción clara.

1. Escoge un producto de prueba y a quién le interesa. Para un taller ficticio de dibujo, abre con una pregunta sobre la primera clase.
2. Cuenta qué aprenderá la persona y muestra un resultado que pueda comprobar, como los temas que figuran en el programa del taller.
3. Escribe una sola acción e indica qué verá al pulsarla. Si el enlace abre un calendario, pide consultar los horarios.
4. Lee las cuatro frases a otra persona y pídele que señale el beneficio, la evidencia y el paso siguiente. Ajusta lo que resulte ambiguo.

**Por qué ayuda:** Permite comprobar si el mensaje explica el beneficio y deja claro cómo continuar.

**Antes de usarla:** No atribuyas resultados ni plazos que tu ejemplo no pueda demostrar. Puedes practicar con un borrador local.

Fuentes: [Mailchimp, modelo AIDA y sus cuatro etapas](https://mailchimp.com/resources/aida-model/)

### Revisar cómo aparece tu negocio en Google Maps

*Técnica · nivel inicial*

Comprueba que tu ficha en Maps muestra datos útiles y vigentes antes de invertir en publicidad o contratar servicios de posicionamiento.

1. Busca el negocio en Google Maps y abre su ficha. Anota si el teléfono, los horarios, el enlace web y la categoría coinciden con la información del negocio.
2. Si administras el negocio, abre el Perfil de Empresa y revisa si está verificado. Corrige primero un dato que cambiaría la decisión de un cliente, como el horario del sábado.
3. Cuando se publique la actualización, abre la ficha pública desde otro navegador o teléfono. Comprueba que se ve el dato nuevo y que el enlace abre el sitio correcto.
4. Si alguien ofrece garantizar el primer lugar, abre la ayuda de Google y revisa los factores de búsqueda local. Para seguir tu trabajo, guarda la consulta, la fecha y la ubicación aproximada desde la que revisaste la ficha.

**Por qué ayuda:** Una ficha coherente ayuda a decidir si visitar o contactar el negocio y facilita corregir datos que Google puede mostrar en Maps y en la búsqueda.

**Antes de usarla:** La posición en búsquedas locales puede cambiar por relevancia, distancia y notoriedad. Confirma las políticas de Google antes de editar un perfil.

Fuentes: [Ayuda de Google, mejorar el posicionamiento local](https://support.google.com/business/answer/7091?hl=es)


## 💼 Negocio, inmobiliario y finanzas

Decisiones, precios, análisis de propiedades e investigación financiera, sin promesas de ganancia.

### Anuncios inmobiliarios que filtran compradores desde el inicio

*Técnica · nivel intermedio*

Pon ubicación, presupuesto y tipo de propiedad en los primeros segundos del anuncio para atraer compradores calificados en lugar de curiosos.

1. Revisa en la Biblioteca de Anuncios de Meta los anuncios inmobiliarios que llevan más tiempo activos y estudia sus primeros segundos.
2. Escribe el gancho con ubicación, presupuesto o enganche y tipo de propiedad.
3. Ordena el anuncio en gancho, oportunidad, diferenciador y llamada a la acción.
4. Mide citas calificadas, no solo la cantidad de mensajes recibidos.

**Por qué ayuda:** Un mensaje específico aleja a quien no puede comprar y ahorra tiempo al equipo de ventas.

**Antes de usarla:** Si hablas de plusvalía o rentas, usa datos comprobables y no prometas rendimientos. En EE. UU., Canadá y varios países de Europa los anuncios de vivienda son una categoría especial: no puedes segmentar por edad, género ni código postal y el radio mínimo es de 15 millas o 25 km (15 km en Europa).

Fuentes: [Meta: categorías especiales de anuncios (vivienda)](https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/special-ad-category) · [Ayuda de Meta: qué es la Biblioteca de anuncios](https://www.facebook.com/help/259468828226154) · [Carrusel sobre anuncios que atraen compradores](https://www.instagram.com/p/De3AqlLGjNX/)

### Distinguir el precio pedido del valor de mercado de una vivienda

*Técnica · nivel inicial*

El precio de un anuncio es lo que pide el vendedor; el valor lo marca el mercado. Compara con propiedades similares antes de opinar o fijar un precio.

1. Reúne propiedades comparables de la misma zona y tamaño.
2. Ajusta por ubicación, características, demanda y tiempo en el mercado.
3. Ante un precio que parece alto, pregunta siempre comparado con qué.
4. Usa las estimaciones automáticas como rango orientativo, no como avalúo.

**Por qué ayuda:** Evita sobrevalorar o malvender y da argumentos claros en una negociación.

**Antes de usarla:** Una estimación automatizada no sustituye un avalúo formal cuando lo exige un banco, un notario o un juicio.

Fuentes: [IVSC: glosario de las Normas Internacionales de Valuación](https://ivsc.org/standards-glossary/) · [CFPB: por qué varían las valuaciones de una vivienda](https://www.consumerfinance.gov/ask-cfpb/why-did-i-receive-different-valuations-during-the-mortgage-loan-application-process-en-1875/)

### Analizar un terreno con mapas web y fotogrametría abierta

*Técnica · nivel intermedio*

Antes de diseñar, revisa el entorno con mapas 3D, sol y sombra, capas exportables y topografía, y usa fotogrametría con dron si necesitas tu propio modelo.

1. Explora el sitio en un mapa 3D con sol y sombra según la hora, por ejemplo en F4map.
2. Exporta edificios, vialidades y vegetación de la zona a DWG con una herramienta como maps.rayon.design.
3. Obtén el perfil topográfico del terreno, por ejemplo con TopoExport.
4. Si vuelas un dron, procesa las fotos con WebODM para obtener mapas, nubes de puntos y modelos 3D.

**Por qué ayuda:** Reúne en poco tiempo un contexto que antes exigía varios días y varias herramientas.

**Antes de usarla:** La precisión y la cobertura varían por país y herramienta; verifica con un levantamiento oficial antes de usar los datos en un proyecto formal.

Fuentes: [Repositorio de WebODM](https://github.com/WebODM/WebODM) · [TopoExport](https://topoexport.com/) · [F4map](https://f4map.com) · [Mapas de Rayon](https://maps.rayon.design)

### Hacer un premortem antes de arrancar un plan

*Técnica · nivel inicial*

Imagina que tu plan fracasó dentro de un año y escribe por qué. Así aparecen riesgos que, al preguntar qué podría fallar, suelen pasarse por alto.

1. Escribe el plan con cifras concretas para los próximos 12 meses.
2. Imagina que fracasó por completo y anota cinco causas en tiempo pasado.
3. Marca cuáles de esas causas ya conocías hoy.
4. Ajusta el plan para atender primero las causas marcadas.

**Por qué ayuda:** Ponerse en el escenario del fracaso cambia la defensa del plan por la explicación de sus puntos débiles.

**Antes de usarla:** La mejora de alrededor de 30 % que suele citarse procede de un estudio de 1989 que no se pudo consultar; tómala como no verificada.

Fuentes: [Gary Klein: Performing a Project Premortem (Harvard Business Review, 2007)](https://hbr.org/2007/09/performing-a-project-premortem)

### Validar una estrategia con datos históricos antes de arriesgar dinero

*Técnica · nivel avanzado*

Como ejercicio de investigación, prueba una idea con backtesting y con pruebas contra ruido o periodos posteriores, para descartar resultados que solo son azar.

1. Programa la regla en un framework de backtesting como NautilusTrader, VectorBT o Lumibot.
2. Calcula con velas ya cerradas y deja los números a un motor determinista, no al modelo de lenguaje.
3. Repite la optimización sobre datos barajados (prueba de permutación) y valida en periodos posteriores (walk-forward).
4. Si la estrategia rinde igual sobre ruido, descártala; mientras aprendes, opera solo en cuenta de papel.

**Por qué ayuda:** Separa ideas con alguna base de las que solo encajan con el pasado por casualidad.

**Antes de usarla:** No es asesoría financiera: los rendimientos citados en las fuentes no están verificados y un buen backtest no garantiza resultados futuros.

Fuentes: [Repositorio de NautilusTrader](https://github.com/nautechsystems/nautilus_trader) · [Repositorio de VectorBT](https://github.com/polakowo/vectorbt) · [Publicación sobre validación de estrategias](https://x.com/RohOnChain/status/2121262884105974022)

### Investigar con agentes de trading en papel y límites que no pueden editar

*Técnica · nivel avanzado*

Si experimentas con varios agentes que analizan mercados, trabaja en cuenta de práctica, con un agente escéptico, límites de riesgo fuera de su alcance y decisión final humana.

1. Usa un framework multiagente como TradingAgents solo con una cuenta de práctica.
2. Añade un agente escéptico que solo critique y nunca escriba la estrategia.
3. Guarda los límites de riesgo en un archivo que el bot no pueda modificar y valida cada orden con un script.
4. Registra cada decisión con su lección y nunca pegues claves de API en el chat.

**Por qué ayuda:** Las barreras técnicas protegen mejor que las instrucciones escritas en lenguaje natural.

**Antes de usarla:** No es asesoría financiera; las afirmaciones de rentabilidad de las fuentes no están verificadas y pasar a dinero real es decisión exclusiva de la persona.

Fuentes: [Repositorio de TradingAgents](https://github.com/TauricResearch/TradingAgents) · [Publicación sobre reglas para agentes de trading](https://x.com/51bodila/status/2119888296213958908) · [Publicación sobre una mesa de trading con agentes](https://x.com/51bodila/status/2120690095753715975)

### Entender la volatilidad asimétrica con dos movimientos ficticios

*Técnica · nivel intermedio*

Compara en papel el efecto de una subida y una caída de igual magnitud en un modelo de volatilidad simétrico y en un GJR-GARCH con efecto asimétrico positivo.

1. Imagina dos series iguales hasta hoy, con una sorpresa positiva de 2 puntos porcentuales en una y una sorpresa negativa de 2 puntos en la otra.
2. Eleva ambas sorpresas al cuadrado. En las dos obtienes 4. Con un peso hipotético de 0,10, el término compartido aporta 0,4 unidades de varianza en cada caso.
3. Añade un peso asimétrico hipotético de 0,15 solo al caso negativo. Su aporte adicional es 0,6. Con la misma varianza previa, el modelo simétrico da el mismo resultado en ambos casos y el modelo asimétrico da 0,6 unidades más al caso negativo.

**Por qué ayuda:** Muestra qué cambia cuando el modelo permite que el signo de una sorpresa influya en la volatilidad estimada.

**Antes de usarla:** Los pesos son ficticios. El ejercicio calcula aportes a la varianza, no predice el precio ni valida una estrategia de inversión.

Fuentes: [arch: modelo GJR-GARCH y término asimétrico](https://arch.readthedocs.io/en/stable/univariate/univariate_volatility_modeling.html#gjr-garch)

### Comparar las sombras de una maqueta en Blender

*Técnica · nivel intermedio*

Usa Sun Position para ver cómo cambia la sombra de una maqueta entre la mañana y la tarde. Basta una escena sencilla con un cubo, un suelo y una luz.

1. Con Blender 4.2 LTS o posterior, descarga Sun Position desde Blender Extensions. En Preferences → Get Extensions, abre el menú de la esquina superior derecha y elige Install from Disk. Selecciona el archivo .zip y activa la extensión.
2. Abre una escena de prueba. Deja el cubo sobre un plano grande, quita la luz predeterminada y agrega una luz de tipo Sun. En World Properties → Sun Position, selecciona Normal y elige esa luz en Sun Object.
3. En Location, usa Latitude 19.43, Longitude -99.13 y North Offset 0 para un ejemplo en Ciudad de México. En Time, configura el 21 de marzo de 2026, UTC Zone -6 y Time 9. Activa Rendered y guarda una captura desde una vista fija.
4. Cambia solo Time a 15 y guarda otra captura desde la misma vista. La sombra debe cambiar de dirección. Si no cambia, comprueba que Sun Object tenga asignada la luz y que el plano reciba la sombra.

**Por qué ayuda:** Mantener fija la geometría y la cámara permite atribuir el cambio de sombra a la hora. Puedes usar la misma prueba para comparar la orientación de dos propuestas.

**Antes de usarla:** Prueba ejecutada sin conexión con Blender 5.2.2 LTS y Sun Position 4.4.0. El ejercicio es gratuito y se ejecuta en tu equipo. Puedes hacerlo sin cuenta, suscripción, API ni modelo de IA. Es una simulación visual aproximada. Para un proyecto real, confirma el norte, la zona horaria y las edificaciones vecinas.

Fuentes: [Blender Extensions, Sun Position](https://extensions.blender.org/add-ons/sun-position/) · [Manual de Blender, instalación de extensiones](https://docs.blender.org/manual/en/4.5/editors/preferences/extensions.html) · [Manual de Blender, posición solar y orientación](https://docs.blender.org/manual/en/4.1/addons/lighting/sun_position.html) · [Manual de Blender, modos de sombreado](https://docs.blender.org/manual/en/4.5/editors/3dview/display/shading.html)


## ⚙️ Automatización y utilidades

Documentar procesos, automatizar tareas repetitivas y autoalojar herramientas con criterio.

### Separar al agente que construye del que evalúa

*Técnica · nivel avanzado*

En trabajos largos con agentes, quien construye no debe aprobar su propio resultado: un crítico nuevo responde sí o no y lista los problemas más graves.

1. Divide el prompt en secciones: rol, encargo, construcción, revisión y entregables.
2. Al cerrar cada etapa, abre un crítico sin el contexto previo que responda sí o no y enumere hasta cinco problemas por gravedad.
3. Para decisiones de gusto, pide una comparación A/B en lugar de una calificación.
4. En planes de negocio, añade un rol de inversor escéptico, y muestra para aprobación humana cualquier lista o correo antes de enviarlo.

**Por qué ayuda:** Reduce la autocomplacencia del modelo y hace visibles los fallos antes de entregar.

**Antes de usarla:** Más etapas y más esfuerzo consumen más tokens. Un revisor al que se le pide encontrar problemas siempre encuentra algo: pídele que se limite a lo que afecta al resultado.

**Comando — Subir el nivel de esfuerzo** (Dentro de una sesión de Claude Code):

```text
/effort high
```

Aumenta el esfuerzo de razonamiento del modelo en la sesión; no instala nada, pero consume más tokens.

Fuentes: [Anthropic: flujo evaluador-optimizador](https://www.anthropic.com/research/building-effective-agents) · [Buenas prácticas de Claude Code: revisar contra la especificación](https://code.claude.com/docs/en/best-practices#review-against-your-spec)

### Documentar el proceso antes de automatizarlo

*Recomendación · nivel intermedio*

Antes de automatizar una empresa, diagnostica qué falla, dibuja el proceso actual y el deseado, especifica qué se construye y planea cómo lo adoptará el equipo.

1. Mapea qué mensajes, solicitudes o datos quedan hoy sin respuesta o se pierden.
2. Dibuja paso a paso el proceso actual y el futuro.
3. Escribe un documento de requisitos con lo que se construye y los resultados esperados, y un plan de implementación por etapas.
4. Planea la capacitación y un ciclo de revisión periódica para que la automatización no se abandone.
5. Antes de activar el flujo, pruébalo con una solicitud ficticia completa y otra con un dato obligatorio vacío. Comprueba que la primera continúa y la segunda queda para revisión humana. En Activepieces, cada paso se prueba con Test Step y el flujo no se ejecuta hasta pulsar Publish.

**Por qué ayuda:** Sin diagnóstico ni plan de adopción, muchas automatizaciones dejan de usarse en pocos meses.

**Antes de usarla:** Ajusta el nivel de detalle de los documentos al tamaño del proyecto. Antes de probar pasos que escriben o envían mensajes, conecta cuentas de prueba: la documentación de Activepieces no indica que la prueba use datos simulados.

Fuentes: [Activepieces: probar cada paso al construir un flujo](https://www.activepieces.com/docs/flows/passing-data) · [Activepieces: publicar un flujo](https://www.activepieces.com/docs/flows/publishing-flows)

### Convertir una tarea repetitiva en una automatización reutilizable

*Idea · nivel inicial*

Cuando repitas una tarea por tercera vez, muéstrasela al agente una vez, grabándola o describiéndola, para guardarla como una skill que pueda repetir.

1. Lista las tareas que haces varias veces por semana.
2. Elige una corta y de bajo riesgo, como subir un archivo y llenar sus datos.
3. Grábala una vez con Record & Replay de ChatGPT o Codex en un Mac, o descríbela paso a paso, para que el agente la convierta en una skill.
4. Supervisa las primeras ejecuciones antes de dejarla correr sola.

**Por qué ayuda:** Mostrar una tarea una vez es más rápido que escribir instrucciones detalladas cada vez.

**Antes de usarla:** Record & Replay solo funciona en macOS y requiere tener Computer Use activado. Limita los permisos del agente sobre tus cuentas y supervisa las primeras ejecuciones.

Fuentes: [OpenAI: Record & Replay](https://learn.chatgpt.com/docs/extend/record-and-replay)

### Digitalizar documentos escaneados en tu propia computadora

*Técnica · nivel intermedio*

Herramientas de OCR de código abierto convierten PDF escaneados en texto estructurado, conservando tablas y fórmulas, sin que los archivos salgan del equipo.

1. Prueba la calidad en la demo pública con un documento que no sea sensible.
2. Instala la herramienta en tu equipo para procesar documentos privados.
3. Exporta el resultado a Markdown o a texto estructurado.
4. Pásalo a un asistente para resumirlo o a tu sistema de búsqueda sobre documentos (RAG).
5. Para probar OCR en CPU, abre la guía de LiteParse con OCRia-nano. Prepara una página ficticia con dos columnas y una tabla pequeña. Compara el Markdown con el original para detectar filas, columnas o caracteres que cambiaron de orden. Revisa la licencia de los pesos si incorporarás esa variante a un producto.

**Por qué ayuda:** Protege la privacidad y evita preparar los PDF a mano.

**Antes de usarla:** Una demo en línea sí sube el archivo; revisa la licencia y los requisitos de hardware antes de usarla en un negocio.

Fuentes: [Repositorio de Unlimited OCR](https://github.com/baidu/Unlimited-OCR) · [Repositorio de pdf-craft](https://github.com/oomol-lab/pdf-craft) · [Repositorio de PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) · [LlamaIndex: OCRia-nano, ejecución en CPU y licencia de los pesos](https://huggingface.co/llamaindex/OCRia-nano)

### Reemplazar suscripciones con software autoalojado y su mantenimiento

*Recomendación · nivel intermedio*

Muchas apps de pago tienen alternativas de código abierto que puedes alojar tú, pero hay que sumar copias de seguridad, actualizaciones y acceso seguro.

1. Anota qué funciones usas de verdad en la app de pago.
2. Instala la alternativa en paralelo (por ejemplo Paperless-ngx, Vaultwarden, Syncthing o Stirling-PDF) y prueba esas funciones.
3. Define copias de seguridad, actualizaciones y un acceso remoto seguro, por ejemplo por VPN.
4. Revisa la licencia (algunas son AGPL) antes de ofrecerla como servicio a terceros.

**Por qué ayuda:** Da control sobre tus datos y reduce gastos fijos cuando el mantenimiento está previsto.

**Antes de usarla:** Un gestor de contraseñas o de documentos autoalojado y mal mantenido es un riesgo de seguridad; si no puedes mantenerlo, quizá convenga el servicio de pago.

Fuentes: [Repositorio de Paperless-ngx](https://github.com/paperless-ngx/paperless-ngx) · [Repositorio de Vaultwarden](https://github.com/dani-garcia/vaultwarden) · [Carrusel con diez repos que reemplazan suscripciones](https://www.instagram.com/p/DePQ2O3ElPy/)

### Quitar software preinstalado con opción de revertir

*Técnica · nivel avanzado*

Herramientas abiertas permiten desactivar apps de fábrica en Android o Android TV y procesos en Windows, siempre que antes guardes una forma de volver atrás.

1. Haz una copia de seguridad del teléfono o crea un punto de restauración en Windows.
2. Activa la depuración USB o por red en el dispositivo si la herramienta usa ADB.
3. Desactiva primero solo los paquetes marcados como seguros y prueba el equipo.
4. Revierte desde la misma herramienta si algo deja de funcionar.

**Por qué ayuda:** Libera recursos y reduce la telemetría sin necesidad de root.

**Antes de usarla:** Quitar paquetes del sistema puede romper funciones o actualizaciones; avanza paquete por paquete.

Fuentes: [Repositorio de UAD-ng](https://github.com/Universal-Debloater-Alliance/universal-android-debloater-next-generation) · [Repositorio de cleanyourtv](https://github.com/gathin23/cleanyourtv) · [Repositorio de OptimizerDuck](https://github.com/itsfatduck/optimizerDuck)

### Elegir entre plantilla, borrador y automatización

*Técnica · nivel inicial*

Clasifica cada paso por frecuencia, tiempo y daño posible para empezar por un cambio fácil de revisar.

1. Mide durante varios casos cuánto tarda cada paso y quién puede corregir un error.
2. Usa una plantilla si el resultado siempre tiene la misma forma. Pide un borrador con revisión si necesita criterio.
3. Automatiza primero un paso repetitivo, reversible y fácil de comprobar. Ensaya con entradas ficticias y guarda el resultado esperado.

**Por qué ayuda:** La frecuencia ayuda a detectar ahorro y la facilidad de revertir define cuánto control necesita el paso.

**Antes de usarla:** Antes de conectar cuentas, ensaya con datos inventados. Revisa por separado los cambios de permisos, envíos, borrados y pagos.

Fuentes: [Cuándo conviene usar un agente](https://www.anthropic.com/research/building-effective-agents)

### Crear un chat local para tu portafolio

*Técnica · nivel intermedio*

Prueba un chat entre dos pestañas para mostrar que tu servidor recibe mensajes, los reparte y sigue funcionando cuando se cierra una conexión.

1. Crea un proyecto de ejemplo con Python y uv. Instala FastAPI desde la guía oficial y abre el ejemplo de varias conexiones con WebSockets. Un WebSocket mantiene abierta la comunicación entre el navegador y el servidor.
2. Sirve la página de ejemplo solo en tu equipo y ábrela en dos pestañas. Envía «Hola, equipo» desde la primera y confirma que aparece en la segunda sin recargar.
3. Cierra una pestaña. Abre otra y envía un mensaje nuevo. Confirma que el servidor sigue respondiendo. Si quieres automatizar esa comprobación, usa el TestClient de la guía oficial.
4. En el README de tu proyecto, indica cómo iniciar la demo y qué ocurre al enviar un mensaje o cerrar una pestaña.

**Por qué ayuda:** La demo deja ver una función completa y una comprobación que otra persona puede repetir.

**Antes de usarla:** El ejemplo mantiene sus conexiones en memoria. Para esta prueba basta tu equipo con Python y uv. Usa texto ficticio y conserva el servidor en tu máquina.

**Comando — Añadir FastAPI al proyecto de prueba** (En la terminal del proyecto de prueba inicializado con uv):

```text
uv add "fastapi[standard-no-fastapi-cloud-cli]"
```

Instala FastAPI y sus dependencias estándar y actualiza el archivo de versiones del proyecto. Deja fuera la herramienta de despliegue en FastAPI Cloud.

Fuentes: [Instalación de FastAPI](https://fastapi.tiangolo.com/tutorial/) · [Ejemplo de WebSockets con FastAPI](https://fastapi.tiangolo.com/es/advanced/websockets/) · [Prueba de WebSockets con TestClient](https://fastapi.tiangolo.com/es/advanced/testing-websockets/)

### Guardar una instrucción para repetirla con Gemini en Chrome

*Técnica · nivel inicial*

Guarda como skill una instrucción que usas a menudo en páginas web. Puedes llamarla manualmente y comprobar qué skill usó Gemini.

1. En Chrome de escritorio abre una página pública, como el horario de un museo. Comprueba si tu cuenta muestra Ask Gemini. Google documenta sus requisitos de región, idioma y cuenta.
2. Pide a Gemini una skill llamada horarios-publicos. Indícale que copie el horario, incluya el enlace y escriba «sin dato» cuando la página no indique un día. Revisa y guarda las instrucciones.
3. Abre la página pública de otro museo y escribe / seguido del nombre de la skill en el panel. Si tu versión muestra una etiqueta con el nombre de la skill, comprueba que coincide.
4. Compara las horas y el enlace con la página. Corrige las instrucciones si el resultado omitió un dato o completó uno que no estaba publicado.

**Por qué ayuda:** Repites la misma tarea en páginas distintas con un formato estable y un modo de comprobar el resultado.

**Antes de usarla:** La prueba usa una cuenta personal con Gemini en Chrome ya habilitado y no necesita una clave de API. Comprueba si está disponible antes de empezar. Usa una pestaña pública: la función trabaja con el contenido de la pestaña activa.

Fuentes: [Google, crear y ejecutar skills en Gemini en Chrome](https://support.google.com/gemini/answer/16988996) · [Google, disponibilidad y requisitos de Gemini en Chrome](https://support.google.com/gemini/answer/17140089) · [Google, ideas y ejemplos para guardar instrucciones en Chrome](https://blog.google/innovation-and-ai/technology/ai/google-ai-tips-2026/)

## Sitios y servicios útiles

### 🎨 Diseño e inspiración

- [Mobbin](https://mobbin.com): Biblioteca de pantallas reales de apps para inspirarte en flujos y patrones de interfaz.
- [60fps.design](https://60fps.design): Colección de animaciones de apps iOS analizadas cuadro a cuadro para tomar ideas de movimiento.
- [Recent (antes Godly)](https://recent.design/): Feed de inspiración visual con webs, interfaces, branding, motion e iconos; sustituye a Godly.
- [Landdding](https://landdding.com): Galería de diseños de webs y páginas de aterrizaje con filtros por categoría, plataforma y color.
- [BeUI](https://beui.dev): Componentes de interfaz animados que puedes reutilizar en proyectos web.
- [Ruixen UI](https://ruixen.com): Secciones de React para páginas de aterrizaje en proyectos con shadcn; incluye un servidor MCP para usarlas desde un agente.
- [Impeccable](https://impeccable.style): Vocabulario y comandos de diseño para pedir a un agente que revise y pula interfaces.
- [Font In Logo](https://fontinlogo.com): Muestra qué tipografías usan logotipos conocidos; muchas coincidencias son aproximadas y algunas tarjetas son promocionadas.

### 🛠️ Herramientas para agentes

- [Hooks de Claude Code](https://code.claude.com/docs/en/hooks): Documentación oficial para ejecutar comprobaciones automáticas antes o después de cada acción del agente.
- [Advisor de Claude Code](https://code.claude.com/docs/en/advisor): Documentación del modo que consulta a un modelo más potente solo en decisiones clave.
- [Antigravity](https://antigravity.google): Plataforma de Google con app, CLI, IDE y SDK de agentes que programan y usan el navegador; desde el 18 de junio de 2026 incluye el acceso individual que antes tenía Gemini CLI.
- [Browser Use](https://browser-use.com): Navegadores en la nube para que un agente complete tareas en sitios web.
- [Breken](https://breken.ai): Simula usuarios sintéticos sobre tu app para encontrar fallos antes de lanzarla.
- [Agent Skills](https://agentskills.io/): Especificación abierta del formato de skills que leen varios agentes: estructura de SKILL.md, metadatos y carga progresiva.

### 📚 Aprender y documentación

- [Guía de prompting de Claude](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2): Guía oficial de Anthropic con técnicas para dar instrucciones a los modelos Claude actuales.
- [Componentes de la memoria de un agente](https://www.anthropic.com/research/components-of-agent-memory): Artículo de Anthropic sobre cómo se organiza y consolida la memoria de un agente.
- [Agentes siempre activos](https://claude.com/resources/articles/building-always-on-agents): Guía de Anthropic con las cinco piezas de un agente que trabaja de forma continua: bandeja de eventos, temporizadores, memoria, permisos y bandeja de salida.
- [Modern Web Guidance](https://developer.chrome.com/blog/modern-web-guidance-recap): Resumen de buenas prácticas web actuales de los navegadores principales, con skill para agentes.
- [prompts.chat](https://prompts.chat): Biblioteca comunitaria de prompts, skills y flujos que puedes adaptar; también se puede autoalojar.
- [Vibe coding para ciencia de datos](https://www.leonpalafox.com/teaching/vibe-coding/): Material docente con reglas prácticas y un generador de prompts para programar con IA.
- [Seguridad de agentes persistentes](https://developers.openai.com/blog/securing-persistent-agents-like-openclaw-at-openai): Artículo de OpenAI sobre cómo proteger agentes que funcionan de forma continua.
- [Teachable Machine](https://teachablemachine.withgoogle.com/): Herramienta web de Google para entrenar sin programar un reconocedor sencillo de imágenes, sonidos o posturas con tus propios ejemplos.
- [ByteByteGo Big Archive · Diseño de sistemas](https://blog.bytebytego.com/p/free-system-design-pdf-158-pages): PDF gratuito en inglés (edición 2025) con diagramas de diseño de sistemas; sirve para dibujar cómo viaja una petición. Pesa más de 200 MB.
- [LLM Visualization](https://bbycroft.net/llm): Recorrido interactivo en 3D por un modelo tipo GPT, capa por capa, desde el navegador y sin cuenta; el código es abierto (MIT).

### 🧪 Modelos y proveedores

- [NVIDIA Build](https://build.nvidia.com): Catálogo de NVIDIA para probar por API o en el navegador modelos propios y de terceros; revisa límites y condiciones.
- [Kimi](https://kimi.com): Asistente de IA con herramientas para presentaciones, hojas de cálculo, webs e investigación.

### 🎬 Contenido y medios

- [Reto open source de ComfyUI](https://comfy.org/open-source-higgsfield): Proyectos ganadores de un reto de ComfyUI con flujos abiertos de imagen y video.

### 📣 Marketing y redes

- [Volume](https://tryvolume.app/): Servicio de pago que busca en TikTok e Instagram publicaciones que superan su promedio y las ofrece por MCP para estudiar formatos con tu agente.

