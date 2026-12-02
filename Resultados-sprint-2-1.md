# Evaluación comparativa · Datara Sprint 2.1

**Recomendación: conservar por ahora el modelo operativo y revisar la política de respaldo antes de activar el candidato.** El corpus ampliado mejora cobertura, exactitud y calibración globales, con una regresión en nombres ambiguos inéditos y una ponderación de RENAPER excesiva frente a Uruguay.

Se inspeccionaron los artefactos producidos manualmente. Las 3.420 filas de comparación cubren los seis umbrales y los tres mecanismos. Cada par de métricas usa exactamente las mismas observaciones publicadas. Los ensayos reentrenan ambos modelos con exclusiones comunes. No se reentrenó ni activó modelo en este análisis. Los resultados se ponderan por frecuencia publicada y no son estimaciones validadas para Costa Rica.

## Corpus y artefactos

| Fuente | Filas normalizadas | Nombres únicos de la fuente | Frecuencia observada | Peso nominal | Participación media en diccionario | Masa de ajuste atribuida al máximo |
| --- | --- | --- | --- | --- | --- | --- |
| MX | 174.263 | 11.227 | 5.977.295 | 3 | 5,60 % | 15,60 % |
| UY | 135.520 | 28.901 | 1.903.334 | 3 | 14,75 % | 0,09 % |
| AR | 1.287 | 169 | 4.409.993 | 2,5 | 0,04 % | 63,26 % |
| PR | 25.351 | 3.215 | 692.339 | 3 | 1,10 % | 17,34 % |
| US | 1.991.041 | 105.966 | 375.362.447 | 0,65 | 78,51 % | 3,71 % |

El total es 2.327.462 filas y 126.364 nombres canónicos distintos en la unión. Las frecuencias por fuente son observaciones agregadas, no personas únicas. Los nombres pueden aparecer en varias fuentes. US representa 85,55 % de filas y aproximadamente 96,65 % de la frecuencia total del corpus. Hay 90.672 nombres exclusivos de US. La calibración y los resultados globales por observación pueden quedar dominados por US. El conjunto canónico ampliado contiene 96,05 % de observaciones US.

Se reconstruyó el peso efectivo desde el maestro con la semivida de nueve años. Para cada nombre se normalizan pesos regionales según soporte hasta 100. La participación del diccionario suma esas fracciones dando un voto por nombre. Para el entrenamiento de n-gramas se atribuye la masa total de cada nombre a la fuente que maximiza 1.000 × peso regional / vocabulario regional, multiplicada por el soporte logarítmico acotado del nombre, excluyendo los hashes de calibración (0 y 1). Esta atribución describe el factor de ponderación y no una contribución causal de cada fuente a las predicciones. El peso de US queda atenuado en el ajuste, pero el max favorece AR por su escaso vocabulario y la recencia penaliza a UY. La preponderancia de AR amerita corregir la normalización antes de la promoción.

| Indicador | Original | Candidato |
| --- | --- | --- |
| Nombres canónicos | 760 | 126.364 |
| Nombres compuestos | 0 | 1.244 |
| N-gramas | 3.329 | 59.354 |
| Entradas de diccionario aceptables al 80 % | 74 | 14.926 |
| Tamaño JSON, bytes | 109.252 | 5.284.122 |
| Mediana de inferencia del diccionario, μs/nombre | 0,3161 | 0,3056 |

El vocabulario crece 166,27 veces y el JSON 48,37 veces (5,04 MiB). La microprueba usa 143 nombres del corpus anterior con hashes 8 y 9 y mide consultas a probabilidad sin caché, mediana de cinco pasadas. La diferencia de latencia es pequeña y no acredita rendimiento de nombres nuevos, carga de JSON ni exportación nacional. La proporción de entradas del diccionario aceptables es 9,74 % frente a 11,81 %. Este dato es descriptivo del modelo completo y no equivale a la cobertura de prueba.

## Ensayos al 80 % · totales

