# Comprobaciones nacionales · Sprint 1

Ejecución local en Windows con Python 3.12.2, openpyxl 3.1.5 y lxml 6.1.1. Se usaron los dos XLSX de 13 de julio de 2026. Sus copias originales en la carpeta del proyecto y Descargas coinciden por SHA-256.

| Medición | Menores | Mayores |
|---|---:|---:|
| Rangos combinados en la hoja original | 226.607 | 75.002 |
| Bloques de oficina de los datos | 79.702 | 42.237 |
| Identidades ficticias generadas | 79.702 | 42.237 |
| Clientes en la exportación | 79.702 | 42.237 |
| Modalidades originales | 87.004 | 46.556 |
| Repeticiones dentro del mismo bloque | 21 | 9 |
| Relaciones distintas de salida | 86.983 | 46.547 |
| Fechas o edades sin interpretar | 0 | 0 |
| Registros sin modalidad | 0 | 0 |
| Condición No | 66.920 | 29.013 |
| Condición No determinable | 12.782 | 13.224 |
| Generación de la copia, segundos | 35,36 | 13,84 |
| Procesamiento de la copia, segundos | 95,62 | 42,52 |
| Procesamiento del original anonimizado, segundos | 84,48 | 45,43 |
| Pico de memoria residente del proceso sobre el original, MiB | 291,1 | 145,8 |

Los tiempos corresponden a corridas individuales, algunas con otras verificaciones ejecutándose en paralelo. La memoria se midió con el contador de pico de working set de Windows vía psutil, usado únicamente en la medición.

El verificador independiente toma las combinaciones F:H y reconstruye cada bloque del diseño nacional. Compara las identidades, las tres variables territoriales, la fecha, la edad original y en meses, cada indicador, la lista concatenada y cada relación de la hoja Modalidades. Comprueba la unicidad de las identificaciones ficticias y la ausencia de fórmulas y combinaciones en las tres hojas exportadas. En las copias de desarrollo revierte en memoria las inserciones J/K y compara el XML completo con el original. Compara también el contenido de todas las demás partes del paquete XLSX.

La prueba funcional pequeña incluyó identificación 00123, texto que comienza por igual, encabezados desplazados, modalidad repetida, resultado nutricional indeterminado, archivo incompatible y destino existente. El procesamiento mantuvo el texto literal y rechazó los dos últimos casos.

Las 30 repeticiones de modalidad son la única reducción en el número de relaciones. Los conteos corresponden a registros de evaluación. El motor conserva posibles evaluaciones repetidas de una persona.
