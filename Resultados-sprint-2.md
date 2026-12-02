# Resultados del Sprint 2

Se entrenó sobre 760 nombres canónicos de 3.593 filas de nombre, zona y período. El ensayo canónico reservó 143 nombres. La unidad de ponderación en las métricas es la frecuencia publicada. Los intervalos ausentes de los rankings limitan la interpretación de estas cifras.

## Comparación a umbral 0,80

| Ensayo | Método | Cobertura | Abstención | Exactitud aceptada | Brier | ECE |
| --- | --- | --- | --- | --- | --- | --- |
| canónico | diccionario | 0,00 % | 100,00 % | — | — | — |
| canónico | gramas | 59,82 % | 40,18 % | 97,93 % | 0,061 | 0,060 |
| canónico | hibrido | 59,82 % | 40,18 % | 97,93 % | 0,061 | 0,060 |
| temporal | diccionario | 42,14 % | 57,86 % | 100,00 % | 0,077 | 0,250 |
| temporal | gramas | 93,89 % | 6,11 % | 100,00 % | 0,007 | 0,052 |
| temporal | hibrido | 45,37 % | 54,63 % | 100,00 % | 0,075 | 0,243 |
| geográfico PR | diccionario | 31,18 % | 68,82 % | 100,00 % | 0,075 | 0,238 |
| geográfico PR | gramas | 80,61 % | 19,39 % | 99,59 % | 0,021 | 0,050 |
| geográfico PR | hibrido | 49,56 % | 50,44 % | 99,71 % | 0,066 | 0,187 |
| geográfico US | diccionario | 15,31 % | 84,69 % | 99,60 % | 0,108 | 0,280 |
| geográfico US | gramas | 57,82 % | 42,18 % | 96,05 % | 0,050 | 0,032 |
| geográfico US | hibrido | 29,41 % | 70,59 % | 93,66 % | 0,116 | 0,220 |
| ambiguos excluidos | diccionario | 0,00 % | 100,00 % | — | — | — |
| ambiguos excluidos | gramas | 35,33 % | 64,67 % | 61,83 % | 0,339 | 0,341 |
| ambiguos excluidos | hibrido | 35,33 % | 64,67 % | 61,83 % | 0,339 | 0,341 |

## Umbral del híbrido sobre nombres excluidos

| Umbral | Cobertura | Abstención | Exactitud aceptada | Riesgo |
| --- | --- | --- | --- | --- |
| 70,00 % | 61,48 % | 38,52 % | 97,99 % | 2,01 % |
| 75,00 % | 61,48 % | 38,52 % | 97,99 % | 2,01 % |
| 80,00 % | 59,82 % | 40,18 % | 97,93 % | 2,07 % |
| 85,00 % | 51,08 % | 48,92 % | 97,58 % | 2,42 % |
| 90,00 % | 47,35 % | 52,65 % | 97,39 % | 2,61 % |
| 95,00 % | 39,44 % | 60,56 % | 99,06 % | 0,94 % |

![Curva de riesgo y cobertura](formacion/riesgo-cobertura.png)

## Resultados por clase, fuente y frecuencia

| Estrato canónico | Observaciones | Cobertura | Exactitud aceptada |
| --- | --- | --- | --- |
| Femenino | 2906721 | 64,11 % | 95,13 % |
| Masculino | 4435921 | 57,01 % | 100,00 % |
| PR | 25365 | 70,59 % | 100,00 % |
| US | 7317277 | 59,78 % | 97,93 % |
| frecuente | 7322048 | 59,79 % | 97,93 % |
| menor frecuencia | 20594 | 69,16 % | 100,00 % |

## Decisión y límites

Se conserva 0,80 como referencia solicitada. Elevarlo a 0,95 reduce la cobertura canónica de 59,82 % a 39,44 % y eleva la exactitud aceptada de 97,93 % a 99,06 %. A 0,80, la prueba de los tres nombres ambiguos excluidos registró 61,83 % de exactitud aceptada. Los tres quedan como Indefinido cuando su ambigüedad sí consta en el modelo final. El ECE de 0,243 en el ensayo temporal indica que los puntajes del híbrido requieren cautela como probabilidades individuales.

Un único organismo, dos poblaciones y rankings de popularidad limitan la transferencia. No se evaluó exactitud en población infantil costarricense. La menor frecuencia representa el segmento bajo de estos rankings.

## Inferencia local

Artefacto JSON de 109.252 bytes. En una pasada sobre los 760 nombres del vocabulario con apellidos ficticios, la carga tomó 4,63 ms y la inferencia 11,35 µs por entrada en promedio. En la repetición con caché tomó 9,33 µs. Las cifras de Excel incluyen lectura y escritura.

Pruebas adicionales pasaron para abstención con entradas vacías, puntuación, iniciales y cadena fuera de distribución, equivalencia de acentos, distinción de ñ, invariancia al cambiar apellidos y dominio de las salidas en los seis umbrales.

Al ponderar cada nombre canónico por igual a umbral 0,80, se aceptaron 80 de 143 nombres inéditos (55,94 %). La exactitud media por nombre aceptado fue 97,50 %. Esta lectura reduce la influencia de los nombres estadounidenses con millones de observaciones agregadas.

En un segundo entrenamiento se reprodujo el mismo artefacto JSON. Las 558 filas de evaluación coincidieron con tolerancia absoluta de 10⁻¹² en las métricas.


## Comprobación de los libros ENU

| Reporte | Registros verificados | Base, s | Enriquecido, s | Diferencia, s | Base, MiB | Enriquecido, MiB | Diferencia, MiB |
|---|---:|---:|---:|---:|---:|---:|---:|
| Mayores | 42.237 | 48,37 | 48,11 | −0,26 | 146,42 | 147,02 | +0,60 |
| Menores | 79.702 | 89,31 | 98,34 | +9,03 | 288,37 | 291,45 | +3,08 |

Tiempos de pared y picos de memoria residente de corridas individuales. Las mediciones corresponden al procesamiento completo, con lectura y exportación de Excel. La diferencia de tiempo en mayores está dentro de la variación entre corridas. El modelo local ocupó 109.252 bytes.

El cotejo de entrega comparó todas las celdas originales de Clientes con el Sprint 1, incluyendo sus tipos. Se verificó la adición de la columna Q, «Sexo estimado», y se recalculó localmente cada estimación con el modelo entregado. El XML de Modalidades y Control de calidad coincidió byte por byte con la salida del Sprint 1.


| Reporte sintético | Masculino | Femenino | Indefinido |
|---|---:|---:|---:|
| Mayores | 10.661 | 6.302 | 25.274 |
| Menores | 19.990 | 11.964 | 47.748 |

Estos conteos únicamente verifican la integración del modelo. Se desconoce el desempeño sobre nombres de los clientes.