| corpus común | escenario | Observaciones | Cobertura | Abstención | Exactitud aceptada | Brier | ECE |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Sprint 2 | canónico | 7.342.642 | 59,82 % → 75,64 % | 40,18 % → 24,36 % | 97,93 % → 97,83 % | 0,0612 → 0,0810 | 6,00 % → 7,71 % |
| Sprint 2 | temporal | 24.551 | 45,37 % → 94,38 % | 54,63 % → 5,62 % | 100,00 % → 100,00 % | 0,0751 → 0,0191 | 24,33 % → 10,57 % |
| Sprint 2 | geográfico PR | 148.541 | 49,56 % → 89,40 % | 50,44 % → 10,60 % | 99,71 % → 100,00 % | 0,0663 → 0,0233 | 18,68 % → 9,49 % |
| Sprint 2 | geográfico US | 41.056.119 | 29,41 % → 81,73 % | 70,59 % → 18,27 % | 93,66 % → 98,17 % | 0,1155 → 0,0474 | 22,03 % → 8,81 % |
| Sprint 2 | ambiguos excluidos | 465.461 | 35,33 % → 100,00 % | 64,67 % → 0,00 % | 61,83 % → 62,82 % | 0,3386 → 0,3452 | 34,07 % → 34,88 % |
| ampliado | canónico | 71.559.697 | 42,94 % → 72,83 % | 57,06 % → 27,17 % | 86,97 % → 93,29 % | 0,1405 → 0,0987 | 11,20 % → 3,96 % |
| ampliado | temporal | 10.440.225 | 33,03 % → 85,28 % | 66,97 % → 14,72 % | 93,80 % → 99,03 % | 0,1125 → 0,0426 | 17,65 % → 7,20 % |
| ampliado | geográfico AR | 4.409.993 | 49,59 % → 98,27 % | 50,41 % → 1,73 % | 97,61 % → 100,00 % | 0,0739 → 0,0070 | 19,69 % → 4,91 % |
| ampliado | geográfico MX | 5.977.295 | 30,99 % → 77,38 % | 69,01 % → 22,62 % | 92,52 % → 99,12 % | 0,1187 → 0,0444 | 20,07 % → 10,99 % |
| ampliado | geográfico PR | 692.339 | 36,09 % → 85,13 % | 63,91 % → 14,87 % | 98,04 % → 99,95 % | 0,0918 → 0,0320 | 18,68 % → 8,50 % |
| ampliado | geográfico US | 375.362.447 | 21,16 % → 78,57 % | 78,84 % → 21,43 % | 85,49 % → 97,19 % | 0,1450 → 0,0623 | 18,40 % → 7,89 % |
| ampliado | geográfico UY | 1.903.334 | 31,55 % → 85,82 % | 68,45 % → 14,18 % | 95,12 % → 99,26 % | 0,1062 → 0,0305 | 22,43 % → 9,40 % |
| ampliado | ambiguos excluidos | 18.086.622 | 40,06 % → 56,45 % | 59,94 % → 43,55 % | 48,68 % → 50,92 % | 0,3929 → 0,3455 | 34,86 % → 27,55 % |

## Seis umbrales · canónico

| corpus común | umbral | Observaciones | Cobertura | Abstención | Exactitud aceptada | Brier | ECE |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Sprint 2 | 0.7 | 7.342.642 | 61,48 % → 80,97 % | 38,52 % → 19,03 % | 97,99 % → 95,50 % | 0,0612 → 0,0810 | 6,00 % → 7,71 % |
| Sprint 2 | 0.75 | 7.342.642 | 61,48 % → 79,37 % | 38,52 % → 20,63 % | 97,99 % → 96,25 % | 0,0612 → 0,0810 | 6,00 % → 7,71 % |
| Sprint 2 | 0.8 | 7.342.642 | 59,82 % → 75,64 % | 40,18 % → 24,36 % | 97,93 % → 97,83 % | 0,0612 → 0,0810 | 6,00 % → 7,71 % |
| Sprint 2 | 0.85 | 7.342.642 | 51,08 % → 74,20 % | 48,92 % → 25,80 % | 97,58 % → 97,79 % | 0,0612 → 0,0810 | 6,00 % → 7,71 % |
| Sprint 2 | 0.9 | 7.342.642 | 47,35 % → 70,00 % | 52,65 % → 30,00 % | 97,39 % → 98,19 % | 0,0612 → 0,0810 | 6,00 % → 7,71 % |
| Sprint 2 | 0.95 | 7.342.642 | 39,44 % → 54,78 % | 60,56 % → 45,22 % | 99,06 % → 100,00 % | 0,0612 → 0,0810 | 6,00 % → 7,71 % |
| ampliado | 0.7 | 71.559.697 | 48,97 % → 81,03 % | 51,03 % → 18,97 % | 86,55 % → 92,30 % | 0,1405 → 0,0987 | 11,20 % → 3,96 % |
| ampliado | 0.75 | 71.559.697 | 47,40 % → 78,69 % | 52,60 % → 21,31 % | 86,92 % → 92,89 % | 0,1405 → 0,0987 | 11,20 % → 3,96 % |
| ampliado | 0.8 | 71.559.697 | 42,94 % → 72,83 % | 57,06 % → 27,17 % | 86,97 % → 93,29 % | 0,1405 → 0,0987 | 11,20 % → 3,96 % |
| ampliado | 0.85 | 71.559.697 | 37,89 % → 65,21 % | 62,11 % → 34,79 % | 85,93 % → 94,73 % | 0,1405 → 0,0987 | 11,20 % → 3,96 % |
| ampliado | 0.9 | 71.559.697 | 31,81 % → 59,56 % | 68,19 % → 40,44 % | 85,03 % → 95,91 % | 0,1405 → 0,0987 | 11,20 % → 3,96 % |
| ampliado | 0.95 | 71.559.697 | 23,31 % → 42,09 % | 76,69 % → 57,91 % | 94,44 % → 97,47 % | 0,1405 → 0,0987 | 11,20 % → 3,96 % |

Brier es el error cuadrático medio de la probabilidad de la clase femenina. ECE se expresa en porcentaje y se calcula por intervalos de probabilidad. Ambos incluyen todos los casos con puntuación, antes del umbral, por lo que permanecen constantes al cambiar el umbral de aceptación. El denominador de calibración puede diferir entre modelos por nombres sin puntuación.

## Por fuente, clase y frecuencia al 80 %

