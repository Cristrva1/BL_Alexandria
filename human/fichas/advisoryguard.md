[🏠 Inicio](../README.md) › [🔍 Analizar software y comprobar su seguridad](../categorias/16-analisis-de-software-y-seguridad.md) › Protección y verificación de software

# 🖥️ AdvisoryGuard

> Compara dos versiones de un aviso de seguridad y marca si se perdieron datos de severidad o cambiaron los rangos de versiones afectados.

| Popularidad en GitHub | Licencia | Lenguaje | Añadido a Alexandria |
|---|---|---|---|
| 1.2k | MIT | TypeScript | 2026-12-23 |

**Ejecución** 🏠 local · **Rol** 🖥️ app · **Setup** 🟢 fácil

**Nivel:** 1 Básico — preparación sencilla

**Puntuación de calidad** 54/100 · métricas del 2026-12-23 · [cómo se calcula](../calidad.md)

## ¿Qué es?

Una aplicación de terminal para revisar ediciones a registros de avisos de seguridad en formato OSV.

## ¿Qué hace?

Señala cambios en paquetes, rangos, severidad y referencias antes de que un equipo apruebe el aviso.

## ¿Cómo lo hace?

Lee JSON o YAML, comprueba el esquema y aplica reglas de comparación deterministas.

## ¿Con qué otros repos se combina?

| Repo | Para qué juntarlos | Orden de instalación y cuidados |
|---|---|---|
| [OSV-Scanner](osv-scanner.md) | Tras revisar los datos del aviso, comprueba en una tarea aparte qué dependencias de tu proyecto aparecen en la base OSV. | — |
| [Syft](syft.md) | Genera un inventario de paquetes instalado para revisar el nombre y la versión mencionados en un aviso. | — |
| [OWASP Dependency-Check](dependency-check.md) | Complementa la revisión de metadatos con el análisis de dependencias del propio proyecto. | — |

Estado en GitHub: activo · último push 2026-12-21 · última versión publicada v0.5.0 (2026-12-17) · licencia declarada MIT (consultado el 2026-12-23).

