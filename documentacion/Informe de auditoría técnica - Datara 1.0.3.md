# Informe de auditoría técnica - Datara 1.0.3

Fecha: 10 de diciembre de 2026. Estado: cierre técnico de repositorio; candidato interno, no autorizado para distribución institucional.

## 1. Objetivo y alcance

Auditoría de la versión congelada 1.0.3, seguridad y privacidad, portabilidad, integridad, licencias, documentación y limpieza. No se modificaron código operativo, reglas nutricionales, umbrales ni modelo. No se hizo entrenamiento, commit, push, firma ni publicación. Las pruebas utilizan datos sintéticos. La evidencia local se conserva en Resultados QA/auditoria-1.0.3 y Resultados QA/malnutricion-1.0.3, excluidas de Git.

## 2. Identificación de la versión auditada

Base Git e7d7db9. Aplicación Windows x64, CPython 3.12.2, Qt/PySide6 Essentials 6.12.1, PyInstaller 6.22.3, hooks 2026.10. Ruta dist/Datara/Datara.exe. Hash de referencia del ejecutable: 7fd597b7dd65805a210ed95fd962aada58aca27d0fdb64e0c1e6160bb42652a2. Modelo: 8c5f2dee26e6b836562e1295853a8216e5aefd3304f64430e0cb9fb4bd75fbbc. Reglas: dd1589e131d7bd554a5dc9fc4892c4a0788257cc68a28b9a8eaf4aeb9a8a4168. Inventario 247 archivos más manifiesto, 112.423.065 bytes. No existe licencia propia declarada.

## 3. Validación funcional consolidada

| Formato | Registros | Sí | No | No determinable |
|---|---:|---:|---:|---:|
| Menores | 79.702 | 12.195 | 67.459 | 48 |
| Mayores | 42.237 | 11.343 | 30.824 | 70 |
| Total | 121.939 | 23.538 | 98.283 | 118 |

Evidencia de 1.0.3 verificada: resumen.json de QA nutricional, tres hojas y 133.530 vínculos preservados, 80 combinaciones del portable (16/64), prueba manual informada satisfactoria. No determinables: todos No aplica; los vacíos se probaron mediante fixtures. La prueba anterior de capacidad alcanzó 250.000 registros y 312.500 relaciones; no constituye garantía universal. El escenario 500.000 se detuvo por presupuesto preventivo de memoria, no por falla funcional demostrada.

## 4. Seguridad y privacidad

Lectura de código, módulos de GUI, motor, lector XLSX, modelo, exportador y especificación. No hay clientes HTTP, sockets, telemetría, actualización automática, API ni adquisición automática en el flujo ordinario. Qt delega Abrir archivo/carpeta mediante QDesktopServices y QUrl.fromLocalFile; la aplicación que abre el archivo y la sincronización del sistema son ajenas al control del motor. La formación usa adquisición explícita urllib en scripts excluidos del ejecutable. No hay base de datos ni logs de actividad individual en producción; el caché LRU de inferencia es en memoria. La lectura utiliza read_only y keep_links=False; XML de combinaciones con no_network=True y resolve_entities=False; se rechazan formatos incompatibles, fórmulas en campos usados, macros y ZIP fuera de límites. Los textos de salida se escriben como texto literal. Los errores GUI son mensajes genéricos; CLI informa error tipificado.

El modelo contiene diccionario de 126.364 nombres canónicos, pesos de gramas y parámetros agregados; no registros individuales vinculados a identidades. Hash aprobado intacto, carga desde JSON local, umbrales 80/95, abstención y opción desactivada al inicio comprobadas. No es dato demográfico oficial ni apto para decisiones individuales. Véase [trazabilidad](Trazabilidad%20y%20reproducción%20del%20modelo.md).

No se hallaron XLSX/ZIP/EXE, credenciales PEM/KEY ni originales de formación rastreados en el árbol inspeccionado. No se realizó análisis exhaustivo de todo el historial Git ni se certifica ausencia absoluta de secretos históricos.

## 5. Funcionamiento local y tráfico de red