| corpus común | escenario | grupo | Observaciones | Cobertura | Abstención | Exactitud aceptada | Brier | ECE |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Sprint 2 | canónico | Femenino | 2.906.721 | 64,11 % → 72,12 % | 35,89 % → 27,88 % | 95,13 % → 98,70 % | 0,0882 → 0,0706 | 16,05 % → 15,24 % |
| Sprint 2 | canónico | Masculino | 4.435.921 | 57,01 % → 77,94 % | 42,99 % → 22,06 % | 100,00 % → 97,30 % | 0,0411 → 0,0879 | 12,89 % → 17,10 % |
| Sprint 2 | canónico | PR | 25.365 | 70,59 % → 89,58 % | 29,41 % → 10,42 % | 100,00 % → 100,00 % | 0,0181 → 0,0205 | 7,65 % → 6,18 % |
| Sprint 2 | canónico | US | 7.317.277 | 59,78 % → 75,59 % | 40,22 % → 24,41 % | 97,93 % → 97,82 % | 0,0614 → 0,0813 | 6,00 % → 7,73 % |
| Sprint 2 | canónico | frecuente | 7.322.048 | 59,79 % → 75,60 % | 40,21 % → 24,40 % | 97,93 % → 97,82 % | 0,0614 → 0,0812 | 6,00 % → 7,73 % |
| Sprint 2 | canónico | menor frecuencia | 20.594 | 69,16 % → 90,65 % | 30,84 % → 9,35 % | 100,00 % → 100,00 % | 0,0213 → 0,0220 | 8,28 % → 6,15 % |
| Sprint 2 | temporal | Femenino | 10.857 | 29,88 % → 95,74 % | 70,12 % → 4,26 % | 100,00 % → 100,00 % | 0,1099 → 0,0114 | 30,35 % → 8,99 % |
| Sprint 2 | temporal | Masculino | 13.694 | 57,66 % → 93,30 % | 42,34 % → 6,70 % | 100,00 % → 100,00 % | 0,0474 → 0,0253 | 19,73 % → 11,82 % |
| Sprint 2 | temporal | PR | 24.551 | 45,37 % → 94,38 % | 54,63 % → 5,62 % | 100,00 % → 100,00 % | 0,0751 → 0,0191 | 24,33 % → 10,57 % |
| Sprint 2 | temporal | frecuente | 6.072 | 90,81 % → 100,00 % | 9,19 % → 0,00 % | 100,00 % → 100,00 % | 0,0255 → 0,0133 | 14,78 % → 10,92 % |
| Sprint 2 | temporal | menor frecuencia | 18.479 | 30,45 % → 92,54 % | 69,55 % → 7,46 % | 100,00 % → 100,00 % | 0,0916 → 0,0210 | 27,49 % → 10,45 % |
| Sprint 2 | geográfico PR | Femenino | 62.405 | 46,44 % → 96,95 % | 53,56 % → 3,05 % | 99,27 % → 100,00 % | 0,0835 → 0,0087 | 22,73 % → 6,48 % |
| Sprint 2 | geográfico PR | Masculino | 86.136 | 51,83 % → 83,93 % | 48,17 % → 16,07 % | 100,00 % → 100,00 % | 0,0531 → 0,0338 | 19,87 % → 11,85 % |
| Sprint 2 | geográfico PR | PR | 148.541 | 49,56 % → 89,40 % | 50,44 % → 10,60 % | 99,71 % → 100,00 % | 0,0663 → 0,0233 | 18,68 % → 9,49 % |
| Sprint 2 | geográfico PR | frecuente | 57.230 | 58,18 % → 84,39 % | 41,82 % → 15,61 % | 100,00 % → 100,00 % | 0,0491 → 0,0323 | 19,14 % → 12,80 % |
| Sprint 2 | geográfico PR | menor frecuencia | 91.311 | 44,16 % → 92,54 % | 55,84 % → 7,46 % | 99,47 % → 100,00 % | 0,0778 → 0,0176 | 18,53 % → 7,41 % |
| Sprint 2 | geográfico US | Femenino | 17.164.265 | 22,27 % → 82,94 % | 77,73 % → 17,06 % | 86,84 % → 96,23 % | 0,1754 → 0,0591 | 35,36 % → 16,38 % |
| Sprint 2 | geográfico US | Masculino | 23.891.854 | 34,53 % → 80,86 % | 65,47 % → 19,14 % | 96,82 % → 99,61 % | 0,0775 → 0,0391 | 23,28 % → 14,15 % |
| Sprint 2 | geográfico US | US | 41.056.119 | 29,41 % → 81,73 % | 70,59 % → 18,27 % | 93,66 % → 98,17 % | 0,1155 → 0,0474 | 22,03 % → 8,81 % |
| Sprint 2 | geográfico US | ambigua | 465.422 | 0,00 % → 44,88 % | 100,00 % → 55,12 % | — → 79,33 % | 0,2142 → 0,2126 | 13,50 % → 10,51 % |
| Sprint 2 | geográfico US | frecuente | 40.590.697 | 29,74 % → 82,15 % | 70,26 % → 17,85 % | 93,66 % → 98,29 % | 0,1142 → 0,0455 | 22,33 % → 9,03 % |
| Sprint 2 | ambiguos excluidos | Femenino | 211.969 | 47,97 % → 100,00 % | 52,03 % → 0,00 % | 100,00 % → 47,97 % | 0,1635 → 0,4697 | 28,69 % → 50,09 % |
| Sprint 2 | ambiguos excluidos | Masculino | 253.492 | 24,76 % → 100,00 % | 75,24 % → 0,00 % | 0,00 % → 75,24 % | 0,6756 → 0,2411 | 77,89 % → 25,48 % |
| Sprint 2 | ambiguos excluidos | PR | 39 | 0,00 % → 100,00 % | 100,00 % → 0,00 % | — → 100,00 % | — → 0,0000 | — → 0,44 % |
| Sprint 2 | ambiguos excluidos | US | 465.422 | 35,33 % → 100,00 % | 64,67 % → 0,00 % | 61,83 % → 62,82 % | 0,3386 → 0,3453 | 34,07 % → 34,88 % |
| Sprint 2 | ambiguos excluidos | ambigua | 465.461 | 35,33 % → 100,00 % | 64,67 % → 0,00 % | 61,83 % → 62,82 % | 0,3386 → 0,3452 | 34,07 % → 34,88 % |
| ampliado | canónico | AR | 805.178 | 34,10 % → 99,94 % | 65,90 % → 0,06 % | 99,95 % → 100,00 % | 0,0135 → 0,0014 | 8,61 % → 2,68 % |
| ampliado | canónico | Femenino | 38.880.882 | 48,09 % → 77,40 % | 51,91 % → 22,60 % | 81,51 % → 94,03 % | 0,1663 → 0,0770 | 25,68 % → 15,91 % |
| ampliado | canónico | MX | 1.328.239 | 51,26 % → 83,14 % | 48,74 % → 16,86 % | 95,00 % → 98,47 % | 0,0709 → 0,0460 | 6,45 % → 4,50 % |
| ampliado | canónico | Masculino | 32.678.815 | 36,81 % → 67,39 % | 63,19 % → 32,61 % | 95,45 % → 92,27 % | 0,1012 → 0,1245 | 21,25 % → 23,75 % |
| ampliado | canónico | PR | 136.113 | 58,17 % → 86,16 % | 41,83 % → 13,84 % | 98,60 % → 99,02 % | 0,0417 → 0,0338 | 6,95 % → 6,51 % |
| ampliado | canónico | US | 68.737.241 | 42,75 % → 72,16 % | 57,25 % → 27,84 % | 86,52 % → 93,00 % | 0,1440 → 0,1015 | 11,53 % → 4,24 % |
| ampliado | canónico | UY | 552.926 | 55,73 % → 88,37 % | 44,27 % → 11,63 % | 97,70 % → 98,42 % | 0,0307 → 0,0359 | 4,17 % → 3,99 % |
| ampliado | canónico | ambigua | 3.428.048 | 38,85 % → 50,76 % | 61,15 % → 49,24 % | 58,28 % → 51,93 % | 0,3369 → 0,3260 | 32,71 % → 27,18 % |
| ampliado | canónico | frecuente | 62.126.523 | 43,75 % → 73,71 % | 56,25 % → 26,29 % | 87,79 % → 94,70 % | 0,1320 → 0,0874 | 13,21 % → 4,50 % |
| ampliado | canónico | menor frecuencia | 6.005.126 | 36,92 % → 76,34 % | 63,08 % → 23,66 % | 94,11 % → 94,86 % | 0,0951 → 0,0859 | 5,80 % → 2,29 % |
| ampliado | temporal | AR | 428.299 | 49,23 % → 90,15 % | 50,77 % → 9,85 % | 96,75 % → 100,00 % | 0,0831 → 0,0252 | 21,01 % → 14,48 % |
| ampliado | temporal | Femenino | 5.058.989 | 32,89 % → 85,44 % | 67,11 % → 14,56 % | 92,06 % → 98,70 % | 0,1308 → 0,0436 | 29,40 % → 13,25 % |
| ampliado | temporal | MX | 5.041 | 36,14 % → 91,55 % | 63,86 % → 8,45 % | 95,94 % → 99,67 % | 0,1052 → 0,0290 | 19,91 % → 7,78 % |
| ampliado | temporal | Masculino | 5.381.236 | 33,17 % → 85,13 % | 66,83 % → 14,87 % | 95,43 % → 99,34 % | 0,0944 → 0,0417 | 25,71 % → 13,58 % |
| ampliado | temporal | PR | 33.306 | 41,18 % → 90,25 % | 58,82 % → 9,75 % | 99,64 % → 99,98 % | 0,0832 → 0,0238 | 24,22 % → 11,01 % |
| ampliado | temporal | US | 9.973.579 | 32,31 % → 85,06 % | 67,69 % → 14,94 % | 93,58 % → 98,98 % | 0,1141 → 0,0434 | 17,48 % → 6,88 % |
| ampliado | temporal | ambigua | 763.616 | 16,35 % → 7,73 % | 83,65 % → 92,27 % | 54,29 % → 79,30 % | 0,2824 → 0,2432 | 17,47 % → 0,96 % |
| ampliado | temporal | frecuente | 8.372.725 | 33,91 % → 95,54 % | 66,09 % → 4,46 % | 95,52 % → 99,15 % | 0,1030 → 0,0227 | 20,60 % → 6,82 % |
| ampliado | temporal | menor frecuencia | 1.303.884 | 37,17 % → 64,86 % | 62,83 % → 35,14 % | 93,92 % → 99,28 % | 0,0998 → 0,0533 | 4,95 % → 14,73 % |
| ampliado | geográfico AR | AR | 4.409.993 | 49,59 % → 98,27 % | 50,41 % → 1,73 % | 97,61 % → 100,00 % | 0,0739 → 0,0070 | 19,69 % → 4,91 % |
| ampliado | geográfico AR | Femenino | 2.098.115 | 48,66 % → 96,97 % | 51,34 % → 3,03 % | 99,05 % → 100,00 % | 0,0938 → 0,0097 | 25,88 % → 5,54 % |
| ampliado | geográfico AR | Masculino | 2.311.878 | 50,42 % → 99,44 % | 49,58 % → 0,56 % | 96,35 % → 100,00 % | 0,0554 → 0,0046 | 19,28 % → 4,87 % |
| ampliado | geográfico AR | frecuente | 4.404.672 | 49,60 % → 98,27 % | 50,40 % → 1,73 % | 97,61 % → 100,00 % | 0,0738 → 0,0070 | 19,70 % → 4,91 % |
| ampliado | geográfico AR | menor frecuencia | 5.321 | 36,48 % → 94,44 % | 63,52 % → 5,56 % | 95,41 % → 100,00 % | 0,1124 → 0,0180 | 16,56 % → 6,65 % |
| ampliado | geográfico MX | Femenino | 2.901.957 | 29,16 % → 78,07 % | 70,84 % → 21,93 % | 85,27 % → 98,64 % | 0,1635 → 0,0467 | 33,96 % → 16,02 % |
| ampliado | geográfico MX | MX | 5.977.295 | 30,99 % → 77,38 % | 69,01 % → 22,62 % | 92,52 % → 99,12 % | 0,1187 → 0,0444 | 20,07 % → 10,99 % |
| ampliado | geográfico MX | Masculino | 3.075.338 | 32,72 % → 76,72 % | 67,28 % → 23,28 % | 98,63 % → 99,59 % | 0,0797 → 0,0423 | 25,02 % → 15,55 % |
| ampliado | geográfico MX | ambigua | 137.021 | 17,32 % → 14,93 % | 82,68 % → 85,07 % | 54,42 % → 56,15 % | 0,3071 → 0,2618 | 25,02 % → 7,93 % |
| ampliado | geográfico MX | frecuente | 4.663.207 | 30,25 % → 82,60 % | 69,75 % → 17,40 % | 94,59 % → 99,42 % | 0,1102 → 0,0346 | 23,04 % → 11,36 % |
| ampliado | geográfico MX | menor frecuencia | 1.177.067 | 35,54 % → 63,97 % | 64,46 % → 36,03 % | 87,72 % → 98,76 % | 0,1456 → 0,0584 | 13,16 % → 14,94 % |
| ampliado | geográfico PR | Femenino | 269.173 | 32,37 % → 87,39 % | 67,63 % → 12,61 % | 96,21 % → 99,91 % | 0,1198 → 0,0229 | 28,03 % → 8,91 % |
| ampliado | geográfico PR | Masculino | 423.166 | 38,46 % → 83,69 % | 61,54 % → 16,31 % | 99,02 % → 99,97 % | 0,0741 → 0,0378 | 23,12 % → 11,38 % |
| ampliado | geográfico PR | PR | 692.339 | 36,09 % → 85,13 % | 63,91 % → 14,87 % | 98,04 % → 99,95 % | 0,0918 → 0,0320 | 18,68 % → 8,50 % |
| ampliado | geográfico PR | ambigua | 1.253 | 29,85 % → 21,15 % | 70,15 % → 78,85 % | 71,12 % → 58,49 % | 0,2843 → 0,2708 | 23,65 % → 12,39 % |
| ampliado | geográfico PR | frecuente | 303.799 | 36,28 % → 87,27 % | 63,72 % → 12,73 % | 99,95 % → 99,97 % | 0,0825 → 0,0341 | 22,93 % → 10,31 % |
| ampliado | geográfico PR | menor frecuencia | 387.287 | 35,97 % → 83,66 % | 64,03 % → 16,34 % | 96,60 % → 99,96 % | 0,1003 → 0,0296 | 14,61 % → 7,11 % |
| ampliado | geográfico US | Femenino | 185.559.287 | 21,88 % → 79,66 % | 78,12 % → 20,34 % | 74,67 % → 97,11 % | 0,2197 → 0,0614 | 36,77 % → 16,06 % |
| ampliado | geográfico US | Masculino | 189.803.160 | 20,45 % → 77,50 % | 79,55 % → 22,50 % | 96,80 % → 97,27 % | 0,0798 → 0,0631 | 23,72 % → 17,33 % |
| ampliado | geográfico US | US | 375.362.447 | 21,16 % → 78,57 % | 78,84 % → 21,43 % | 85,49 % → 97,19 % | 0,1450 → 0,0623 | 18,40 % → 7,89 % |
| ampliado | geográfico US | ambigua | 17.832.492 | 15,44 % → 39,56 % | 84,56 % → 60,44 % | 55,60 % → 60,86 % | 0,3395 → 0,2765 | 30,42 % → 15,25 % |
| ampliado | geográfico US | frecuente | 329.053.102 | 21,41 % → 81,98 % | 78,59 % → 18,02 % | 86,03 % → 98,38 % | 0,1408 → 0,0465 | 20,02 % → 9,10 % |
| ampliado | geográfico US | menor frecuencia | 28.476.853 | 21,87 % → 63,61 % | 78,13 % → 36,39 % | 92,55 % → 93,57 % | 0,1020 → 0,1105 | 8,26 % → 6,35 % |
| ampliado | geográfico UY | Femenino | 927.610 | 32,56 % → 85,34 % | 67,44 % → 14,66 % | 92,79 % → 99,40 % | 0,1327 → 0,0260 | 29,63 % → 11,40 % |
| ampliado | geográfico UY | Masculino | 975.724 | 30,60 % → 86,27 % | 69,40 % → 13,73 % | 97,48 % → 99,13 % | 0,0812 → 0,0347 | 25,13 % → 12,41 % |
| ampliado | geográfico UY | UY | 1.903.334 | 31,55 % → 85,82 % | 68,45 % → 14,18 % | 95,12 % → 99,26 % | 0,1062 → 0,0305 | 22,43 % → 9,40 % |
| ampliado | geográfico UY | ambigua | 7.234 | 39,12 % → 41,64 % | 60,88 % → 58,36 % | 53,89 % → 65,54 % | 0,3388 → 0,2668 | 28,13 % → 12,51 % |
| ampliado | geográfico UY | frecuente | 1.138.064 | 30,72 % → 89,35 % | 69,28 % → 10,65 % | 98,42 % → 99,59 % | 0,0972 → 0,0245 | 25,88 % → 10,42 % |
| ampliado | geográfico UY | menor frecuencia | 758.036 | 32,73 % → 80,94 % | 67,27 % → 19,06 % | 90,94 % → 98,88 % | 0,1214 → 0,0372 | 16,61 % → 8,08 % |
| ampliado | ambiguos excluidos | AR | 2.106 | 100,00 % → 0,00 % | 0,00 % → 100,00 % | 100,00 % → — | 0,0252 → 0,0989 | 15,88 % → 31,45 % |
| ampliado | ambiguos excluidos | Femenino | 9.186.572 | 41,07 % → 54,08 % | 58,93 % → 45,92 % | 45,58 % → 54,56 % | 0,3842 → 0,3081 | 50,62 % → 44,95 % |
| ampliado | ambiguos excluidos | MX | 303.158 | 55,38 % → 35,91 % | 44,62 % → 64,09 % | 85,85 % → 67,25 % | 0,1625 → 0,2103 | 19,93 % → 26,38 % |
| ampliado | ambiguos excluidos | Masculino | 8.900.050 | 39,02 % → 58,89 % | 60,98 % → 41,11 % | 52,05 % → 47,46 % | 0,4029 → 0,3842 | 51,80 % → 51,60 % |
| ampliado | ambiguos excluidos | PR | 24.029 | 77,47 % → 34,41 % | 22,53 % → 65,59 % | 96,98 % → 90,24 % | 0,0617 → 0,1217 | 14,53 % → 25,15 % |
| ampliado | ambiguos excluidos | US | 17.736.046 | 39,73 % → 56,85 % | 60,27 % → 43,15 % | 47,61 % → 50,70 % | 0,3988 → 0,3481 | 35,77 % → 28,16 % |
| ampliado | ambiguos excluidos | UY | 21.283 | 52,15 % → 41,00 % | 47,85 % → 59,00 % | 73,93 % → 62,18 % | 0,2175 → 0,2603 | 21,91 % → 31,18 % |
| ampliado | ambiguos excluidos | ambigua | 18.086.622 | 40,06 % → 56,45 % | 59,94 % → 43,55 % | 48,68 % → 50,92 % | 0,3929 → 0,3455 | 34,86 % → 27,55 % |

