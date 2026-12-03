# Datara · Motor ENU para Windows

Desde esta carpeta, con Python 3.12 y PowerShell, instalar las dependencias una vez y ejecutar:

```powershell
py -m pip install -r requirements.txt
py datara.py procesar "reporte.xlsx" "resultado.xlsx"
```

La carpeta del destino debe existir. La instalación puede hacerse desde paquetes locales mediante `--no-index --find-links RUTA`. El motor trabaja sin red. Un destino existente se rechaza. El libro final aparece una vez terminada la escritura. La entrada se abre en lectura.

## Desarrollo y comprobación

```powershell
py datara.py sintetizar "original.xlsx" "desarrollo.xlsx" --semilla 13
py datara.py procesar "desarrollo.xlsx" "limpio.xlsx"
py verificar.py "original.xlsx" "desarrollo.xlsx" "limpio.xlsx"
```

La utilidad de desarrollo está dirigida a las dos plantillas nacionales anonimizadas. Exige celdas vacías en las anclas de identidad. Los identificadores de prueba llevan prefijo DEV, grupo y fila física. La semilla controla las combinaciones de nombres y apellidos de un vocabulario local. Los demás campos siguen siendo institucionales. Mantenga los cuatro XLSX en almacenamiento local autorizado. El proyecto excluye XLSX y temporales de Git.

## Lectura y decisiones

`lectura.py` localiza los dos niveles de encabezados por sus etiquetas y exige una de las dos combinaciones de indicadores. La plantilla nacional usa E para región, F–H para oficina, I para establecimiento, J/K para identidad, L/M para edad y fecha. En menores, N/O/P contienen los indicadores y Q–S la modalidad. En mayores son N/O y P, respectivamente. Los datos comienzan en la fila 8. Los pies impresos están fuera de las columnas de datos.

La extensión vertical de Oficina Local define el bloque. La lectura valida las combinaciones verticales de edad, rechaza superposiciones y valores de cliente dentro de una continuación. Conserva registros con identidad coincidente. El índice de bloques se construye una vez. Se lee el XML de la hoja en memoria y se recorren filas con openpyxl en modo de solo lectura. La salida usa escritura secuencial. El consumo incluye el XML descomprimido, los textos compartidos y el índice. Los libros nuevos tienen filtros en las hojas analíticas. El texto se escribe explícitamente como texto, incluso si empieza con un signo igual.

`sinteticos.py` cambia solo las celdas de identidad en el XML y copia las demás partes del paquete. `transformar.py` interpreta los campos y aplica las reglas. `exportar.py` escribe las tres hojas. La futura interfaz puede llamar a `datara.ejecutar("procesar", entrada, salida)`.

## Diccionario de datos

| Hoja Clientes | Tipo y contenido |
|---|---|
| ID de registro | Texto. Grupo y fila física inicial, único dentro del archivo. |
| Dirección Regional, Oficina Local, Establecimiento | Etiquetas territoriales del registro. |
| Nombre del cliente, Número de identificación del cliente | Texto original normalizado. Conserva ceros iniciales en texto y máscaras enteras simples de ceros. |
| Edad original | Expresión de edad del reporte. |
| Edad en meses | Entero, años × 12 + meses. Vacío si no se reconoce. |
| Fecha de evaluación | Fecha Excel. Una fecha ausente queda vacía. Una fecha presente ilegible detiene la exportación. |
| Grupo etario | Menores o Mayores según los indicadores del reporte. |
| Peso para Edad, Peso para Talla, Talla para Edad, IMC para Peso | Texto institucional. Vacío indica faltante. «Fuera del formato» identifica un indicador ausente por diseño. «No Aplica» conserva su significado original. |
| Condición de malnutrición | Sí, No o No determinable según configuración. |
| Modalidades | Texto separado por comas, en orden de aparición. Se retira únicamente la repetición de una misma etiqueta normalizada dentro del bloque. |

**Modalidades** contiene ID de registro y Modalidad. Cada fila representa una relación distinta. Un cliente sin modalidad permanece en Clientes.

