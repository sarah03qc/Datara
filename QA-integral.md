# Datara — QA integral (3 de diciembre de 2026)

## Ejecución local

Desde la raíz del repositorio en PowerShell, con Python 3.12 y las dependencias instaladas: `python -m qa`. Si falta alguna dependencia, instalar previamente `python -m pip install -r requirements-qa.txt` desde los paquetes autorizados. No hay adquisición de datos ni reentrenamiento en QA.

- `python -m qa --categoria rapidas` — regresión y pruebas negativas con datos enteramente ficticios.
- `python -m qa --categoria nacionales` — cuatro flujos Qt reales, diálogo de archivo sustituido únicamente por la ruta controlada; CLI independiente; cotejo completo.
- `python -m qa --categoria nacionales --caso QA-ENU-02` — un escenario aislado.
- `python -m qa --categoria estres --max-estres 100000` — escalada progresiva hasta el tamaño indicado (por defecto 500000).
- `python -m qa --categoria dpi` — factores Qt 1, 1.25 y 1.5, sin modificar configuración del sistema operativo.

Cada ejecución crea una carpeta fechada dentro de `Resultados QA/`, excluida de Git, con `resumen.json`, métricas por proceso, capturas neutras y Excel. No sobrescribe salidas. El supervisor detiene cada proceso a los 1800 s o al superar el menor de 2048 MiB (configurable con `--ram-mib`) y 75 % de RAM disponible al inicio. Si se supera un límite en estrés se detiene la escalada. Un proceso terminado por el supervisor puede dejar un temporal local: comprobar y retirar manualmente solo los temporales de su subcarpeta. No enviar los Excel ni capturas de datos nacionales a terceros.

## Matriz de pruebas

Estados: A aprobado; F fallido; B bloqueado; NE no ejecutado. Los resultados de corridas posteriores se consignan en sus JSON; no se presumen aprobados. Severidad potencial del incumplimiento (C crítica, A alta, M media, B baja), no defecto confirmado. Evidencia de pruebas rápidas: identificadores de unittest en `rapidas-*/pruebas.json`.

