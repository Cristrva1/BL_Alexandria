[Áreas](../areas.md) · [Inicio](../README.md)

# Ciberseguridad

Revisa código, investiga software y prepara pruebas con un alcance definido. Elige entre defensa, auditoría y análisis.

157 repos únicos · 13 subcategorías. [Ver en el explorador](../../docs/index.html#/area/ciberseguridad).

## Opciones para empezar

[Semgrep](../fichas/semgrep.md), [ghidra](../fichas/ghidra.md)

Son opciones para comparar. No es necesario instalar todas.

## Subcategorías

### Auditoría y análisis con IA

Agentes y skills que guían revisiones de seguridad.

[Explorar 9 repos](../../docs/index.html#/explorar?area=ciberseguridad&topic=seguridad-auditoria)

| Repositorio | Para qué sirve | API de IA |
|---|---|---|
| [craft-anything](../fichas/craft-anything.md) | Herramientas para estudiar cómo funciona una aplicación y ayudar a construir una implementación propia con agentes. | Depende de la ruta elegida |
| [Defending Code Reference Harness](../fichas/defending-code-reference-harness.md) | Arnés de referencia de Anthropic con skills para modelar amenazas, escanear, priorizar y parchear vulnerabilidades. | Depende de la ruta elegida |
| [garak](../fichas/garak.md) | Escáner de vulnerabilidades de LLM de NVIDIA: prueba jailbreaks, inyección de prompts, fugas de datos, alucinaciones y toxicidad con sondas automáticas. | API de IA opcional |
| [rea](../fichas/rea.md) | Herramientas e instrucciones para estudiar el comportamiento y la estructura de software mediante agentes de código. | Sin clave propia de API de IA en la ruta básica |
| [security-audit-skill](../fichas/security-audit-skill.md) | Skill de Cloudflare que organiza auditorías de código con búsqueda, validación independiente y hallazgos estructurados. | Sin clave propia de API de IA en la ruta básica |
| [Semgrep](../fichas/semgrep.md) | Análisis estático ligero para muchos lenguajes con reglas que se parecen al código. | Sin clave propia de API de IA en la ruta básica |
| [shannon](../fichas/shannon.md) | Agente para analizar código y comprobar vulnerabilidades de aplicaciones web y APIs dentro de un alcance autorizado. | Depende de la ruta elegida |
| [SkillSpector](../fichas/skillspector.md) | Herramienta que audita skills de agentes y detecta comandos peligrosos, exfiltración o prompts ocultos. | API de IA opcional |
| [strix](../fichas/strix.md) | Agente de pruebas de seguridad para aplicaciones, con rutas de API, modelos locales y acceso documentado de ChatGPT. | Depende de la ruta elegida |

### Ingeniería inversa y binarios

Inspeccionar programas, ejecutables y formatos compilados.

[Explorar 11 repos](../../docs/index.html#/explorar?area=ciberseguridad&topic=seguridad-inversa)

| Repositorio | Para qué sirve | API de IA |
|---|---|---|
| [angr](../fichas/angr.md) | Plataforma en Python para analizar programas binarios mediante técnicas como ejecución simbólica y análisis de flujo. | Sin clave propia de API de IA en la ruta básica |
| [Apktool](../fichas/apktool.md) | Herramienta para decodificar recursos y reconstruir paquetes APK de Android durante el análisis de una aplicación. | Sin clave propia de API de IA en la ruta básica |
| [capa](../fichas/capa.md) | Detecta capacidades en binarios/malware (anti-debug, C2, persistencia…) mediante reglas y análisis estático. | Sin clave propia de API de IA en la ruta básica |
| [frida](../fichas/frida.md) | Herramientas de instrumentación dinámica para observar y modificar el comportamiento de programas durante su ejecución. | Sin clave propia de API de IA en la ruta básica |
| [ghidra](../fichas/ghidra.md) | Conjunto de herramientas para desensamblar, descompilar y analizar programas y su estructura binaria. | Sin clave propia de API de IA en la ruta básica |
| [ILSpy](../fichas/ilspy.md) | Descompilador de .NET para explorar ensamblados y estudiar el código y metadatos de aplicaciones compatibles. | Sin clave propia de API de IA en la ruta básica |
| [ImHex](../fichas/imhex.md) | Editor hexadecimal para inspeccionar archivos binarios, identificar estructuras y describir formatos mediante patrones. | Sin clave propia de API de IA en la ruta básica |
| [jadx](../fichas/jadx.md) | Descompilador de archivos DEX y APK para explorar código Java reconstruido y recursos de aplicaciones Android. | Sin clave propia de API de IA en la ruta básica |
| [radare2](../fichas/radare2.md) | Conjunto de herramientas de consola para inspeccionar, desensamblar y depurar programas y archivos binarios. | Sin clave propia de API de IA en la ruta básica |
| [rizin](../fichas/rizin.md) | Herramientas para analizar binarios y estudiar programas mediante desensamblado, depuración y otras funciones de consola. | Sin clave propia de API de IA en la ruta básica |
| [YARA](../fichas/yara.md) | Motor de reglas para identificar malware y artefactos por patrones de bytes, strings y condiciones lógicas. | Sin clave propia de API de IA en la ruta básica |

### Depuración e inspección

Comprender procesos y examinar cómo se comporta el software.

[Explorar 5 repos](../../docs/index.html#/explorar?area=ciberseguridad&topic=seguridad-depuracion)

| Repositorio | Para qué sirve | API de IA |
|---|---|---|
| [dnSpyEx](../fichas/dnspy.md) | Depurador y editor de ensamblados .NET para inspeccionar y analizar aplicaciones de esa plataforma. | Sin clave propia de API de IA en la ruta básica |
| [GhidraMCP](../fichas/ghidramcp.md) | Servidor MCP que conecta asistentes con funciones de Ghidra para consultar y analizar programas binarios. | Sin clave propia de API de IA en la ruta básica |
| [pwndbg](../fichas/pwndbg.md) | Mejoras para GDB/LLDB orientadas a exploit-dev: heap, ROPgadget, contexto de registros y más. | Sin clave propia de API de IA en la ruta básica |
| [raddebugger](../fichas/raddebugger.md) | Depurador gráfico nativo para inspeccionar procesos, código y memoria durante el análisis de programas. | Sin clave propia de API de IA en la ruta básica |
| [x64dbg](../fichas/x64dbg.md) | Depurador de Windows para inspeccionar programas en ejecución y estudiar instrucciones, memoria y llamadas. | Sin clave propia de API de IA en la ruta básica |

### Tráfico, pruebas y protección

Revisar tráfico, aplicaciones web, contraseñas, rendimiento y endurecimiento.

[Explorar 46 repos](../../docs/index.html#/explorar?area=ciberseguridad&topic=seguridad-pruebas)

| Repositorio | Para qué sirve | API de IA |
|---|---|---|
| [AdvisoryGuard](../fichas/advisoryguard.md) | Compara dos versiones de un aviso de seguridad y marca si se perdieron datos de severidad o cambiaron los rangos de versiones afectados. | Sin clave propia de API de IA en la ruta básica |
| [AFL++](../fichas/aflplusplus.md) | Fuzzer de cobertura de referencia (AFL++) para encontrar crashes en software propio o autorizado. | Sin clave propia de API de IA en la ruta básica |
| [Aircrack-ng](../fichas/aircrack-ng.md) | Suite de auditoría Wi-Fi (captura, ataque a handshakes, cracking) solo sobre redes propias o autorizadas. | Sin clave propia de API de IA en la ruta básica |
| [Bandit](../fichas/bandit.md) | Revisa código Python en busca de fallos de seguridad habituales, como comandos con shell=True o yaml.load inseguro, e indica la línea de cada hallazgo. | Sin clave propia de API de IA en la ruta básica |
| [bettercap](../fichas/bettercap.md) | Framework MITM/red/Wi-Fi: sniffing, proxying y ataques de red en ejercicios con autorización escrita. | Sin clave propia de API de IA en la ruta básica |
| [bla](../fichas/bla.md) | Herramientas para aplicar protecciones y comprobar superficies de software frente a análisis automatizado por agentes. | Sin clave propia de API de IA en la ruta básica |
| [Brakeman](../fichas/brakeman.md) | Revisa el código de aplicaciones Ruby on Rails sin ponerlas en marcha y avisa de inyecciones SQL o de comandos, XSS y configuraciones de riesgo. | Sin clave propia de API de IA en la ruta básica |
| [Caido](../fichas/caido.md) | Proxy de pentest web moderno (alternativa a Burp): core HTTP gratis (Basic); Individual/Team/Enterprise de pago. No es open source. | Sin clave propia de API de IA en la ruta básica |
| [cdxgen](../fichas/cdxgen.md) | Generador de SBOM CycloneDX del ecosistema OWASP para código fuente, contenedores y binarios en decenas de lenguajes y gestores de paquetes. | Sin clave propia de API de IA en la ruta básica |
| [CodeQL](../fichas/codeql.md) | Busca vulnerabilidades en el código de un repositorio público siguiendo cómo viajan los datos y muestra cada alerta en la pestaña de seguridad de GitHub. | Sin clave propia de API de IA en la ruta básica |
| [DefectDojo](../fichas/defectdojo.md) | Gestor OWASP de vulnerabilidades y DevSecOps: importa resultados de más de 200 escáneres, deduplica hallazgos y sigue su corrección. | Sin clave propia de API de IA en la ruta básica |
| [Dependency-Track](../fichas/dependency-track.md) | Plataforma OWASP que ingiere SBOM CycloneDX y vigila de forma continua vulnerabilidades, licencias y riesgo de los componentes de tus proyectos. | Sin clave propia de API de IA en la ruta básica |
| [dirsearch](../fichas/dirsearch.md) | Herramienta en Python tipo Dirbuster para descubrir rutas y ficheros en aplicaciones web de laboratorio. | Sin clave propia de API de IA en la ruta básica |
| [feroxbuster](../fichas/feroxbuster.md) | Dirbuster rápido en Rust con recursión, filtros y salidas flexibles para descubrimiento de contenidos web. | Sin clave propia de API de IA en la ruta básica |
| [ffuf](../fichas/ffuf.md) | Fuzzer web rápido en Go para descubrir contenido, hosts virtuales y parámetros, con filtros, modo interactivo y proxy. | Sin clave propia de API de IA en la ruta básica |
| [Gobuster](../fichas/gobuster.md) | Fuzzing y descubrimiento de directorios, DNS y buckets en Go; clásico de pentest web autorizado. | Sin clave propia de API de IA en la ruta básica |
| [gosec](../fichas/gosec.md) | Revisa código Go en busca de problemas de seguridad, como criptografía débil, comandos armados con datos externos o credenciales en el código. | API de IA opcional |
| [hashcat](../fichas/hashcat.md) | Herramienta de recuperación de contraseñas acelerada por GPU; su README declara más de 780 modos de hash y 12 modos de ataque. | Sin clave propia de API de IA en la ruta básica |
| [John the Ripper (jumbo)](../fichas/john.md) | Crackeador de contraseñas offline de Openwall en su versión comunitaria jumbo: cientos de tipos de hash y cifrado, CPU, GPU y FPGA. | Sin clave propia de API de IA en la ruta básica |
| [k6](../fichas/k6.md) | Herramienta de pruebas de carga para medir cómo responden aplicaciones y servicios bajo distintos niveles de tráfico. | Sin clave propia de API de IA en la ruta básica |
| [Locust](../fichas/locust.md) | Herramienta de pruebas de carga y rendimiento donde los escenarios de usuario se escriben en Python normal, con interfaz web en tiempo real. | Sin clave propia de API de IA en la ruta básica |
| [Lynis](../fichas/lynis.md) | Herramienta de auditoría de seguridad y endurecimiento para Linux, macOS y otros Unix, sin agente, que sugiere mejoras concretas. | Sin clave propia de API de IA en la ruta básica |
| [mitmproxy](../fichas/mitmproxy.md) | Proxy interactivo para inspeccionar tráfico HTTP y HTTPS al depurar aplicaciones o realizar pruebas autorizadas. | Sin clave propia de API de IA en la ruta básica |
| [MobSF (Mobile Security Framework)](../fichas/mobsf.md) | Analiza apps Android, iOS y Windows propias desde el navegador y genera un informe de permisos, configuración, código y librerías con riesgo. | Sin clave propia de API de IA en la ruta básica |
| [Nuclei](../fichas/nuclei.md) | Escáner de vulnerabilidades rápido basado en plantillas YAML de la comunidad para aplicaciones, APIs, redes, DNS y configuraciones cloud. | Sin clave propia de API de IA en la ruta básica |
| [OWASP crAPI](../fichas/crapi.md) | API deliberadamente vulnerable de OWASP (completely ridiculous API) para practicar los riesgos del API Security Top 10. | Sin clave propia de API de IA en la ruta básica |
| [OWASP dep-scan](../fichas/dep-scan.md) | Auditoría OWASP de riesgo en dependencias: vulnerabilidades, avisos, licencias y alcanzabilidad a partir de SBOM CycloneDX generados con cdxgen. | Sin clave propia de API de IA en la ruta básica |
| [OWASP Dependency-Check](../fichas/dependency-check.md) | Análisis de composición de software (SCA) de OWASP: detecta dependencias con CVE publicados en Java, .NET, JavaScript, Python y más. | Sin clave propia de API de IA en la ruta básica |
| [OWASP Java Encoder](../fichas/owasp-java-encoder.md) | Codificación contextual de salida para Java (HTML, JavaScript, CSS, XML, URI) que previene XSS, sin dependencias en tiempo de ejecución. | Sin clave propia de API de IA en la ruta básica |
| [OWASP Java HTML Sanitizer](../fichas/java-html-sanitizer.md) | Biblioteca Java de OWASP que limpia HTML de terceros con políticas configurables para incrustarlo sin riesgo de XSS. | Sin clave propia de API de IA en la ruta básica |
| [OWASP Juice Shop](../fichas/juice-shop.md) | Aplicación web vulnerable oficial de OWASP para entrenar AppSec: cientos de retos y puntuación. | Sin clave propia de API de IA en la ruta básica |
| [OWASP Nettacker](../fichas/nettacker.md) | Marco OWASP de pruebas de penetración automatizadas: escaneo de puertos, subdominios, servicios y vulnerabilidades con módulos YAML. | Sin clave propia de API de IA en la ruta básica |
| [OWASP Noir](../fichas/noir.md) | Descubre endpoints y parámetros en el código fuente (y API ocultas) para mapear la superficie de ataque y alimentar pruebas DAST. | Sin clave propia de API de IA en la ruta básica |
| [OWASP OWTF](../fichas/owtf.md) | Offensive Web Testing Framework de OWASP: orquesta herramientas de pentest web siguiendo la WSTG y PTES desde una interfaz web. | Sin clave propia de API de IA en la ruta básica |
| [OWASP pytm](../fichas/pytm.md) | Modelado de amenazas como código en Python: describe el sistema y obtén diagramas de flujo, secuencia y un informe de amenazas. | Sin clave propia de API de IA en la ruta básica |
| [OWASP secureCodeBox](../fichas/securecodebox.md) | Orquesta escáneres de seguridad (Nmap, ZAP, Nuclei, Trivy y otros) en Kubernetes para automatizar análisis continuos. | Sin clave propia de API de IA en la ruta básica |
| [OWASP Threat Dragon](../fichas/threat-dragon.md) | Herramienta OWASP de modelado de amenazas: diagramas de flujo de datos con amenazas STRIDE, LINDDUN o CIA, en escritorio o web. | Sin clave propia de API de IA en la ruta básica |
| [OWASP WrongSecrets](../fichas/wrongsecrets.md) | Aplicación vulnerable de OWASP con retos sobre cómo no gestionar secretos en código, contenedores, Kubernetes, nube y binarios. | Sin clave propia de API de IA en la ruta básica |
| [pwntools](../fichas/pwntools.md) | Framework Python para CTF y desarrollo de exploits: tubos, packing, ROP y utilidades de binarios. | Sin clave propia de API de IA en la ruta básica |
| [Semgrep](../fichas/semgrep.md) | Análisis estático ligero para muchos lenguajes con reglas que se parecen al código. | Sin clave propia de API de IA en la ruta básica |
| [sqlmap](../fichas/sqlmap.md) | Herramienta de pruebas de penetración que detecta y explota automáticamente inyecciones SQL y permite tomar el control de servidores de bases de datos. | Sin clave propia de API de IA en la ruta básica |
| [syzkaller](../fichas/syzkaller.md) | Fuzzer de kernels (Linux y otros) de Google: encuentra bugs de syscall a gran escala; infraestructura pesada. | Sin clave propia de API de IA en la ruta básica |
| [WebGoat](../fichas/webgoat.md) | Aplicación web deliberadamente insegura de OWASP con lecciones guiadas para aprender y practicar vulnerabilidades del Top 10. | Sin clave propia de API de IA en la ruta básica |
| [Wireshark](../fichas/wireshark.md) | Analizador de protocolos de red de referencia: captura y decodifica paquetes de cientos de protocolos, con TShark para línea de comandos. | Sin clave propia de API de IA en la ruta básica |
| [WPScan](../fichas/wpscan.md) | Escáner de WordPress: usuarios, temas, plugins y vulns vía API (25 req/día gratis; DB Enterprise de pago). | Sin clave propia de API de IA en la ruta básica |
| [ZAP (Zed Attack Proxy)](../fichas/zaproxy.md) | Escáner de seguridad de aplicaciones web (antes OWASP ZAP, ahora ZAP by Checkmarx) con proxy interceptor, araña y escaneo activo. | Sin clave propia de API de IA en la ruta básica |

### Pruebas de intrusión autorizadas

Reconocimiento, explotación y Active Directory dentro de un alcance firmado.

[Explorar 27 repos](../../docs/index.html#/explorar?area=ciberseguridad&topic=seguridad-ofensiva)

| Repositorio | Para qué sirve | API de IA |
|---|---|---|
| [Amass](../fichas/amass.md) | Mapea la superficie de ataque externa: subdominios, ASNs, certificados y hosts descubiertos a partir de OSINT y sondeos activos. | Sin clave propia de API de IA en la ruta básica |
| [Atomic Red Team](../fichas/atomic-red-team.md) | Biblioteca de pruebas ATT&CK pequeñas y documentadas para validar detecciones y controles en un laboratorio propio. | Sin clave propia de API de IA en la ruta básica |
| [BloodHound Community Edition](../fichas/bloodhound.md) | Aplicación de análisis de rutas de ataque basada en grafos para Active Directory, Entra ID y otros sistemas de identidad (edición comunitaria). | Sin clave propia de API de IA en la ruta básica |
| [CALDERA](../fichas/caldera.md) | Framework Apache de emulación de adversario automatizado: agentes, adversarios ATT&CK y operaciones controladas desde web. | Sin clave propia de API de IA en la ruta básica |
| [Certipy](../fichas/certipy.md) | Enumeración y abuso de Active Directory Certificate Services (AD CS) en laboratorios autorizados. | Sin clave propia de API de IA en la ruta básica |
| [dnsx](../fichas/dnsx.md) | Resolución DNS masiva del ecosistema ProjectDiscovery: A/AAAA/CNAME y más, lista para encadenar con Subfinder y httpx. | Sin clave propia de API de IA en la ruta básica |
| [Empire](../fichas/empire.md) | Framework post-explotación/C2 centrado en PowerShell y agentes multiplataforma para labs autorizados. | Sin clave propia de API de IA en la ruta básica |
| [Evilginx2](../fichas/evilginx2.md) | Proxy de phishing que captura credenciales y cookies de sesión (bypass MFA) en simulaciones de ingeniería social autorizadas. | Sin clave propia de API de IA en la ruta básica |
| [GOAD](../fichas/goad.md) | Lab Active Directory vulnerable (Orange Cyberdefense) para practicar ataques AD en VMs locales aisladas. | Sin clave propia de API de IA en la ruta básica |
| [httpx](../fichas/httpx.md) | Sondea URLs y hosts HTTP/HTTPS a gran velocidad: códigos, títulos, tecnologías y cadenas de redirección para filtrar activos vivos. | Sin clave propia de API de IA en la ruta básica |
| [Impacket](../fichas/impacket.md) | Biblioteca Python de protocolos Windows (SMB, MSRPC, Kerberos…) usada como base de casi todo el tooling de Active Directory. | Sin clave propia de API de IA en la ruta básica |
| [interactsh](../fichas/interactsh.md) | Servidor de callbacks OOB para detectar SSRF, XXE y vulnerabilidades ciegas con correlaciones HTTP/DNS/SMTP. | Sin clave propia de API de IA en la ruta básica |
| [Ligolo-ng](../fichas/ligolo-ng.md) | Túneles de pivoting modernos (agente/proxy) para moverse por redes de un alcance de pentest autorizado. | Sin clave propia de API de IA en la ruta básica |
| [masscan](../fichas/masscan.md) | Escáner de puertos a escala Internet (AGPL): asíncrono y muy rápido; peligroso si se apunta fuera de alcance. | Sin clave propia de API de IA en la ruta básica |
| [Metasploit Framework](../fichas/metasploit.md) | Framework de referencia para pruebas de penetración: módulos de exploits, cargas útiles, escáneres y post-explotación con consola interactiva. | Sin clave propia de API de IA en la ruta básica |
| [mimikatz](../fichas/mimikatz.md) | Referencia para extracción de credenciales Windows (LSASS, tickets, DCSync) en laboratorios aislados. | Sin clave propia de API de IA en la ruta básica |
| [Mythic](../fichas/mythic.md) | Framework C2 colaborativo con UI: agentes y perfiles C2 se instalan aparte vía mythic-cli. | Sin clave propia de API de IA en la ruta básica |
| [Naabu](../fichas/naabu.md) | Escáner de puertos SYN/CONNECT/UDP en Go, ligero y pensado para encadenarse con Nmap y con Nuclei. | Sin clave propia de API de IA en la ruta básica |
| [NetExec](../fichas/netexec.md) | Suite de post-explotación y enumeración de redes Windows/AD (sucesora de CrackMapExec) para validar credenciales y movimientos laterales. | Sin clave propia de API de IA en la ruta básica |
| [Nmap](../fichas/nmap.md) | El escáner de red de referencia: descubre hosts, puertos, servicios y sistemas operativos, con scripts NSE para detección avanzada. | Sin clave propia de API de IA en la ruta básica |
| [PEASS-ng](../fichas/peass-ng.md) | LinPEAS/WinPEAS: scripts y binarios que enumeran rutas de escalada de privilegios en hosts Linux/Windows/macOS comprometidos. | Sin clave propia de API de IA en la ruta básica |
| [Responder](../fichas/responder.md) | Envenena LLMNR/NBT-NS/mDNS y captura hashes en redes internas de laboratorio. | Sin clave propia de API de IA en la ruta básica |
| [Rubeus](../fichas/rubeus.md) | Toolkit C# de abuso Kerberos (TGT/TGS, kerberoast, AS-REP) para laboratorios AD autorizados. | Sin clave propia de API de IA en la ruta básica |
| [RustScan](../fichas/rustscan.md) | Escáner de puertos rápido en Rust que pasa los puertos abiertos a Nmap para obtener el detalle de los servicios. | Sin clave propia de API de IA en la ruta básica |
| [SET](../fichas/social-engineer-toolkit.md) | Toolkit clásico de ingeniería social (TrustedSec): plantillas de phishing y vectores solo con consentimiento. | Sin clave propia de API de IA en la ruta básica |
| [Sliver](../fichas/sliver.md) | Framework C2 open source de Bishop Fox para emulación de adversario autorizada: implants multiplataforma y canales mTLS/WireGuard/HTTP/DNS. | Sin clave propia de API de IA en la ruta básica |
| [subfinder](../fichas/subfinder.md) | Herramienta rápida de enumeración pasiva de subdominios a partir de fuentes públicas en línea, diseñada para encadenarse con otras. | Sin clave propia de API de IA en la ruta básica |

### Detección y respuesta

SIEM, IDS y bloqueo de ataques en sistemas propios.

[Explorar 15 repos](../../docs/index.html#/explorar?area=ciberseguridad&topic=seguridad-deteccion)

| Repositorio | Para qué sirve | API de IA |
|---|---|---|
| [Arkime](../fichas/arkime.md) | Captura e indexación de PCAP a escala (ex Moloch) con UI de búsqueda para NSM/forense de red. | Sin clave propia de API de IA en la ruta básica |
| [CrowdSec](../fichas/crowdsec.md) | IDS/IPS, WAF y detección de bots abiertos con lista de bloqueo colaborativa de IP maliciosas, para Linux, Windows, Docker y Kubernetes. | Sin clave propia de API de IA en la ruta básica |
| [Elastic detection-rules](../fichas/detection-rules.md) | Reglas de detección de Elastic Security (ELv2): punto de partida para SIEM Elastic; licencia no OSI. | Sin clave propia de API de IA en la ruta básica |
| [Fail2ban](../fichas/fail2ban.md) | Bloquea IPs tras intentos fallidos de autenticación leyendo logs (ssh, web…); defensa clásica de hosts. | Sin clave propia de API de IA en la ruta básica |
| [ModSecurity](../fichas/modsecurity.md) | Motor WAF de código abierto (libmodsecurity v3) que inspecciona peticiones HTTP con reglas SecLang como el OWASP Core Rule Set. | Sin clave propia de API de IA en la ruta básica |
| [osquery](../fichas/osquery.md) | Instrumenta el endpoint como base SQL: procesos, sockets, usuarios y más, base de muchos EDR y hunts. | Sin clave propia de API de IA en la ruta básica |
| [OWASP Coraza](../fichas/coraza.md) | WAF en Go compatible con ModSecurity SecLang y el OWASP Core Rule Set, embebible en servidores y proxies como Caddy, Envoy o Traefik. | Sin clave propia de API de IA en la ruta básica |
| [OWASP CRS](../fichas/coreruleset.md) | Reglas WAF OWASP (Core Rule Set) para ModSecurity/Coraza: protege apps web con firmas comunitarias. | Sin clave propia de API de IA en la ruta básica |
| [Pi.Alert](../fichas/pi-alert-leiweibau.md) | Lleva un inventario de dispositivos de una red propia y avisa cuando aparece uno nuevo o deja de responder uno conocido. | Sin clave propia de API de IA en la ruta básica |
| [Security Onion](../fichas/securityonion.md) | Distribución SOC completa (Suricata/Zeek/Elastic…) para laboratorios y sensores; pesada en recursos. | Sin clave propia de API de IA en la ruta básica |
| [Shuffle](../fichas/shuffle.md) | SOAR open source (AGPL): automatiza playbooks de respuesta conectando tools de seguridad vía workflows. | Sin clave propia de API de IA en la ruta básica |
| [Sigma](../fichas/sigma.md) | Formato y reglas de detección SIEM multi-vendor: escribe una vez, convierte a Elastic, Splunk, QRadar, etc. | Sin clave propia de API de IA en la ruta básica |
| [Suricata](../fichas/suricata.md) | IDS/IPS y motor de inspección de tráfico de red de referencia (OISF): firmas, protocolos y captura a alta velocidad. | Sin clave propia de API de IA en la ruta básica |
| [Wazuh](../fichas/wazuh.md) | Plataforma de seguridad abierta con SIEM y XDR: agentes en los equipos, detección de intrusiones, integridad de archivos, vulnerabilidades y cumplimiento. | Sin clave propia de API de IA en la ruta básica |
| [Zeek](../fichas/zeek.md) | Analizador de tráfico de red (ex Bro): telemetría rica de protocolos para caza de amenazas y forense de red. | Sin clave propia de API de IA en la ruta básica |

### Nube, contenedores e IaC

Revisar imágenes, clústeres y cuentas de nube antes de publicar.

[Explorar 12 repos](../../docs/index.html#/explorar?area=ciberseguridad&topic=seguridad-nube)

| Repositorio | Para qué sirve | API de IA |
|---|---|---|
| [Checkov](../fichas/checkov.md) | SAST de infraestructura como código: Terraform, Kubernetes, CloudFormation y más, con políticas de misconfig y secretos. | Sin clave propia de API de IA en la ruta básica |
| [Clouds Against Humanity](../fichas/clouds-against-humanity.md) | Guía práctica de seguridad en la nube que explica redes privadas, permisos y costes a partir de una infraestructura de ejemplo. | Sin clave propia de API de IA en la ruta básica |
| [Cosign](../fichas/cosign.md) | Firma y verificación de contenedores y artefactos (Sigstore): clave o keyless con OIDC. | Sin clave propia de API de IA en la ruta básica |
| [Falco](../fichas/falco.md) | Runtime security para contenedores y Linux: reglas que alertan sobre syscalls anómalas en nodos y clústeres Kubernetes. | Sin clave propia de API de IA en la ruta básica |
| [Grype](../fichas/grype.md) | Escáner de vulnerabilidades para imágenes de contenedor y SBOMs: empareja paquetes con CVE y prioriza remediación. | Sin clave propia de API de IA en la ruta básica |
| [kube-bench](../fichas/kube-bench.md) | Comprueba un clúster Kubernetes contra el CIS Kubernetes Benchmark y reporta fallos de configuración. | Sin clave propia de API de IA en la ruta básica |
| [OSV-Scanner](../fichas/osv-scanner.md) | Escáner SCA de Google contra la base OSV: lockfiles, imágenes y directorios de código. | Sin clave propia de API de IA en la ruta básica |
| [Pacu](../fichas/pacu.md) | Framework de explotación AWS (Rhino Security Labs) para auditorías ofensivas en cuentas de prueba dedicadas. | Sin clave propia de API de IA en la ruta básica |
| [Prowler](../fichas/prowler.md) | Auditoría multi-cloud open source (AWS, Azure, GCP…) de configuración y marcos CIS: CLI Apache-2.0; Cloud/Private Cloud son de pago. | Sin clave propia de API de IA en la ruta básica |
| [ScubaGear](../fichas/scubagear.md) | Auditoría PowerShell de configuración Microsoft 365 (CISA SCuBA) contra baselines de seguridad. | Sin clave propia de API de IA en la ruta básica |
| [Syft](../fichas/syft.md) | Genera SBOMs (Software Bill of Materials) de imágenes, directorios y remotes para alimentar Grype u otros scanners. | Sin clave propia de API de IA en la ruta básica |
| [Trivy](../fichas/trivy.md) | Escáner de seguridad versátil: busca CVE, configuraciones erróneas de IaC, secretos y licencias en imágenes, repositorios, Kubernetes y nube. | Sin clave propia de API de IA en la ruta básica |

### Credenciales y privacidad

Gestionar contraseñas y proteger servicios personales.

[Explorar 10 repos](../../docs/index.html#/explorar?area=ciberseguridad&topic=seguridad-privacidad)

| Repositorio | Para qué sirve | API de IA |
|---|---|---|
| [AdGuardHome](../fichas/adguardhome.md) | Servidor DNS para filtrar anuncios y rastreadores de los dispositivos de una red desde una configuración central. | Sin clave propia de API de IA en la ruta básica |
| [age](../fichas/age.md) | Cifrado de ficheros moderno y simple (clave/recipient) sin OpenPGP: CLI pequeña y auditable. | Sin clave propia de API de IA en la ruta básica |
| [authentik](../fichas/authentik.md) | IdP/SSO open source (MIT núcleo; enterprise/ bajo licencia distinta): OAuth2, SAML, LDAP y flujos visuales. | Sin clave propia de API de IA en la ruta básica |
| [Bitwarden Clients](../fichas/bitwarden-clients.md) | Clientes oficiales de Bitwarden para gestionar credenciales y utilizar funciones como compartir información con Send. | Sin clave propia de API de IA en la ruta básica |
| [HashiCorp Vault](../fichas/vault.md) | Gestión de secretos y cifrado como servicio: dinámicos, KV, PKI. BSL 1.1 desde 1.15+ (IBM); no es OSI open source puro. | Sin clave propia de API de IA en la ruta básica |
| [KeePassXC](../fichas/keepassxc.md) | Gestor de contraseñas local multiplataforma (fork comunitario de KeePassX) con TOTP, SSH agent y navegador. | Sin clave propia de API de IA en la ruta básica |
| [Keycloak](../fichas/keycloak.md) | IdP estándar de la industria (Red Hat/CNCF): OIDC, SAML, federación y admin amplio en Java. | Sin clave propia de API de IA en la ruta básica |
| [Pi-hole](../fichas/pi-hole.md) | Sumidero DNS para bloquear anuncios y rastreadores en toda la red sin instalar nada en los dispositivos, con panel web y DHCP opcional. | Sin clave propia de API de IA en la ruta básica |
| [SOPS](../fichas/sops.md) | Cifra secretos en YAML/JSON/ENV para GitOps con claves age, PGP o KMS; integrado en flujos CI. | Sin clave propia de API de IA en la ruta básica |
| [vaultwarden](../fichas/vaultwarden.md) | Servidor no oficial compatible con clientes Bitwarden para alojar una bóveda de credenciales en infraestructura propia. | Sin clave propia de API de IA en la ruta básica |

### Aprender ciberseguridad

Directorios y material de referencia para orientar el análisis.

[Explorar 16 repos](../../docs/index.html#/explorar?area=ciberseguridad&topic=seguridad-recursos)

| Repositorio | Para qué sirve | API de IA |
|---|---|---|
| [awesome-reverse-engineering](../fichas/awesome-reverse-engineering.md) | Directorio de herramientas y recursos para aprender análisis de binarios, aplicaciones, firmware y protocolos. | Sin clave propia de API de IA en la ruta básica |
| [Cybersecurity Skills (comunidad)](../fichas/cybersecurity-skills.md) | Biblioteca comunitaria de skills para análisis de seguridad, defensa y pruebas autorizadas con Claude Code, Codex y otros agentes. | Sin clave propia de API de IA en la ruta básica |
| [HackTricks](../fichas/hacktricks.md) | Wiki práctica de pentest y privilege escalation (book.hacktricks.xyz) con técnicas actualizadas por la comunidad. | Sin clave propia de API de IA en la ruta básica |
| [OWASP AI Testing Guide](../fichas/owasp-ai-testing-guide.md) | Metodología OWASP para evaluar la seguridad y fiabilidad de sistemas de IA: casos de prueba para aplicación, modelo, infraestructura y datos. | Sin clave propia de API de IA en la ruta básica |
| [OWASP AISVS](../fichas/aisvs.md) | Estándar OWASP de verificación de seguridad para sistemas de IA: requisitos verificables para datos, modelos, agentes e infraestructura. | Sin clave propia de API de IA en la ruta básica |
| [OWASP API Security Top 10](../fichas/owasp-api-security.md) | Top 10 de OWASP sobre riesgos de seguridad en API: autorización a nivel de objeto, autenticación rota, consumo de recursos y más. | Sin clave propia de API de IA en la ruta básica |
| [OWASP ASVS](../fichas/asvs.md) | Estándar OWASP de verificación de seguridad de aplicaciones: requisitos verificables en tres niveles para diseñar, desarrollar y auditar. | Sin clave propia de API de IA en la ruta básica |
| [OWASP CheatSheet Series](../fichas/cheatsheetseries.md) | Cheatsheets OWASP de desarrollo seguro: ASVS, auth, XSS, secrets… orientadas a builders y defensores. | Sin clave propia de API de IA en la ruta básica |
| [OWASP Developer Guide](../fichas/owasp-devguide.md) | Guía OWASP para desarrolladores: principios de seguridad, requisitos, diseño, implementación, verificación y proyectos OWASP útiles en cada fase. | Sin clave propia de API de IA en la ruta básica |
| [OWASP MASTG](../fichas/mastg.md) | Guía OWASP de pruebas de seguridad de apps móviles (Android e iOS): técnicas, herramientas y casos de prueba ligados a MASVS. | Sin clave propia de API de IA en la ruta básica |
| [OWASP MASVS](../fichas/masvs.md) | Estándar OWASP de verificación de seguridad de aplicaciones móviles: controles para almacenamiento, criptografía, red, plataforma y resiliencia. | Sin clave propia de API de IA en la ruta básica |
| [OWASP Top 10](../fichas/owasp-top10.md) | Documento de concienciación de OWASP con los diez riesgos más críticos en aplicaciones web, con ejemplos, prevención y CWE asociados. | Sin clave propia de API de IA en la ruta básica |
| [OWASP Top 10 for LLM Applications](../fichas/owasp-llm-top10.md) | Top 10 de riesgos de seguridad en aplicaciones con LLM y GenAI (inyección de prompts, fuga de datos, agencia excesiva) del GenAI Security Project. | Sin clave propia de API de IA en la ruta básica |
| [OWASP Web Security Testing Guide](../fichas/wstg.md) | Guía OWASP de referencia para probar la seguridad de aplicaciones web: metodología y casos de prueba con identificadores WSTG. | Sin clave propia de API de IA en la ruta básica |
| [PayloadsAllTheThings](../fichas/payloadsallthethings.md) | Enciclopedia práctica de payloads y técnicas web (XSS, SQLi, SSRF…) mantenida por la comunidad de pentest. | Sin clave propia de API de IA en la ruta básica |
| [SecLists](../fichas/seclists.md) | Colección OWASP de wordlists y payloads (dirs, users, passwords, fuzzing) de referencia para pruebas autorizadas. | Sin clave propia de API de IA en la ruta básica |

### Respuesta a incidentes y forense

Recolectar evidencias, analizar memoria y cazar en endpoints propios.

[Explorar 5 repos](../../docs/index.html#/explorar?area=ciberseguridad&topic=seguridad-ir)

| Repositorio | Para qué sirve | API de IA |
|---|---|---|
| [Autopsy](../fichas/autopsy.md) | GUI forense sobre The Sleuth Kit: casos, timelines e ingest modules para investigar discos en laboratorio. | Sin clave propia de API de IA en la ruta básica |
| [Hayabusa](../fichas/hayabusa.md) | Triaje forense de event logs Windows con reglas Sigma: rápido, firmado y orientado a DFIR. | Sin clave propia de API de IA en la ruta básica |
| [The Sleuth Kit](../fichas/sleuthkit.md) | Toolkit forense de sistemas de archivos: recupera y analiza particiones, ficheros borrados y metadatos en evidencias de disco. | Sin clave propia de API de IA en la ruta básica |
| [Velociraptor](../fichas/velociraptor.md) | EDR/IR open source para recolección forense a escala: consultas VQL sobre endpoints Windows, Linux y macOS. | Sin clave propia de API de IA en la ruta básica |
| [Volatility 3](../fichas/volatility3.md) | Framework forense de memoria RAM (v3): analiza dumps Windows/Linux/macOS para procesos, redes y malware. | Sin clave propia de API de IA en la ruta básica |

### Inteligencia de amenazas

Compartir IOCs, modelar campañas y enriquecer el SOC.

[Explorar 2 repos](../../docs/index.html#/explorar?area=ciberseguridad&topic=seguridad-ti)

| Repositorio | Para qué sirve | API de IA |
|---|---|---|
| [MISP](../fichas/misp.md) | Plataforma de intercambio de threat intelligence: eventos, IOCs, taxonomías y sincronización entre organizaciones. | Sin clave propia de API de IA en la ruta básica |
| [OpenCTI](../fichas/opencti.md) | Plataforma de threat intel orientada a grafos (Filigran): Community Edition Apache-2.0; Enterprise añade playbooks, SSO, IA y más bajo licencia EE. | Sin clave propia de API de IA en la ruta básica |

### Revisar código y dependencias propias

Revisar rutas, reglas y dependencias en código que se administra.

[Explorar 3 repos](../../docs/index.html#/explorar?area=ciberseguridad&topic=seguridad-estatico)

| Repositorio | Para qué sirve | API de IA |
|---|---|---|
| [OWASP Noir](../fichas/noir.md) | Descubre endpoints y parámetros en el código fuente (y API ocultas) para mapear la superficie de ataque y alimentar pruebas DAST. | Sin clave propia de API de IA en la ruta básica |
| [Semgrep](../fichas/semgrep.md) | Análisis estático ligero para muchos lenguajes con reglas que se parecen al código. | Sin clave propia de API de IA en la ruta básica |
| [Trivy](../fichas/trivy.md) | Escáner de seguridad versátil: busca CVE, configuraciones erróneas de IaC, secretos y licencias en imágenes, repositorios, Kubernetes y nube. | Sin clave propia de API de IA en la ruta básica |

### Inventario de red local

Consultar presencia y disponibilidad de dispositivos propios.

[Explorar 1 repos](../../docs/index.html#/explorar?area=ciberseguridad&topic=seguridad-red-local)

| Repositorio | Para qué sirve | API de IA |
|---|---|---|
| [Pi.Alert](../fichas/pi-alert-leiweibau.md) | Lleva un inventario de dispositivos de una red propia y avisa cuando aparece uno nuevo o deja de responder uno conocido. | Sin clave propia de API de IA en la ruta básica |

La revisión de documentación no equivale a una instalación probada. Consulta cada ficha para acceso, coste, equipo y pasos de arranque.