25/25 pruebas posteriores a limpieza bajo gancho de auditoría Python, cero intentos externos registrados. Esto no cubre llamadas nativas. PySide6.QtNetwork está excluido del análisis Python pero Qt6Network.dll 6.12.1 está físicamente incluida como dependencia nativa; su presencia no prueba tráfico. También existen DLL de OpenSSL. No se atribuye tráfico del SO a Datara.

Consulta Get-NetTCPConnection y Get-NetUDPEndpoint: error de acceso a recurso CIM. Consulta del proceso de la sesión gráfica desde shell aislado: cero procesos visibles. Intento independiente de inicio con PID específico y netstat -ano: seis consultas fallidas, cero muestras válidas. La campaña histórica también obtuvo cero muestras válidas y 19 errores GetExtendedTcpTable. No existe evidencia dinámica válida de ausencia de tráfico nativo; estado Bloqueado. No se cambió firewall, antivirus ni configuración de conectividad. La prueba desconectada queda Pendiente de ejecución: no es seguro desconectar el equipo de trabajo remoto.

## 6. Portabilidad y compatibilidad

Se copió la carpeta completa a una ubicación independiente fuera del repositorio, con espacios y tilde. Se abrió Datara 1.0.3 desde la copia; se procesaron 16 mayores con opción activa y 64 menores sin opción, en una sesión; las tres hojas coinciden con las referencias. Inventario de la copia y original aprobado antes y después. Configuración PE no solicita elevación (uac_admin=False); no hubo petición visible. No se confirmó el tipo de cuenta ni ausencia de Python en el equipo actual. Windows limpio y cuenta estándar comprobada de forma independiente: Pendiente de ejecución.

## 7. Integridad de la distribución

verificar-portable.ps1 aprobó recuento, rutas, hashes de los 247 archivos, PE x64 y modelo; reglas fuente y empaquetadas coinciden. Recursos SVG/ICO, _internal, Qt y dependencias incluidos. No se incluyen XLSX, modelos históricos, corpus, resultados ni bibliotecas de entrenamiento. El directorio Licencias forma parte del inventario. No se recompiló ni modificó el portable aprobado. La actualización de los avisos fuente es documental; el aviso copiado de la distribución conserva título anterior y debe sincronizarse en una futura distribución autorizada junto con el manifiesto actualizado.

## 8. Gestión de archivos y temporales

Original de solo lectura; no se admite destino existente/igual al original. El motor crea temporal en destino y publica mediante rename en Windows solo después de escritura completa. finally elimina temporal propio; exportar.py limpia XML temporales de openpyxl en errores controlados. Regresiones verifican rechazo de destino, fallo, reintento y ausencia de salida incompleta. Prueba aislada de interrupción del CLI con 10.000 registros ficticios: proceso terminado durante exportación, sin salida XLSX final, un temporal de destino y tres XML openpyxl residuales. No se garantiza borrado en apagado forzado. Los libros no están cifrados. Emplear carpetas autorizadas y restringidas (también TEMP), evitar sincronización automática, revisar residuos tras interrupción y aplicar política de custodia institucional. No borrar temporales ajenos.

## 9. Licencias y dependencias

Inventario técnico de componentes reales; no constituye aprobación jurídica. Versiones de compilación declaradas en requirements-build.txt y manifest.json. Los archivos METADATA no reemplazan las licencias completas.