| ID | Categoría / escenario | Esperado | Resultado inicial / evidencia | Estado | Severidad potencial |
|---|---|---|---|---|---|
| QA-ENU-01 | Mayores sin sexo | 42237, 16 columnas, GUI=CLI | Corrida local aprobada, cotejos GUI–CLI y fuente | A | C |
| QA-ENU-02 | Mayores con sexo | 42237, 17 columnas, dominio válido, GUI=CLI | Ver resumen nacional | A | C |
| QA-ENU-03 | Menores sin sexo | 79702, 16 columnas, GUI=CLI | Ver resumen nacional | A | C |
| QA-ENU-04 | Menores con sexo | 79702, 17 columnas, dominio válido, GUI=CLI | Ver resumen nacional | A | C |
| QA-INT-01 | Comparación con/sin sexo | Mismos valores y tipos de 16 columnas y demás hojas | Comparar pares nacionales | A | C |
| QA-INT-02 | Modalidades y conciliación | Ninguna pérdida, diferencias 0 | Cotejo nacional, `integridad.json` | A | C |
| QA-INT-03 | Hash de entrada | SHA-256 igual antes y después | Cada `gui.json` y `cli.json` | A | C |
| QA-CLAS-01 | Distribución, cobertura, abstención y ruta | Dominio exacto, cifras agregadas | Cotejo nacional con opción | A | A |
| QA-CLAS-02 | Estrategias y variantes | Reproducción de semilla y consistencia de variantes | `integridad.json` | A | A |
| QA-PERF-01 | Tiempo, RAM, CPU, carga y tamaño | Métricas reales por proceso separado | `gui.json`/`cli.json` | A | M |
| QA-PERF-02 | Responsividad nacional | Pulsos Qt y ningún intervalo >1 s | `gui.json` | A | A |
| QA-ESTRES-10000 | 10000 registros | Sin pérdida, dentro del presupuesto | Resumen estrés | A | A |
| QA-ESTRES-50000 | 50000 registros | Igual criterio | Resumen estrés | A | A |
| QA-ESTRES-100000 | 100000 registros | Igual criterio | Resumen estrés | A | A |
| QA-ESTRES-250000 | 250000 registros | Igual criterio | Resumen estrés | A | A |
| QA-ESTRES-500000 | 500000 registros | Igual criterio | RSS 723,43 MiB supera límite QA 613 MiB | B | A |
| QA-GUI-01 | Inicio y redimensionado | Estado vacío, interruptor apagado y sin recorte | `test_inicio_y_redimension` | A | M |
| QA-GUI-02 | Selección, detección y retiro | Ambos grupos, retiro, arrastre válido y múltiple inválido | `test_seleccion_arrastre_y_retiro` | A | A |
| QA-GUI-03 | Opción y éxito | Una columna opcional, confirmación | `test_procesar_con_opcion_y_sin_opcion` | A | C |
| QA-GUI-04 | Trabajo en hilo | Eventos Qt durante espera | `test_trabajo_no_bloquea_eventos` | A | A |
| QA-NEG-01 | Excel vacío, corrupto, ajeno, extensión falsa | Rechazo controlado | `test_archivos_invalidos` (ver casos exactos) | A | A |
| QA-NEG-02 | Destino existente y fallo de motor | No sobreescribir, mensaje y reintento | `test_destino_existente_y_error_de_motor` | A | C |
| QA-NEG-03 | Eliminar entrada tras selección | Sin salida, reintento | `test_eliminado_reintento_y_ciclo` | A | A |
| QA-NEG-04 | JSON corrupto/permisos lectura simulados | Mensaje sin traza | `test_modelo_corrupto_y_permiso_lectura` | A | A |
| QA-NEG-05 | Encabezado alterado | Rechazo | `test_encabezado_alterado` | A | A |
| QA-NEG-06 | Columna faltante | Rechazo | `test_columna_obligatoria_faltante` | A | A |
| QA-NEG-07 | Merge incompatible | Rechazo | `test_combinacion_incompatible` | A | C |
| QA-NEG-08 | Fecha inválida | Política existente y anomalía | `test_fecha_invalida` | A | A |
| QA-NEG-09 | Modalidad duplicada | Relación única | `test_modalidad_duplicada` | A | A |
| QA-NEG-10 | Datos faltantes y fórmula literal | Conservación de faltantes y texto sin ejecución | `test_texto_formula_literal_y_faltantes` | A | C |
| QA-NEG-11 | Fórmula de entrada | Rechazo controlado | `test_formula_entrada` | A | C |
| QA-NEG-12 | Destino existente CLI | Rechazo y conservación | `test_destino_existente` | A | C |
| QA-NEG-13 | Nombres ambiguos, vacíos y variantes | Abstención según modelo aprobado | `test_variaciones_clasificador` | A | A |
| QA-REG-01 | Artefacto y formatos | Modelo aprobado sin cambio; 16/17 columnas | `test_artefacto_aprobado`, `test_formatos_enu` | A | C |
| QA-ESTAB-01 | Cierre y simultaneidad | Bloqueo y liberación de hilo | `test_cierre_y_simultaneo` | A | A |
| QA-ESTAB-02 | Ciclos sucesivos y apertura | Reintento, retirada, destinos, hilos y temporales | `test_eliminado_reintento_y_ciclo`, apertura simulada | A | A |
| QA-ESTAB-03 | Uso prolongado nacional en una sesión, memoria | Sin acumulación anormal | `python -m qa.cierre --nacionales` | NE | A |
| QA-ACC-01 | Teclado y foco | Foco e interruptor accionable | `test_teclado_y_foco` | A | M |
| QA-ACC-02 | Escalado Qt 100/125/150 | Controles visibles | Categoría dpi | A | M |
| QA-ACC-03 | Pantalla física y Explorer | 1366×768 y 1920×1080, foco visible, sin superposición | Manual | NE | M |
| QA-SEG-01 | Git | Carpetas privadas ignoradas y sin archivos rastreados | `git check-ignore` y `git ls-files` | A | C |
| QA-SEG-02 | Sin red Python | Ningún intento socket/ejecución externa | Auditoría Python de suite rápida, 0 eventos | A | C |
| QA-SEG-03 | Red de proceso nativo Qt | Sin tráfico ni telemetría | Consulta nativa bloqueada (19 errores), ver cierre | B | C |
| QA-SEG-04 | Privacidad y temporales | Sin datos individuales en métricas; no salida parcial | Pruebas negativas y nacionales aprobadas | A | C |
| QA-MAN-01 | XLSX cifrado real | Rechazo comprensible | Crear un libro ficticio cifrado en Excel y seleccionarlo | NE | A |
| QA-MAN-02 | Destino abierto en Excel | No sobreescribir | Abrir XLSX ficticio en Excel y elegirlo como destino | NE | A |
| QA-MAN-03 | ACL real lectura/escritura | Mensaje sin traza; ninguna salida parcial | Usar carpeta de prueba sin permiso de cuenta estándar, sin desactivar seguridad | NE | A |
| QA-MAN-04 | Modelo ausente real | Informar sin salida | Copia aislada del proyecto sin JSON; no tocar el original | NE | A |
| QA-MAN-05 | Rutas especiales y diálogos nativos | Selección/guardado/cancelación, abrir archivo y carpeta | Crear ruta ficticia con espacios, tildes y paréntesis, usar Explorer | NE | M |

