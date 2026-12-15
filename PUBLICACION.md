# Publicar Alexandría desde un árbol limpio

La persona que mantiene el catálogo valida el commit, revisa la integración en GitHub y comprueba el contenido que recibe el lector. GitHub Actions permanece desactivado. Los archivos de `.github/workflows/` se conservan como referencia. La actualización de métricas es manual.

## Preparar la revisión

1. Trae `origin/main` con `git fetch origin main`. Usa una rama aislada y revisa las PR y los cambios locales antes de integrar trabajo de otra persona. Si hay archivos sin dueño confirmado, consérvalos en su árbol.
2. Edita las fuentes, incluidos los dos índices, las fichas de curaduría o las plantillas de `src/repo_intelligence/`. Mantén evidencias privadas y borradores fuera de las salidas públicas. Las guías y el menú reconocen sus archivos mediante manifiestos de generación. Ante una colisión, guarda el trabajo manual y corrige la fuente antes de volver a construir.
3. Si toca actualizar métricas, el responsable del catálogo ejecuta `uv run --locked repo-intelligence score` con acceso a las fuentes y revisa las fechas de captura, cambios de identidad y huecos. Conserva el desglose de capturas actualizadas, vigentes, antiguas y ausentes. Verifica por separado los cambios en los grupos y toda propuesta de retiro.
4. Prepara el entorno y genera los archivos. Chromium debe estar instalado en esa máquina para la versión de Playwright fijada en el lock.

```powershell
uv sync --locked
uv run --frozen playwright install chromium
uv run --frozen repo-intelligence guide build
uv run --frozen repo-intelligence menu export
uv run --frozen repo-intelligence web build
git diff --check
git status --short
```

Revisa el contenido y crea un commit solo con los cambios previstos. Comprueba que `data/reviews/` sigue ignorado y que el sitio no contiene términos privados. Evita mezclar material de otros lotes.

## Verificar el commit

```powershell
uv run --locked python scripts/verificar_entrega.py --base origin/main --procesos 2
```

El comando comprueba que la base es ancestro de la rama, valida el lock, regenera las tres salidas y comprueba el estado de Git. Ejecuta las pruebas y abre cada ficha en Chromium. Con `--procesos 0` ejecuta toda la suite en serie. La última línea JSON identifica el commit, el árbol, la base, las huellas SHA-256 con LF y la hora de la verificación. Conserva el registro fuera del repositorio. Si falla un paso o cambia la revisión, revisa la causa y vuelve a ejecutar la comprobación completa. El comando carece de pasos de subida o fusión.

## Comprobar lo publicado

1. Sube la rama y abre la PR. Comprueba que la cabecera y la base coinciden con la evidencia. Si avanzó la base, intégrala y repite la validación. Revisa el diff y las protecciones vigentes antes de fusionar.
2. Recupera el commit resultante en `main`. Compara `git rev-parse "origin/main^{tree}"` con el árbol verificado. Si difieren, investiga la diferencia y vuelve a comprobar el resultado antes de cerrar la entrega.
3. Espera a que Pages publique ese commit desde `main/docs`. Comprueba anónimamente [Alexandría](https://cristrva1.github.io/BL_Alexandria/), `catalog.json`, el HTML y los recursos modificados. Para cada texto, normaliza CRLF a LF y compara su SHA-256 con el archivo de Git correspondiente. Abre las rutas nuevas o modificadas. En el árbol verificado puedes ejecutar la comprobación pública completa.

```powershell
uv run --frozen python scripts/verificar_fichas.py --url https://cristrva1.github.io/BL_Alexandria/
```

Si el despliegue sigue pendiente, registra por separado la fusión y el estado público. Cierra el registro privado del lote únicamente después de comprobar el contenido servido.