| Componente | Versión | Licencia / obligación | Evidencia local / estado |
|---|---|---|---|
| CPython | 3.12.2 | PSF y componentes de terceros; avisos | Python-LICENSE.txt presente; revisar inventario de componentes incluidos |
| PySide6 Essentials, Shiboken6 | 6.12.1 | LGPL/GPL o comercial; respetar licencia por componente, avisos, fuente correspondiente y reemplazo | Solo textos LicenseRef-Qt-Commercial y METADATA; no prueba licencia comercial. Pendiente |
| Qt Core, Gui, Widgets, Svg, Network y plugins | 6.12.1 | LGPL/GPL según módulo/terceros; confirmar todos los módulos redistribuidos | DLL dinámicas presentes; faltan textos comunitarios completos y fuentes/forma de acceso. Pendiente |
| openpyxl | 3.1.5 | MIT: conservar copyright, texto de permiso | METADATA presente, texto separado no inventariado; verificar contenido y completar |
| et-xmlfile | 2.0.0 | MIT: conservar copyright y permiso | AUTHORS y METADATA; completar texto |
| lxml | 6.1.1 | BSD-3-Clause; avisos de dependencias | LICENSE y LICENSES presentes; revisar condiciones concretas |
| libxml2 / libxslt | 2.11.9 / 1.1.45 (informados por lxml) | Licencias permisivas, incluir avisos | Verificar textos completos y correspondencia con binarios |
| defusedxml | 0.7.1 | PSF v2 | LICENSE presente |
| PyInstaller | 6.22.3; hooks 2026.10 | GPL con excepción de empaquetado; revisar bootloader y avisos | COPYING presente; no implica GPL automática para Datara |
| OpenSSL | 3.0.13 (DLL) | Apache 2.0, conservar licencia/avisos | Revisar texto y componentes; pendiente |
| VC runtime | 14.38.33126.1 y 14.44.35211.0 | Términos Microsoft de redistribución; comprobar procedencia y autorización | DLL presentes; comprobar lista REDIST y derechos |
| Otros transitivos de build | altgraph 0.17.5, packaging 26.4, pefile 2024.8.26, pywin32-ctypes 0.2.3, setuptools 84.2.1, pip 24.0 | Según paquete | Instalados en build; no se presume que todos se redistribuyan; cotejar módulos congelados y avisos |

El cumplimiento Qt comunitario requiere identificar licencias módulo por módulo, entregar textos y avisos, proporcionar fuente correspondiente o modalidad permitida de acceso, conservar posibilidad de modificación/reemplazo y no restringir derechos de ingeniería inversa para depuración de modificaciones LGPL. No se presume licencia comercial. Revisar fuentes y avisos de Qt, plugins, runtimes y dependencias restantes con TI/asesoría jurídica antes de distribuir. No se asigna licencia propia.

Fuentes oficiales consultadas:
- https://www.qt.io/development/open-source-lgpl-obligations
- https://doc.qt.io/qtforpython-6/licenses.html
- https://docs.python.org/3.12/license.html
- https://pyinstaller.org/en/stable/license.html (referencia de avisos locales)
- https://pypi.org/project/et-xmlfile/
- https://github.com/tiran/defusedxml/blob/main/LICENSE
- https://wiki.openssl.org/index.php/License
- https://learn.microsoft.com/en-us/cpp/windows/redistributing-visual-cpp-files

Datasets: CDMX CC BY 4.0 y Montevideo DAG Uruguay confirmados en catálogos oficiales; atribuir organismo, fuente, licencia y transformaciones, no afirmar aval. RENAPER catálogo oficial localizado pero no se pudo confirmar directamente la licencia del recurso exacto en la consulta; CC BY 4.0 según documentación previa, pendiente verificar. SSA datos públicos agregados con supresión de frecuencias bajas, nacional y territorios separados; confirmar condiciones aplicables a la reutilización del artefacto. Referencias oficiales: https://datos.cdmx.gob.mx/dataset/nombres-registrados-en-actas-del-registro-civil ; https://catalogodatos.gub.uy/dataset/intendencia-montevideo-partidas-de-registro-civil-de-montevideo1 ; https://www.datos.gob.ar/dataset/renaper-nombres-propios-argentina ; https://www.ssa.gov/oact/babynames/background.html ; https://www.ssa.gov/oact/babynames/limits.html . Fuentes, hashes, transformaciones y limitaciones en [trazabilidad](Trazabilidad%20y%20reproducción%20del%20modelo.md) y [avisos](../empaquetado/avisos.md). No se redistribuyen originales.

## 10. Firma digital y mecanismos de seguridad