## Criterios y límites

El cotejo semántico se realiza celda por celda, incluyendo tipo, orden y encabezado, ignorando metadatos ZIP; se cotejan los registros de entrada reconstruidos y las relaciones. Se comprueba que no haya fórmulas ni merges de salida. Las rutas de inferencia son instrumentación externa que replica la selección de prefijo; no alteran el modelo. Las categorías de generación son etiquetas procedurales, no sexo real. No se calcula exactitud demográfica ni validación costarricense. La estimación es asociación estadística, no determina sexo o género real.

El temporizador Qt mide intervalos de 50 ms durante validación y proceso; el umbral de 1 s es criterio de diagnóstico QA, no promesa de producto. RAM muestreada cada 100 ms y pico de Windows cuando disponible; CPU expresada en núcleos equivalentes. Inicio medido desde importación del trabajador; CLI incluye validación en tiempo de proceso. La GUI verifica el modelo antes del proceso y el motor lo carga nuevamente; las mediciones registran ambas cargas sin cambiar conducta aprobada. La auditoría Python no cubre llamadas nativas de Qt; completar la observación de red con Monitor de recursos filtrado por PID, sin desactivar antivirus, firewall ni otros controles. Las pruebas automatizadas de permisos usan simulación y no sustituyen ACL real.

No publicar archivos de salida. No hay commit, empaquetado ni modificaciones de modelo en esta fase.

## Evidencia histórica anterior a la corrida local (no es el dictamen vigente)

