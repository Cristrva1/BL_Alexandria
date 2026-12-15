[🏠 Inicio](../README.md) › [🔍 Analizar software y comprobar su seguridad](../categorias/16-analisis-de-software-y-seguridad.md) › Tráfico, rendimiento y pruebas

# 🖥️ dirsearch

> Herramienta en Python tipo Dirbuster para descubrir rutas y ficheros en aplicaciones web de laboratorio.

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 15.1k | — | Python | 2026-11-16 |

**Ejecución** 🏠 local · **Rol** 🖥️ app · **Setup** 🟢 fácil

**Nivel:** 1 Básico — preparación sencilla

**Puntuación de calidad** 58/100 · métricas del 2026-12-15 · [cómo se calcula](../calidad.md)

## ¿Qué es?

Dirbuster Python (GPL-2 según README; API sin SPDX).

## ¿Qué hace?

Descubre directorios y ficheros web.

## ¿Cómo lo hace?

git clone o pip desde GitHub.

## ¿Con qué otros repos se combina?

| Repo | Para qué juntarlos | Orden de instalación y cuidados |
|---|---|---|
| [SecLists](seclists.md) | Puede usar SecLists. | Aporta la wordlist. |
| [ffuf](ffuf.md) | Contrasta con otro fuzzer. | Mismo alcance. |

**Notas:** Revisión de licencia del 14 de diciembre de 2026. El README indica GPL versión 2. El manifiesto declara GPL-2.0-only como metadato, pero su cabecera admite versiones posteriores. Se conserva la diferencia para consultar al titular antes de elegir otra versión.

Estado en GitHub: activo · último push 2026-11-05 · última versión publicada v0.5.0 (2026-08-14) (consultado el 2026-11-16).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-11-16); no se instaló ni ejecutó. Fuentes: [1](https://github.com/maurosoria/dirsearch#readme) · [2](https://github.com/maurosoria/dirsearch/blob/b7c1282a5681cd30840900c43b3cd1b408141151/README.md#L82-L86) · [3](https://github.com/maurosoria/dirsearch/blob/b7c1282a5681cd30840900c43b3cd1b408141151/pyproject.toml#L2-L5) · [4](https://github.com/maurosoria/dirsearch/blob/b7c1282a5681cd30840900c43b3cd1b408141151/pyproject.toml#L28)</sub>

## Ver similares

Grupo **Fuzzing de rutas y contenido web**: dirsearch ocupa la posición 2 de 4 (alternativa). Orden por puntuación de calidad; revisa «Cuándo elegirlo» antes de decidir: no todos cubren lo mismo.

| # | Repo | Puntuación | Cuándo elegirlo |
|---:|---|---:|---|
| 1 | [ffuf](ffuf.md) ⭐ recomendado | 65 | Si quieres el fuzzer web más versátil (rutas, parámetros, vhosts) y rápido en Go. |
| 2 | **dirsearch** (esta ficha) | 58 | Si prefieres una herramienta en Python con listas y reportes listos. |
| 3 | [feroxbuster](feroxbuster.md) | 57 | Si quieres descubrimiento recursivo de contenido automático en Rust. |
| 4 | [Gobuster](gobuster.md) | 56 | Si quieres un enumerador simple de directorios, DNS y vhosts. |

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

**Entrada documentada (consulta la sintaxis original):**

```
pip3 install git+https://github.com/maurosoria/dirsearch.git
```

Comando de entrada seleccionado y presente en la fuente revisada; consulta la instalación completa y sus requisitos. No se ha ejecutado este proyecto.

[Instrucciones originales de instalación](https://github.com/maurosoria/dirsearch/blob/master/README.md)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar dirsearch para mi objetivo y necesito pasos guiados. Lee https://github.com/maurosoria/dirsearch/blob/master/README.md. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Clona el repo o `pip3 install git+https://github.com/maurosoria/dirsearch.git` y apunta a un lab..

**Qué comprobar:** Lista paths descubiertos..

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- enumerar paneles admin en un lab
- fuzzear extensiones de ficheros

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| Tu objetivo encaja con estos ejemplos: enumerar paneles admin en un lab; fuzzear extensiones de ficheros | necesitas una instalación sin cuentas ni dependencias adicionales |

**Limitaciones:** Revisar la versión, la licencia y los requisitos del README. La revisión es documental y no acredita una instalación ejecutada. Las pruebas activas requieren un alcance autorizado y un entorno adecuado. Uso exclusivo sobre sistemas propios o con autorización escrita y dentro del alcance acordado. Acceder sin permiso a sistemas ajenos es delito en la mayoría de países (en México, Código Penal Federal, arts. 211 bis 1 a 211 bis 7); revisa la ley local antes de cada encargo.

## Stack y modelos

- **Stack:** Python, Dockerfile, pyproject.toml, requirements.txt, setup.py
- **Etiquetas:** `security`
- **Modo de instalación sugerido:** 📖 **Referencia** — léelo o clónalo; no lo instales de entrada

## Alternativas (elige una)

| Repo | ⭐ | Qué hace |
|---|---:|---|
| [Gobuster](gobuster.md) | 14.3k | Fuzzing y descubrimiento de directorios, DNS y buckets en Go; clásico de pentest web autorizado. |
| [feroxbuster](feroxbuster.md) | 8.2k | Dirbuster rápido en Rust con recursión, filtros y salidas flexibles para descubrimiento de contenidos web. |

## Enlaces

- 🐙 GitHub: [maurosoria/dirsearch](https://github.com/maurosoria/dirsearch)

## Fuentes y alcance de revisión

Acceso revisado el 2026-11-16. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/maurosoria/dirsearch/blob/master/README.md)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