## Métodos

| corpus común | escenario | método | Observaciones | Cobertura | Abstención | Exactitud aceptada | Brier | ECE |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Sprint 2 | canónico | diccionario | 7.342.642 | 0,00 % → 0,00 % | 100,00 % → 100,00 % | — → — | — → — | — → — |
| Sprint 2 | canónico | gramas | 7.342.642 | 59,82 % → 75,64 % | 40,18 % → 24,36 % | 97,93 % → 97,83 % | 0,0612 → 0,0810 | 6,00 % → 7,71 % |
| Sprint 2 | canónico | hibrido | 7.342.642 | 59,82 % → 75,64 % | 40,18 % → 24,36 % | 97,93 % → 97,83 % | 0,0612 → 0,0810 | 6,00 % → 7,71 % |
| Sprint 2 | temporal | diccionario | 24.551 | 42,14 % → 94,38 % | 57,86 % → 5,62 % | 100,00 % → 100,00 % | 0,0769 → 0,0191 | 24,98 % → 10,57 % |
| Sprint 2 | temporal | gramas | 24.551 | 93,89 % → 98,21 % | 6,11 % → 1,79 % | 100,00 % → 100,00 % | 0,0071 → 0,0033 | 5,16 % → 2,42 % |
| Sprint 2 | temporal | hibrido | 24.551 | 45,37 % → 94,38 % | 54,63 % → 5,62 % | 100,00 % → 100,00 % | 0,0751 → 0,0191 | 24,33 % → 10,57 % |
| Sprint 2 | geográfico PR | diccionario | 148.541 | 31,18 % → 89,39 % | 68,82 % → 10,61 % | 100,00 % → 100,00 % | 0,0745 → 0,0233 | 23,83 % → 9,49 % |
| Sprint 2 | geográfico PR | gramas | 148.541 | 80,61 % → 96,36 % | 19,39 % → 3,64 % | 99,59 % → 100,00 % | 0,0213 → 0,0068 | 4,97 % → 3,68 % |
| Sprint 2 | geográfico PR | hibrido | 148.541 | 49,56 % → 89,40 % | 50,44 % → 10,60 % | 99,71 % → 100,00 % | 0,0663 → 0,0233 | 18,68 % → 9,49 % |
| Sprint 2 | geográfico US | diccionario | 41.056.119 | 15,31 % → 78,49 % | 84,69 % → 21,51 % | 99,60 % → 99,12 % | 0,1077 → 0,0377 | 28,02 % → 9,96 % |
| Sprint 2 | geográfico US | gramas | 41.056.119 | 57,82 % → 82,20 % | 42,18 % → 17,80 % | 96,05 % → 96,02 % | 0,0505 → 0,0661 | 3,17 % → 2,71 % |
| Sprint 2 | geográfico US | hibrido | 41.056.119 | 29,41 % → 81,73 % | 70,59 % → 18,27 % | 93,66 % → 98,17 % | 0,1155 → 0,0474 | 22,03 % → 8,81 % |
| Sprint 2 | ambiguos excluidos | diccionario | 465.461 | 0,00 % → 0,00 % | 100,00 % → 100,00 % | — → — | — → — | — → — |
| Sprint 2 | ambiguos excluidos | gramas | 465.461 | 35,33 % → 100,00 % | 64,67 % → 0,00 % | 61,83 % → 62,82 % | 0,3386 → 0,3452 | 34,07 % → 34,88 % |
| Sprint 2 | ambiguos excluidos | hibrido | 465.461 | 35,33 % → 100,00 % | 64,67 % → 0,00 % | 61,83 % → 62,82 % | 0,3386 → 0,3452 | 34,07 % → 34,88 % |
| ampliado | canónico | diccionario | 71.559.697 | 0,00 % → 0,00 % | 100,00 % → 100,00 % | — → — | — → — | — → — |
| ampliado | canónico | gramas | 71.559.697 | 42,94 % → 72,83 % | 57,06 % → 27,17 % | 86,97 % → 93,29 % | 0,1405 → 0,0987 | 11,20 % → 3,96 % |
| ampliado | canónico | hibrido | 71.559.697 | 42,94 % → 72,83 % | 57,06 % → 27,17 % | 86,97 % → 93,29 % | 0,1405 → 0,0987 | 11,20 % → 3,96 % |
| ampliado | temporal | diccionario | 10.440.225 | 14,35 % → 85,06 % | 85,65 % → 14,94 % | 99,07 % → 99,05 % | 0,1033 → 0,0424 | 27,18 % → 7,23 % |
| ampliado | temporal | gramas | 10.440.225 | 63,14 % → 78,56 % | 36,86 % → 21,44 % | 95,55 % → 93,60 % | 0,0677 → 0,0894 | 2,25 % → 3,63 % |
| ampliado | temporal | hibrido | 10.440.225 | 33,03 % → 85,28 % | 66,97 % → 14,72 % | 93,80 % → 99,03 % | 0,1125 → 0,0426 | 17,65 % → 7,20 % |
| ampliado | geográfico AR | diccionario | 4.409.993 | 33,48 % → 98,26 % | 66,52 % → 1,74 % | 100,00 % → 100,00 % | 0,0742 → 0,0070 | 23,92 % → 4,91 % |
| ampliado | geográfico AR | gramas | 4.409.993 | 75,00 % → 88,38 % | 25,00 % → 11,62 % | 98,42 % → 99,84 % | 0,0218 → 0,0254 | 5,29 % → 8,65 % |
| ampliado | geográfico AR | hibrido | 4.409.993 | 49,59 % → 98,27 % | 50,41 % → 1,73 % | 97,61 % → 100,00 % | 0,0739 → 0,0070 | 19,69 % → 4,91 % |
| ampliado | geográfico MX | diccionario | 5.977.295 | 14,86 % → 76,76 % | 85,14 % → 23,24 % | 98,55 % → 99,28 % | 0,1085 → 0,0429 | 28,44 % → 11,20 % |
| ampliado | geográfico MX | gramas | 5.977.295 | 69,50 % → 89,02 % | 30,50 % → 10,98 % | 96,61 % → 97,95 % | 0,0528 → 0,0418 | 4,82 % → 3,24 % |
| ampliado | geográfico MX | hibrido | 5.977.295 | 30,99 % → 77,38 % | 69,01 % → 22,62 % | 92,52 % → 99,12 % | 0,1187 → 0,0444 | 20,07 % → 10,99 % |
| ampliado | geográfico PR | diccionario | 692.339 | 19,21 % → 83,93 % | 80,79 % → 16,07 % | 99,96 % → 99,96 % | 0,0931 → 0,0317 | 26,62 % → 8,62 % |
| ampliado | geográfico PR | gramas | 692.339 | 67,03 % → 91,47 % | 32,97 % → 8,53 % | 98,26 % → 99,60 % | 0,0436 → 0,0190 | 5,06 % → 4,74 % |
| ampliado | geográfico PR | hibrido | 692.339 | 36,09 % → 85,13 % | 63,91 % → 14,87 % | 98,04 % → 99,95 % | 0,0918 → 0,0320 | 18,68 % → 8,50 % |
| ampliado | geográfico US | diccionario | 375.362.447 | 4,34 % → 69,90 % | 95,66 % → 30,10 % | 98,55 % → 98,57 % | 0,1213 → 0,0483 | 29,40 % → 9,86 % |
| ampliado | geográfico US | gramas | 375.362.447 | 37,17 % → 77,18 % | 62,83 % → 22,82 % | 90,86 % → 93,97 % | 0,0996 → 0,0910 | 6,69 % → 2,17 % |
| ampliado | geográfico US | hibrido | 375.362.447 | 21,16 % → 78,57 % | 78,84 % → 21,43 % | 85,49 % → 97,19 % | 0,1450 → 0,0623 | 18,40 % → 7,89 % |
| ampliado | geográfico UY | diccionario | 1.903.334 | 12,08 % → 84,25 % | 87,92 % → 15,75 % | 99,50 % → 99,39 % | 0,1150 → 0,0289 | 30,73 % → 9,63 % |
| ampliado | geográfico UY | gramas | 1.903.334 | 72,61 % → 92,50 % | 27,39 % → 7,50 % | 97,61 % → 98,93 % | 0,0357 → 0,0229 | 3,66 % → 1,54 % |
| ampliado | geográfico UY | hibrido | 1.903.334 | 31,55 % → 85,82 % | 68,45 % → 14,18 % | 95,12 % → 99,26 % | 0,1062 → 0,0305 | 22,43 % → 9,40 % |
| ampliado | ambiguos excluidos | diccionario | 18.086.622 | 0,00 % → 0,00 % | 100,00 % → 100,00 % | — → — | — → — | — → — |
| ampliado | ambiguos excluidos | gramas | 18.086.622 | 40,06 % → 56,45 % | 59,94 % → 43,55 % | 48,68 % → 50,92 % | 0,3929 → 0,3455 | 34,86 % → 27,55 % |
| ampliado | ambiguos excluidos | hibrido | 18.086.622 | 40,06 % → 56,45 % | 59,94 % → 43,55 % | 48,68 % → 50,92 % | 0,3929 → 0,3455 | 34,86 % → 27,55 % |

