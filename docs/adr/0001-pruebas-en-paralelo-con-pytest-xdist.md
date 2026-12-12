# ADR-0001: Ejecutar las pruebas en paralelo con pytest-xdist

- Estado: propuesta
- Fecha: 2026-12-11
- Responsables: mantenimiento de Alexandría

## Contexto

La verificación de Stop ejecuta la suite completa con un presupuesto de 840 segundos. En serie tarda entre 5 y 9 minutos en Windows y, con el equipo cargado, llegó a 750 segundos, demasiado cerca del límite. La mayor parte del tiempo se va en leer archivos y esperar a procesos hijos, de modo que se reparte bien entre núcleos.

Unas pocas pruebas no toleran compartir el equipo con otras:

- `test_plazo_total_interrumpe_el_comando_antes_del_limite_del_host` mide un plazo real (40 segundos en Windows, 12 en Linux) y falla si la carga retrasa el arranque de Git, Python o el shell.
- Las dos pruebas de la vista previa que levantan servidores reservan un puerto libre, lo sueltan y lo vuelven a abrir; otro proceso podría ocuparlo entre ambos pasos.
- La prueba de Chromium usa las esperas de Playwright y arranca un navegador.

## Decisión

Añadir `pytest-xdist` al grupo `dev` y dividir la verificación de Stop y el workflow `catalogo.yml` en dos comandos:

1. Fase en paralelo: `pytest -n auto --maxprocesses=8 --dist loadfile -m "not serie"`.
2. Fase en serie: `pytest -m serie`, con las pruebas sensibles marcadas `serie`.

`uv run pytest` sin opciones sigue ejecutando toda la suite en serie, en un solo proceso. `--strict-markers` convierte en error una errata en el nombre del marcador.

## Alternativas consideradas

| Opción | A favor | En contra |
|---|---|---|
| Subir los límites de Stop | Sin dependencias | La espera sigue creciendo con el catálogo |
| `-n` en `addopts` | Un solo comando | Cambia `uv run pytest` para todos y mezcla las pruebas sensibles con la carga |
| `--dist load` | Reparto más fino | Reconstruye en cada proceso las fixtures de módulo, que son las caras |
| `xdist_group` para las sensibles | Un solo comando | Solo fija el proceso; los demás siguen cargando la CPU |
| `pytest-xdist` en dos fases (elegida) | Menos tiempo con el mismo conjunto de pruebas | Una dependencia de desarrollo más y dos comandos |

## Consecuencias

- Versión: `pytest-xdist>=3.8,<3.9` (3.8.0, de julio de 2025). La 3.9.0 se publicó el mismo día de esta decisión; se puede quitar el tope cuando lleve unos días publicada sin incidencias.
- Procesos: con `psutil` instalado (llega con `crawl4ai`), `-n auto` usa los núcleos físicos; en un contenedor con cuota de CPU ve los del anfitrión. `--maxprocesses=8` acota cada ejecución, no la suma: dos verificaciones simultáneas suman sus procesos. Para limitarlo en un equipo o contenedor, define `PYTEST_XDIST_AUTO_NUM_WORKERS` con el número de procesos.
- CI: `catalogo.yml` usa las dos fases. `metricas-mensuales.yml` sigue con `pytest -q` en serie; no tiene plazo ajustado.
- Codificación: los procesos de xdist arrancan sin `-X utf8`, porque execnet los lanza como `python -u`; en Windows usan `cp1252` por defecto. El proceso principal, que imprime el resultado, conserva el modo UTF-8. Las lecturas y escrituras de archivos usan `encoding=` explícito; algunas llamadas a `subprocess.run(text=True)` de `src/` no, pero la suite no las ejecuta con texto no ASCII. Una prueba nueva que dependa de la codificación por defecto podría pasar en una fase y fallar en la otra.
- Fase en serie vacía: si ninguna prueba quedara marcada `serie`, pytest saldría con código 5 y Stop lo trataría como fallo.
- Riesgos: una prueba que escriba en la raíz del repositorio o en un archivo compartido fallaría de forma intermitente en paralelo. Las pruebas trabajan en `tmp_path`; si aparece un caso así, se marca `serie` o se corrige para usar su propio directorio.
- Reversión: volver a un único `pytest -q` en `.claude/verificacion.json` y en `catalogo.yml`. El marcador `serie` no cambia nada en una ejecución en serie.
- Comprobación: la suite pasa completa en serie y en las dos fases, con el mismo conjunto de pruebas, y `git status` queda limpio después.