Authenticode NotSigned; SHA-256 acredita coincidencia con referencia, no identidad del editor. SmartScreen puede advertir, no se probó su reacción. Get-MpComputerStatus bloqueado: módulo ConfigDefender no cargó por restricciones de remoting; no se hizo escaneo ni se subió a servicios. En equipo autorizado, verificar Defender actualizado y ejecutar escaneo personalizado de la carpeta. Firmar una copia de distribución con certificado institucional autorizado, SignTool del Windows SDK, SHA-256 y sello de tiempo RFC 3161 según política; comprobar signtool verify /pa /v y Get-AuthenticodeSignature. Regenerar manifiesto y hashes tras firma; repetir regresión del portable firmado. No generar certificado simulado. Referencia: https://learn.microsoft.com/en-us/windows/win32/seccrypto/using-signtool-to-sign-a-file.

## 11. Coherencia documental

Manual técnico PDF 14 páginas, manual de usuario PDF 11 páginas; versión, salida, indicadores, vacíos, nutrición, modelo, controles, uso, restricciones y compilación coherentes. Se conservaron los archivos tal cual. DOCX finales localizados en archivos guardados pero no presentes en documentacion/; materialización bloqueada por DNS. No se generaron sustitutos.

| Documento / página | Contenido | Corrección propuesta (sin editar manual) |
|---|---|---|
| Técnico p.5 | formacion/; modelos/ (históricos) | formacion/ y modelo activo asociaciones.json; repositorio ya no conserva modelos anteriores |
| Técnico p.9 | Fuente Cierre-sprint-2-1.md | Documento definitivo de trazabilidad |
| Técnico p.12 | Exclusión QtNetwork | Precisar exclusión del módulo Python; DLL nativa incluida, tráfico pendiente |
| Técnico p.14 | Referencias a informes históricos eliminados | README, informe de auditoría, trazabilidad y avisos; historial en Git e7d7db9 |
| Ambos, versión editable | DOCX ausentes del repositorio | Incorporar ambos archivos definitivos existentes y normalizar nombre técnico |

La auditoría no reescribe documentos aprobados. Referencias históricas impresas no son enlaces funcionales actuales; corregir antes de nueva edición documental. Los PDF ya están disponibles en el árbol.

## 12. Validación posterior a la depuración

Retirados 14 informes históricos, dos modelos históricos, tres artefactos regenerables y tres scripts exclusivamente comparativos/obsoletos. Se conserva rangos-ssa.csv porque maestro() se usa en corpus(), y todas las pruebas, módulos operativos, recursos, herramientas de síntesis y estrés, configuración y modelo. Se ajustó el punto de entrada de formación para reproducir la política final con originales o corpus explícitos sin modelos experimentales; no se modificó el algoritmo de entrenamiento. Se adaptó qa/nutricion.py a perfil de salida explícita; se retiró script de comparación fijo 1.0.2/1.0.3, recuperable por Git.

Comparación del árbol propuesto (sin staging): 84 → 67 archivos versionables, 16 → 5 Markdown, 14 → 0 informes históricos, 2 → 0 modelos históricos, 3 → 0 artefactos experimentales versionados; 11,27 → aproximadamente 5,94 MB lógicos (reducción aproximada 47 %). Los 25 casos se conservaron. El índice Git sigue intacto hasta que se apruebe la limpieza. El historial no se reescribió. Se eliminaron únicamente cachés Python propios y una carpeta de modelos vacía; las copias locales, originales, evidencias y entornos se preservaron. La auditoría detectó referencias textuales históricas en el manual técnico que requieren una edición autorizada; los enlaces Markdown vigentes se verificaron sin roturas.

25 pruebas aprobadas bajo gancho Python en 12,31 s; cuatro procesamientos fuente y cuatro ejecuciones CLI de ambos grupos con y sin estimación; cotejados íntegramente; cotejo de copia portable íntegro; dependencias pip check sin conflictos. Reproducción del modelo: entrada de CLI --help e importaciones verificadas; cinco originales disponibles, hashes registrados, no se ejecutó entrenamiento completo. El modelo activo y distribución no cambiaron.

## 13. Hallazgos y acciones pendientes