<sub>Descripción redactada a partir de la documentación del autor (revisada el 2026-12-23); no se instaló ni ejecutó. Fuentes: [1](https://github.com/zuhairhalawa/AdvisoryGuard/blob/main/README.md) · [2](https://github.com/zuhairhalawa/AdvisoryGuard/blob/v0.5.0/README.md) · [3](https://github.com/zuhairhalawa/AdvisoryGuard/blob/v0.5.0/package.json) · [4](https://github.com/zuhairhalawa/AdvisoryGuard/blob/v0.5.0/package-lock.json) · [5](https://github.com/zuhairhalawa/AdvisoryGuard/tree/v0.5.0/test/fixtures) · [6](https://github.com/zuhairhalawa/AdvisoryGuard/actions/runs/50018362509) · [7](https://www.npmjs.com/package/advisoryguard/v/0.5.0)</sub>

## Acceso, coste y equipo

[Cómo interpretar estas rutas](../acceso.md)

| Pregunta | Respuesta |
|---|---|
| API de IA | Sin clave propia de API de IA en la ruta básica. La instalación descarga el paquete de npm. Después la comparación se puede ejecutar sin red ni clave. |
| Claude Code | Integración no documentada |
| Codex | Integración no documentada |
| Antigravity | Integración no documentada |
| Modelos locales | La función básica no necesita un modelo. Las reglas se ejecutan en el equipo con Node.js y sin modelo de IA. |
| Coste | Sin pago a un modelo en la ruta básica. Paquete MIT, instalación y comparación local sin pago obligatorio. |
| Equipo | Equipo normal; revisar dependencias. Node.js 20 o superior. Git es necesario para el modo git-diff; los dos JSON se pueden comparar sin Git. |

La CLI funciona sin suscripción de Claude Code, Codex o Antigravity. Puedes pedir a un agente que ayude a interpretar el informe sin darle los avisos privados.

## Cómo empezar

Requiere preparación técnica. [Entender los términos](../vocabulario.md).

**Antes de empezar:**

- Un entorno de instalación o servidor y las dependencias indicadas por el README.
- Software o sistemas propios o con autorización, y un entorno de prueba separado del uso real.

1. Instala Node.js 20 o posterior. Abre npm y comprueba que advisoryguard corresponde al repositorio de esta ficha. La versión examinada es 0.5.0.
2. En una terminal de prueba ejecuta el comando de instalación del README y comprueba la versión con advisoryguard --version.
3. Descarga regression-before.json y regression-after-bug.json del directorio test/fixtures de la etiqueta v0.5.0 y guárdalos en una carpeta de prueba.
4. Desde la carpeta, ejecuta advisoryguard diff regression-before.json regression-after-bug.json. El resultado debe pedir revisión por los campos de severidad eliminados. El código de salida 1 es esperado en ese ejemplo. Prueba el mismo archivo en ambos argumentos para comprobar el caso sin cambios.

**Entrada documentada (consulta la sintaxis original):**

```
npm install --global advisoryguard
```

Comando de entrada seleccionado y presente en la fuente revisada; consulta la instalación completa y sus requisitos. No se ha ejecutado este proyecto.

[Instrucciones originales de instalación](https://github.com/zuhairhalawa/AdvisoryGuard/blob/main/README.md)

[Abrir la web o descarga indicada por el autor](https://github.com/zuhairhalawa/AdvisoryGuard/blob/v0.5.0/README.md#quick-demo)

**Si necesitas ayuda paso a paso**, copia este encargo en tu asistente:

> Quiero usar AdvisoryGuard para mi objetivo y necesito pasos guiados. Lee https://github.com/zuhairhalawa/AdvisoryGuard/blob/main/README.md. Pregunta mi sistema operativo, comprueba cuenta, costes y dependencias y guíame una acción a la vez hasta una primera prueba pequeña. Distingue tu ayuda para instalar del acceso al modelo que usará la aplicación.

## Tu primera prueba

Compara los dos JSON del ejemplo oficial con la CLI local..

**Qué comprobar:** El informe marca AG210 para la pérdida de severidad y el código de salida indica que hace falta revisión..

Prueba propuesta para ti; Alexandría no la ejecutó en este proyecto.

## Casos de uso

- Detectar que una edición al nombre de un paquete quitó la severidad de un aviso ficticio.
- Comprobar en una revisión de Git si un cambio de formato también modificó las versiones afectadas.

## ¿Es para ti?

| ✅ Elígelo si… | ⛔ Evítalo si… |
|---|---|
| Tu objetivo encaja con estos ejemplos: Detectar que una edición al nombre de un paquete quitó la severidad de un aviso ficticio.; Comprobar en una revisión de Git si un cambio de formato también modificó las versiones afectadas. | necesitas una instalación sin cuentas ni dependencias adicionales |

**Limitaciones:** Revisar la versión, la licencia y los requisitos del README. La revisión es documental y no acredita una instalación ejecutada. Las pruebas activas requieren un alcance autorizado y un entorno adecuado. Trabaja con copias y lee el informe antes de publicar. El programa compara el esquema y los datos; para decidir si la corrección es válida comprueba también el registro del paquete y su historial.

## Stack y modelos

- **Stack:** TypeScript, package.json
- **Etiquetas:** `avisos de seguridad` `OSV` `CVSS` `revisión de cambios`
- **Modo de instalación sugerido:** 📖 **Referencia** — léelo o clónalo; no lo instales de entrada

## Enlaces

- 🐙 GitHub: [zuhairhalawa/AdvisoryGuard](https://github.com/zuhairhalawa/AdvisoryGuard)
- 🌐 Web: <https://www.npmjs.com/package/advisoryguard>

## Fuentes y alcance de revisión

Acceso revisado el 2026-12-23. Lectura de documentación; no prueba de instalación o ejecución.

Categoría confirmada en la revisión individual. Ejemplos ilustrativos; compatibilidad documental.

- [Fuente 1](https://github.com/zuhairhalawa/AdvisoryGuard/blob/main/README.md)
- [Fuente 2](https://github.com/zuhairhalawa/AdvisoryGuard/blob/v0.5.0/README.md)
- [Fuente 3](https://github.com/zuhairhalawa/AdvisoryGuard/blob/v0.5.0/package.json)
- [Fuente 4](https://github.com/zuhairhalawa/AdvisoryGuard/blob/v0.5.0/package-lock.json)
- [Fuente 5](https://github.com/zuhairhalawa/AdvisoryGuard/tree/v0.5.0/test/fixtures)
- [Fuente 6](https://github.com/zuhairhalawa/AdvisoryGuard/actions/runs/50018362509)
- [Fuente 7](https://www.npmjs.com/package/advisoryguard/v/0.5.0)

---

<sub>Generado por `uv run repo-intelligence guide build` desde `INDICE_IA.json` + `INDICE_IA.detalle.json`. No edites este archivo a mano. Datos de GitHub verificados el 2026-11-14.</sub>