- Primera corrida rápida: 26 ejecuciones aprobadas, 0 fallidas, incluyendo seis pruebas heredadas repetidas (20 casos distintos). 15,86 s de pruebas, 20,46 s de pared, RSS máximo muestreado 179,91 MiB. Windows 11, Python 3.12.2, 8 núcleos lógicos, 7418,50 MiB RAM. Cero intentos externos registrados por el gancho de auditoría Python; no demuestra ausencia de tráfico nativo.
- Evidencia: `Resultados QA/20261203-113717-112230/resumen.json`; seis capturas reales en `rapidas-1/capturas/` (inicio, redimensionado, seleccionado, error, procesamiento, éxito). No son capturas de archivos nacionales.
- Se verificaron los SHA-256 actuales de los dos originales y las dos copias sintéticas contra los informes de preparación: los cuatro coinciden. Modelo definitivo SHA-256 `8c5f2dee26e6b836562e1295853a8216e5aefd3304f64430e0cb9fb4bd75fbbc` intacto. Git no rastrea archivos de las cinco variantes de carpetas privadas.
- Cotejo piloto de 20 registros de estrés ficticios, ambos esquemas de salida: 25 relaciones, equivalencia semántica y XML de las hojas no afectadas; no acredita los escenarios grandes.
- QA-ENU-01: el control de ejecución detectó una conexión HTTPS a telemetría de Visual Studio de origen/contenido no verificado e interrumpió la corrida. No hay salida final ni métricas nacionales. Se requiere ejecución local fuera de esa restricción, preferiblemente sin conectividad, sin desactivar medidas de seguridad. El evento no constituye prueba de que Datara iniciara la conexión ni permite descartar esa posibilidad. No se reintentó para evadir el control.
- Después de la primera suite se eliminó la duplicación heredada y se amplió el ciclo de alternancia; esa versión final aún requiere su propia ejecución. No se han identificado defectos reproducibles del producto en la evidencia completada. No se aprueba todavía la distribución institucional.


## Dictamen de ejecución local — 3 de diciembre de 2026

La corrida `Resultados QA/20261203-114206-348439/resumen.json` sustituye el estado provisional de la primera ejecución. Duración observada aproximada 56 min 33 s (entre creación y última escritura del resumen). 13 categorías aprobadas, ninguna fallida y una bloqueada. Las 21 pruebas rápidas se aprobaron en cada uno de los tres factores Qt (63 ejecuciones). No constituye una certificación del escalado físico de Windows.

| Escenario | Registros | Relaciones | GUI proceso s | CLI proceso s | Pico Windows GUI MiB | RSS GUI muestreado MiB |
|---|---:|---:|---:|---:|---:|---:|
| ENU-01 | 42237 | 46547 | 45,29 | 43,40 | 201,22 | 200,55 |
| ENU-02 | 42237 | 46547 | 68,42 | 63,75 | 221,72 | 220,06 |
| ENU-03 | 79702 | 86983 | 91,64 | 90,16 | 348,88 | 346,84 |
| ENU-04 | 79702 | 86983 | 137,25 | 129,09 | 295,11 | 291,36 |

Se verificaron completamente las tres hojas y la igualdad XML GUI–CLI en los cuatro escenarios. En los pares con/sin sexo, Clientes difiere únicamente por la columna añadida y las otras dos hojas son XML idéntico. SHA-256 de entrada sin cambios. 30 modalidades duplicadas eliminadas de las relaciones de origen según la regla vigente. Máximo intervalo de eventos nacional 326 ms; ningún intervalo superior a 1 s. Los cuatro hilos se liberaron; cierre y segundo procesamiento fueron rechazados correctamente.

Sexo estimado en los dos reportes de prueba: 44936 Masculino, 41960 Femenino, 35043 Indefinido; 86896 aceptados (71,26 %). Rutas aceptadas: 80829 diccionario y 6067 n-gramas. 121939 comprobaciones de equivalencia de variantes aprobadas. No interpretable como distribución real ni exactitud del clasificador.

| Estrés | Relaciones verificadas | GUI proceso s | Pico GUI MiB (Windows) | RSS GUI muestreado MiB | Estado |
|---|---:|---:|---:|---:|---|
| 10000 | 12500 | 18,31 | 132,89 | 131,95 | A |
| 50000 | 62500 | 90,26 | 195,86 | 194,90 | A |
| 100000 | 125000 | 176,22 | 274,13 | 213,00 | A |
| 250000 | 312500 | 445,36 | 510,55 | 424,55 | A |
| 500000 | No verificado | No completado | No disponible | 723,43 | B |