En el ensayo canónico todos los nombres están fuera del diccionario por construcción, por lo que el híbrido coincide con n-gramas. En temporal y geográfico sí puede utilizar asociaciones conocidas de otras cohortes o fuentes. Se retiene una fuente completa en cada ensayo geográfico y cada nombre canónico entero en el ensayo canónico. Las cifras de Argentina son especialmente optimistas porque la fuente solo comprende los top 20 por sexo, provincia y año. Uruguay no aparece en el ensayo temporal reciente porque su serie finaliza en 2012.

## Regresiones y decisión

- Canónico ampliado: la cobertura aumenta 29,89 puntos y la exactitud aceptada 6,32 puntos. ECE disminuye 7,24 puntos y Brier de 0,1405 a 0,0987.

- Canónico del corpus anterior: la cobertura aumenta 15,82 puntos con una caída de exactitud de 0,10 puntos. Brier y ECE empeoran. En el ampliado, exactitud masculina cae de 95,45 % a 92,27 % y su ECE sube de 21,25 % a 23,75 %. En Uruguay el Brier canónico empeora de 0,0307 a 0,0359.

- Nombres ambiguos desconocidos del corpus ampliado: el candidato acepta 56,45 % con 50,92 % de exactitud. En el estrato ambiguo canónico acepta 50,76 % y acierta 51,93 %, frente a 38,85 % y 58,28 %. En los ambiguos del corpus previo llega al 100 % de cobertura con 62,82 % de exactitud. La abstención del respaldo es insuficiente cuando desconoce la ambigüedad.

