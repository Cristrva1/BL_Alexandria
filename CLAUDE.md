@AGENTS.md

## Específico de Claude Code

- Al cerrar el turno, Stop verifica el commit y los archivos del worktree activo. Si falla, informa del resultado y vuelve a comprobar los cambios que lo corrijan.
- En `.claude/verificacion.json`, `comandos` es una lista obligatoria de comandos y `timeoutSegundos` es el presupuesto total en segundos (900 por defecto). El registro de Stop lo acota a 840 segundos para informar el resultado antes del límite exterior de 900.
- Stop requiere `node`, `git` y `uv` en `PATH`, y también `python` en Windows para terminar el árbol de procesos al vencer el plazo. Prepara las dependencias de desarrollo con `uv sync --locked`. La comprobación automática de pytest usa la caché local de uv y solo comunica su resultado. Para obtener el diagnóstico completo en su terminal, el usuario puede ejecutar `node .claude/hooks/verificar.mjs --ci`.
- En Claude Desktop, inicia `alexandria-docs` en el menú Preview con `python` en `PATH`. La vista sirve `docs/` en `127.0.0.1`. Usa el `PORT` asignado por Desktop (entero entre 1 y 65535) o 8765 al ejecutarla desde la terminal.