500000: generación de entrada aprobada; ejecución GUI detenida por el supervisor a los 64,48 s al rebasar el límite adaptativo de RSS de 613 MiB. No es un fallo funcional demostrado ni un límite intrínseco del motor; no se verificó su salida. El caso de 250000 superó temporalmente los 613 MiB en la métrica de pico Windows del verificador (671,34 MiB), no en su RSS muestreado (604,14 MiB), que es la métrica del supervisor. No hubo intento externo registrado por auditoría Python en las ejecuciones completadas; sigue pendiente la verificación nativa de red.

Dictamen: QA automatizado satisfactorio para el alcance nacional y hasta 250000 registros ficticios; recomendable avanzar a construcción y validación del paquete Windows. La distribución institucional definitiva queda condicionada a las pruebas manuales pendientes (red nativa, ACL reales, Excel cifrado y bloqueo real, escalado físico, uso prolongado nacional y diálogos del sistema). No se requiere aprobar 500000 para el volumen nacional confirmado; repetir únicamente si se establece como requisito. Sin commit ni empaquetado en esta revisión.


## Cierre formal aprobado y verificaciones complementarias

Capacidad máxima validada: 250.000 registros lógicos ficticios, con 312.500 vínculos de modalidad, en Windows 11, 8 núcleos lógicos y 7418,50 MiB de RAM. No constituye un límite artificial de la aplicación. QA-ESTRES-500000 quedó bloqueado por presupuesto preventivo (613 MiB RSS, observado 723,43 MiB), no por fallo funcional demostrado. No se repetirá salvo cambio de requisito. La campaña integral de 56 minutos queda cerrada para el alcance aprobado.

Evidencia adicional: `Resultados QA/cierre-20261203-125219-415648/cierre.json`. Se usaron únicamente datos enteramente ficticios con marcadores de privacidad. Se introdujo un error deliberado al transformar el segundo registro, después de comenzar la escritura de la salida; la GUI mostró un mensaje genérico, no quedó salida final ni temporales en el directorio aislado y el usuario pudo procesar tres archivos en la misma ventana. Se comprobaron hash de entrada, encabezados, conteo presentado, cierre rechazado durante el trabajo, liberación de hilos Qt (incluidos objetos pendientes de borrado) y cierre final. Se comprobó que los marcadores no aparecieron en mensajes de error, stdout/stderr ni mensajes Qt capturados. No se guardaron mensajes ni identidades en el JSON.

| ID | Caso | Resultado | Estado |
|---|---|---|---|
| QA-CIERRE-ERROR | Fallo después de iniciar escritura y recuperación | Sin salida parcial ni temporales; tres éxitos posteriores | A |
| QA-CIERRE-CICLOS | Tres procesos, ambos formatos, opción alternada | Hilos liberados, cierre protegido y hashes intactos | A |
| QA-CIERRE-MEMORIA | Memoria privada tras primer y tercer ciclo | 293,41 a 296,43 MiB; incremento 3,02 MiB; 378 handles constantes | A (archivos pequeños) |
| QA-CIERRE-PRIVACIDAD | Marcadores ficticios en mensajes/logs y cleanup | Ninguna coincidencia en canales capturados; cero temporales al terminar | A (caso controlado) |
| QA-CIERRE-RED | Muestreo sockets del PID | 0 muestras válidas, 19 errores GetExtendedTcpTable; 0 intentos Python | B (consulta nativa) |
| QA-CIERRE-ABRUPTO | Terminación forzada / pérdida de energía | Sin garantía de limpieza automática; verificar en validación de paquete con fixture ficticio | NE |

Los 250000 registros son capacidad demostrada y no límite de Datara. La cobertura 71,26 % sobre 121939 identidades sintéticas no representa una validación de exactitud sobre población costarricense ni sexo/género real. Las distribuciones y rutas del clasificador constan en el dictamen anterior. La auditoría Python y el muestreo de sockets no equivalen a una captura de paquetes o eventos de red completa. La consulta del sistema fue rechazada en el entorno; cero conexiones observadas con cero muestras válidas NO es evidencia de ausencia de red nativa.