| ID | Aspecto | Comprobación | Método | Resultado | Evidencia / observaciones |
|---|---|---|---|---|---|
| F01 | Funcional | Nacional 1.0.3 y reglas | Evidencia vigente QA | Aprobado | 121.939 y 80 combinaciones |
| F02 | Regresión | 25 pruebas | qa.rapidas | Aprobado | 25/25, cero intentos Python |
| F03 | Motor | 4 combinaciones fuente | Procesamiento ficticio | Aprobado | Dos grupos, ambos estados |
| S01 | Red Python | Sin intentos auditables | Gancho | Aprobado | No cubre nativo |
| S02 | Red nativa | TCP y UDP | CIM/netstat | Bloqueado | 0 muestras válidas |
| S03 | Desconexión | Operación realmente sin red | Prueba física/VM | Pendiente de ejecución | No se desconectó el equipo |
| S04 | Privacidad | Modelo y archivos | Código, hash, inventario | Aprobado | Datos agregados; no logs individuales |
| P01 | Portable | Copia fuera del repo | GUI y cotejo | Aprobado | Rutas con tilde y espacio |
| P02 | Windows limpio/cuenta estándar | Sin Python y sin elevación | VM/equipo | Pendiente de ejecución | Entorno actual no limpio |
| I01 | Integridad | Hashes, PE, inventario | Verificador | Aprobado | 247 archivos; 1.0.3 |
| T01 | Temporales | Éxito y error controlado | Regresión e inspección | Aprobado | No salida parcial controlada |
| T02 | Interrupción | Ausencia de salida incompleta y caracterización de residuos | Fixture aislado, terminación del CLI | Aprobado | Sin salida final; 1 temporal y 3 XML residuales, limpieza no garantizada |
| L01 | Licencias | Cumplimiento redistribución | Inventario y fuentes oficiales | Fallido | Textos comunitarios Qt incompletos; derechos no acreditados |
| L02 | Licencia propia | Derechos sobre Datara | Inspección árbol | Pendiente de ejecución | No existe LICENSE; requiere autorización |
| A01 | Firma | Authenticode | Get-AuthenticodeSignature | Fallido | NotSigned |
| A02 | Defender | Escaneo local | Cmdlet | Bloqueado | Remoting no disponible |
| D01 | Manuales | Coherencia y formatos | PDF y búsqueda de DOCX | Pendiente de ejecución | Correcciones de referencias y DOCX |
| R01 | Modelo | Huella y flujo de reproducción | SHA, imports, CLI, entradas | Aprobado | Alcance estático; no reentrenado |
| R02 | Portabilidad post-limpieza | Distribución intacta | Verificador | Aprobado | No recompilación |

Procedimiento para completar: en Windows x64 limpio, cuenta estándar, copia completa verificada y dos fixtures ficticios de QA, desconectar conectividad solo en entorno de prueba autorizado sin desactivar protecciones. Ejecutar cuatro ciclos (ambos grupos con y sin opción) y comprobar hojas y conteos. En entorno conectado y autorizado, iniciar captura nativa/ETW antes de arranque, obtener PID de Datara en Administrador de tareas, filtrar TCP/UDP y eventos por PID durante inicio, carga, los cuatro ciclos y cierre; registrar muestras válidas, destinos y origen. No confundir procesos de sistema. Si hay tráfico efímero, TI debe atribuirlo por traza de eventos; no basta un snapshot vacío. Ejecutar escaneo local sin subir archivos y registrar versión/fecha de firmas. Completar derechos, textos/licencias y fuente correspondiente, firma y aprobación institucional; conservar evidencias fuera de Git.

## 14. Dictamen técnico

Repositorio: preparado para mantenimiento con acciones documentales menores pendientes (DOCX y referencias impresas), sin regresiones identificadas, no se modifica historia de Git. Distribución: preparada funcionalmente pero condicionada a resolver licencias y firma, comprobar tráfico y desconexión, escaneo y Windows limpio, y aprobación institucional. La ausencia de muestras no demuestra ausencia de comunicaciones. No existe autorización de distribución. Para futura entrega conservar carpeta portable completa; PDF de manuales, versión PDF de este informe una vez aprobado, dos fixtures ficticios y Léame de uso/privacidad; paquete separado, fuera de Git. No se publica ni distribuye.
