# Preparación de reportes ENU sintéticos · fase previa a QA

## Generación

Los originales se encuentran en `excels_originales/` y las salidas en `excels_modificados/`. Se utiliza el nombre de carpeta establecido al inicio del encargo. Ambas carpetas, así como la variante «Excels modificados», están excluidas de Git. Se comprobó que no hay ningún archivo rastreado en ellas.

La semilla predeterminada es **13**. Se deriva una secuencia independiente para cada grupo etario, evitando repetir la misma secuencia entre reportes. El generador usa exclusivamente componentes redactados manualmente y combinaciones silábicas procedurales. La selección de estrategia primaria tiene pesos 43 % habitual, 9 % potencialmente ambiguo, 14 % internacional, 14 % poco frecuente y 20 % inventado. Un 30 % de los nombres recibe un segundo nombre de pila. Se combinan uno o dos apellidos simples o compuestos y variaciones controladas de tildes, caja y espacios. Las categorías son estrategias de generación, no etiquetas de sexo.

La identificación es un identificador de desarrollo con prefijo por grupo y número de fila inicial; es texto y es única dentro del grupo y entre grupos distintos. El método genera únicamente las identidades de las anclas de registros lógicos detectadas por Reporte. Se preservan los demás bytes del paquete XLSX. Se rechaza una entrada con identidad presente o una salida existente.

No se consultaron datasets de formación, CSV de entrenamiento, modelos JSON ni el clasificador de Datara. Las coincidencias naturales con nombres existentes son posibles. Las identidades se utilizarán exclusivamente como datos de prueba ficticios; no permiten certificar precisión de clasificación sobre población real.

## Verificación consolidada · fase concluida

La generación de mayores y menores terminó correctamente. Se releyeron ambos reportes mediante el motor durante sus respectivas generaciones. En la revisión independiente posterior, se restauraron en memoria únicamente las celdas sintéticas; el XML restaurado y todas las demás partes de cada paquete XLSX coincidieron byte por byte con el original. Las anclas de nombre e identificación coinciden exactamente con los rangos lógicos, sin duplicados ni faltantes. Se verificó el conjunto de identificaciones de ambos reportes: 121.939 valores únicos, todos de texto con prefijo DEV por grupo y fila de ancla.

| Indicador | Mayores | Menores | Total |
|---|---:|---:|---:|
| Registros lógicos de entrada y releídos por el motor | 42.237 | 79.702 | 121.939 |
| Filas de datos | 46.556 | 87.004 | 133.560 |
| Filas físicas XML, incluidos encabezados y pies | 46.571 | 87.020 | 133.591 |
| Rangos combinados | 75.002 | 226.607 | 301.609 |
| Nombres generados y verificados | 42.237 | 79.702 | 121.939 |
| Identificaciones generadas, únicas y verificadas | 42.237 | 79.702 | 121.939 |
| Nombres de pila distintos según componentes | 16.047 | 26.879 | 36.837 |
| Nombres completos distintos | 42.077 | 79.117 | 120.630 |
| Nombres completos distintos normalizados | 41.940 | 78.699 | 119.638 |
| Tamaño original, bytes | 3.104.968 | 7.076.691 | 10.181.659 |
| Tamaño modificado, bytes | 3.524.450 | 7.673.571 | 11.198.021 |
| Generación, segundos | 14,99 | 35,44 | 50,43 |
| Cotejo, segundos | 17,35 | 37,45 | 54,80 |
| Pico RSS de cada proceso, MiB | 159,80 | 300,83 | — |

Las cifras de nombres distintos consolidados son uniones reales, no sumas de los conteos por grupo. Se verificó la reproducibilidad de cada nombre en memoria mediante la semilla 13 y la secuencia por grupo, sin reescribir archivos. Los tiempos corresponden a las corridas registradas; los picos de memoria no son sumables.

### SHA-256

| Archivo | SHA-256 |
|---|---|
| Original mayores (antes, después y revisión) | 25d34f92bc47e911d80522056f37d35ec89c96045bbedc20708d455c62ed32a9 |
| Original menores (antes, después y revisión) | 9727c411021128ed7b488dce77c6ae269bcecc819669abdd9690a8e2042d282f |
| Sintético mayores | d1134cabc1808089e4f5905f32d9ba9597c131863c509aac93eaeb437b45092b |
| Sintético menores | 7f0b4e5e3785a373b086b6e070a50792b260baea79fe8afba094b822c12d0bda |

### Diversidad consolidada

| Estrategia primaria | Mayores | Menores | Total |
|---|---:|---:|---:|
| Habitual | 18.202 | 34.184 | 52.386 |
| Potencialmente ambiguo | 3.801 | 7.194 | 10.995 |
| Internacional | 5.950 | 11.198 | 17.148 |
| Poco frecuente | 5.878 | 11.043 | 16.921 |
| Inventado | 8.406 | 16.083 | 24.489 |
| Total | 42.237 | 79.702 | 121.939 |

| Tipo o variante | Mayores | Menores | Total |
|---|---:|---:|---:|
| Pila simple | 29.518 | 55.992 | 85.510 |
| Pila compuesta | 12.719 | 23.710 | 36.429 |
| Algún apellido compuesto | 9.119 | 17.283 | 26.402 |
| Supresión efectiva de tildes | 2.958 | 5.926 | 8.884 |
| Mayúsculas | 4.975 | 9.367 | 14.342 |
| Minúsculas | 1.688 | 3.144 | 4.832 |
| Espacios dobles | 3.437 | 6.198 | 9.635 |

Las variantes pueden coexistir. La revisión del código confirma que la generación usa aleatoriedad local, componentes manuales y reglas silábicas, sin leer fuentes de entrenamiento ni inferencia.

Se verificó otra vez la exclusión de ambos directorios y sus contenidos mediante Git. Los originales y modificados se mantienen en sus respectivas carpetas locales. El informe se limita a métricas agregadas. No se ejecutó el QA integral ni se modificó el clasificador.

**Estado: fase de preparación concluida. Los dos reportes quedan disponibles para el QA posterior.**