**Control de calidad** contiene Control y Valor. Resume totales, faltantes, reglas, resultados de clasificación y las diferencias entre entrada y salida. Las modalidades de entrada incluyen repeticiones.

## Reglas pendientes de validación

El archivo `reglas.json` configura equivalencias exactas por indicador. Se adoptó una base conservadora: únicamente Normal figura como negativo. Ninguna categoría positiva específica fue aprobada en el encargo. Una categoría sin equivalencia queda indeterminada. Un Sí explícito en cualquier indicador aplicable prevalece; para obtener No se requieren negativos en todos los aplicables. El control del libro incluye las equivalencias empleadas. Para aplicar otra tabla validada use `--reglas "reglas-validadas.json"`.

Quedan pendientes el catálogo positivo por indicador, Peso Alto, Alto, Muy Alto, No Aplica y la caracterización de doble carga. Los conteos de la columna derivada deben interpretarse con la configuración que acompaña al archivo.

## Clasificación opcional de nombres · Sprint 2.1 cerrado

El modelo ajustado de 126.364 nombres canónicos está activo en `asociaciones.json` (5.041.465 bytes). La inferencia usa únicamente la biblioteca estándar de Python y mantiene el procesamiento local.

```powershell
python datara.py procesar "reporte.xlsx" "resultado.xlsx" --sexo-estimado
```

Al habilitar la opción se añade exclusivamente la columna **Sexo estimado** a Clientes con Masculino, Femenino o Indefinido. El modo predeterminado mantiene las 16 columnas originales. El diccionario acepta asociaciones con confianza de al menos 80 %; el respaldo de n-gramas requiere 95 %. Los vetos por ambigüedad conocida tienen prioridad. Con `--umbral` se puede elevar la exigencia, sin reducir el mínimo de 95 % del respaldo. `--modelo` permite evaluar un JSON explícito cuando está activada la estimación.

El corpus utiliza fuentes agregadas de México (CDMX), Uruguay (Montevideo), Argentina (RENAPER), Puerto Rico y Estados Unidos (SSA). INE España se excluyó por corrupción del archivo. La evaluación canónica inédita obtuvo 23,88 % de cobertura y 99,37 % de exactitud aceptada. La evaluación temporal obtuvo 81,93 % y 99,14 %, respectivamente. Los 5.409 nombres con ambigüedad agregada conocida quedan vetados; existen 6.728 vetos totales. El modelo presenta limitaciones en nombres ambiguos inéditos.

La estimación representa una asociación estadística basada en nombres. No constituye una determinación del sexo o género real de la persona. No existe todavía una validación específica sobre población costarricense.

Los modelos históricos se conservan en `modelos/`. Los archivos originales, institucionales y las salidas de evaluación masivas quedan excluidos de Git. Los modelos se acompañan de sus huellas SHA-256 y datos de procedencia en [Cierre-sprint-2-1.md](Cierre-sprint-2-1.md). Consulte [Selección definitiva](Seleccion-sprint-2-1.md) para las métricas completas, [Ajuste final](Ajuste-final-sprint-2-1.md) para el método y [Sprint 2.1](Sprint-2-1.md) para las fuentes y licencias.

Pruebas de regresión locales:

```powershell
python -m unittest discover -s tests -v
```

## Interfaz gráfica · Sprint 3.1

```powershell
python -m pip install -r requirements.txt
python -m gui
```

La interfaz de escritorio PySide6 utiliza el motor existente, con selección o arrastre de un XLSX y procesamiento en segundo plano. Consulte [Sprint 3.1](Sprint-3-1.md) para arquitectura, pruebas, capturas y estado de validación visual.

## Distribución portable Windows (candidato)

Desde PowerShell, ` .\compilar.ps1 -InstalarDependencias` prepara y compila la distribución `onedir`. Consulte [Empaquetado Windows](Empaquetado-Windows.md) para dependencias fijadas, auditoría, licencias y validación pendiente antes de distribuir.

La corrección nutricional candidata 1.0.1 y su verificación nacional pendiente se documentan en [Corrección de malnutrición](Correccion-malnutricion.md). La distribución anterior no contiene las reglas corregidas.
