# ADR-0001: Ejecutar las pruebas en paralelo con pytest-xdist

- Estado: propuesta
- Fecha: 2026-12-11
- Responsables: mantenimiento de Alexandría

## Contexto

La verificación de Stop ejecuta la suite completa con un presupuesto de 840 segundos. En serie tarda entre 5 y 9 minutos en Windows y, con el equipo cargado, llegó a 750 segundos, demasiado cerca del límite. La mayor parte del tiempo es lectura de archivos y procesos hijos, de modo que se reparte bien entre núcleos.

Unas pocas pruebas no toleran compartir el equipo con otras:

- `test_plazo_total_interrumpe_el_comando_antes_del_limite_del_host` mide un plazo real de 40 segundos y falla si la carga retrasa el arranque de Git, Python o el shell.
- Las dos pruebas de la vista previa que levantan servidores reservan un puerto libre, lo sueltan y lo vuelven a abrir; otro proceso podría ocuparlo entre ambos pasos.
- La prueba de Chromium usa las esperas de Playwright y arranca un navegador.

## Decisión

Añadir `pytest-xdist` al grupo `dev` y dividir la verificación en dos comandos:

1. Fase en paralelo: `pytest -n auto --maxprocesses=8 --dist loadfile -m "not serie"`.
2. Fase en serie: `pytest -m serie`, con las pruebas sensibles marcadas `serie`.

`uv run pytest` sin opciones sigue ejecutando toda la suite en serie, en un solo proceso.

## Alternativas consideradas

| Opción | A favor | En contra |
|---|---|---|
| Subir los límites de Stop | Sin dependencias | La espera sigue creciendo con el catálogo |
| `-n` en `addopts` | Un solo comando | Cambia `uv run pytest` para todos y mezcla las pruebas sensibles con la carga |
| `--dist load` | Reparto más fino | Reconstruye en cada proceso las fixtures de módulo, que son las caras |
| `xdist_group` para las sensibles | Un solo comando | Solo fija el proceso; los demás siguen cargando la CPU |
| `pytest-xdist` en dos fases (elegida) | Menos tiempo con el mismo conjunto de pruebas | Una dependencia de desarrollo más y dos comandos |

## Consecuencias

- Operación: sin variables nuevas. `-n auto` usa los núcleos del equipo y `--maxprocesses=8` lo acota para no agotar memoria cuando coinciden varias verificaciones. El CI usa los mismos dos comandos.
- Riesgos: una prueba que escriba en la raíz del repositorio o en un archivo compartido fallaría de forma intermitente en paralelo. Las pruebas trabajan en `tmp_path`; si aparece un caso así, se marca `serie` o se corrige para usar su propio directorio.
- Codificación: los procesos de xdist arrancan sin `-X utf8`, porque execnet los lanza como `python -u`. El proceso principal, que imprime el resultado, lo conserva. El código y las pruebas leen y escriben con `encoding=` explícito; una prueba nueva que dependa de la codificación por defecto podría fallar solo en paralelo en Windows.
- Reversión: volver a un único `pytest -q` en `.claude/verificacion.json` y en el CI. El marcador `serie` no cambia nada en una ejecución en serie.
- Comprobación: la suite pasa completa en serie y en las dos fases, con el mismo conjunto de pruebas, y `git status` queda limpio después.