- En temporal ampliado la ambigüedad conocida se maneja mejor: acepta 7,73 % con 79,30 % de exactitud. Al auditar el diccionario final contra las frecuencias agregadas del corpus, 5.409 nombres tienen minoría de al menos 15 % y 147 todavía reciben estimación al 80 % (2,72 % de nombres ambiguos, que concentran 21,44 % de sus observaciones). Es un diagnóstico interno del artefacto completo, sin pretensión de evaluación fuera de muestra. Las reglas actuales detectan conflicto entre zonas y ambigüedad regional ponderada con soporte, pero permiten algunos casos de ambigüedad agregada.

- La mayor cobertura y exactitud a 90 % y 95 % en el conjunto canónico permite investigar ajustes, pero cambiar solo el umbral no resuelve los conflictos de ambigüedad. Se conserva 80 % como referencia acordada.

- Debe revisarse el uso del respaldo con nombres inéditos y la ponderación por fuente antes de activar el candidato. Los resultados geográficos no prueban generalización a Costa Rica; faltan una muestra independiente costarricense y datos de cohortes actuales uruguayas. El entrenamiento y la prueba usan nombres de pila agregados, no los reportes ENU.

El modelo original conserva el SHA-256 50469d9969c1ee8bfc71d3d01cf7a4301035c54958b07ee564090641b5ab4a1c, igual al archivo de referencia. El modelo candidato permanece separado. Los originales se mantienen excluidos de Git. INE se excluyó por corrupción del XLSX.

Archivo completo de métricas: formacion/artefactos/sprint-2-1/comparacion.csv.