### Pendientes concretos para la validación del ejecutable

1. Ciclos nacionales en una misma sesión y memoria privada: desde PowerShell en raíz del repositorio, ejecutar `python -m qa.cierre --nacionales`. Se ejecuta solamente mayores con opción, menores sin opción y mayores con opción, más un fallo breve controlado. Se mide memoria RSS, privada y handles después de cada ciclo; diferencia privada del primero al tercero superior a 64 MiB se marca para revisión (criterio de diagnóstico, no de producto). El script guarda métricas agregadas en una nueva carpeta ignorada `Resultados QA/cierre-*`. No ejecuta estrés ni compara nuevamente GUI/CLI. En el entorno anterior la ejecución nacional quedó bloqueada por políticas de red; no se ha reintentado allí.
2. Red nativa: ejecutar el comando anterior con datos ficticios en Windows y observar el PID de Python/Datara con `resmon.exe`, pestaña Red, durante arranque, validación y procesamiento. Para identificar los PID: `Get-Process python,Datara -ErrorAction SilentlyContinue | Select-Object Id,ProcessName`. Consulta complementaria: `Get-NetTCPConnection -OwningProcess <PID> -ErrorAction Stop` y `Get-NetUDPEndpoint -OwningProcess <PID> -ErrorAction Stop` (sustituir PID). Si no se permite consultar, registrar bloqueo y solicitar revisión de TI. Para certificar ausencia de conexiones efímeras, usar captura/eventos de red por PID aprobados por TI, sin datos reales. No desactivar seguridad ni publicar trazas. El muestreador del script registra el número de muestras válidas y errores, no direcciones.
3. Temporales: openpyxl escribe XML intermedio que puede contener datos de clientes mientras trabaja. La aplicación limpia temporales en salidas normales y errores capturados según los casos probados; un apagado o terminación forzada puede impedir `finally`. No se garantiza limpieza automática en ese caso. Verificar permisos del directorio temporal de la cuenta estándar y una interrupción forzada SOLO con un archivo completamente ficticio y TEMP/TMP dirigidos a una carpeta de QA aislada. Tras terminar el proceso comprobar el directorio con `Get-ChildItem -LiteralPath $env:TEMP -Force` únicamente si TEMP apunta a esa carpeta aislada; comprobar también el destino. Eliminar manualmente únicamente residuos identificados de esa prueba, nunca archivos de otros procesos. No almacenar temporales en ubicaciones compartidas. La política de recuperación tras apagado abrupto deberá validarse antes de distribuir.
4. Otros casos físicos: Excel cifrado y bloqueado, ACL reales, modelo ausente en copia separada, diálogos nativos y resoluciones/escalados físicos, de acuerdo con QA-MAN-01 a QA-MAN-05 y QA-ACC-03. No requieren repetir las pruebas nacionales completas.

Git: se verificó nuevamente `git check-ignore` para originales, modificados (ambas variantes de nombres), Resultados QA, privado, datos de formación originales y artefactos, *.xlsx, *.tmp, *.log y se añadió `openpyxl.*`. `git ls-files` no devolvió archivos privados en esas rutas. Los cuatro SHA-256 de originales y sintéticos coinciden con los informes de preparación y el JSON aprobado permanece intacto. Los CSV públicos/derivados de formación previamente versionados no son reportes institucionales. Ningún archivo temporal apareció en Resultados QA después de las comprobaciones. No se cambió código productivo ni modelo, se añadió exclusivamente instrumentación QA, documentación y exclusión de temporales. No se realizó commit ni empaquetado.

Dictamen final: QA integral cerrado para la capacidad operativa aprobada, apto para pasar a empaquetado cuando se autorice. La autorización de distribución institucional se mantiene condicionada a las comprobaciones pendientes de seguridad y estabilidad real descritas arriba.
