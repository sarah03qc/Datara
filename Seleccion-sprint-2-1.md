# Selección definitiva · Datara Sprint 2.1

**Recomendación: seleccionar el candidato ajustado (diccionario 80 %, respaldo 95 %).** El uso sigue siendo descriptivo y exploratorio con una categoría Indefinido explícita. Este modelo ofrece el compromiso preferido de exactitud y abstención, especialmente en las cohortes recientes y geográficas. La pérdida de cobertura en nombres inéditos es considerable y deberá mantenerse visible en la interpretación de las salidas.

Las tablas presentan las tres versiones en orden original / ampliado / ajustado. Todas las métricas se calculan en las mismas particiones, cada versión se ajustó únicamente con el entrenamiento de cada ensayo. Los resultados son del híbrido completo con la política seleccionada, salvo la sección de ablación. Esta selección utiliza resultados de evaluación de las fuentes existentes y no equivale a validación independiente en Costa Rica.

## Artefactos

| Modelo | Nombres | Bytes | Umbral diccionario | Umbral respaldo |
| --- | --- | --- | --- | --- |
| Original | 760 | 109.252 | 80 % | 80 % |
| Ampliado | 126.364 | 5.284.122 | 80 % | 80 % |
| Ajustado | 126.364 | 5.041.465 | 80 % | 95 % |

El artefacto ajustado ocupa 4,81 MiB. Los 5.409 nombres con evidencia agregada de ambigüedad quedan vetados, incluidos los 147 previamente aceptados. En total existen 6.728 vetos agregados, regionales o por conflicto. El umbral de 95 % se eligió en una partición interna independiente de prueba. Todas las particiones seleccionaron 95 %. La selección interna del respaldo obtuvo una cobertura macro de 32,98 %, exactitud de 98,75 % y cobertura ambigua de 6,66 %. En el 90 % esta última superaba el límite preestablecido del 10 %. Estos datos no son las métricas del híbrido completo.

## Híbrido completo: métricas globales

| escenario | grupo | Cobertura | Abstención | Exactitud aceptada | Brier | ECE |
| --- | --- | --- | --- | --- | --- | --- |
| canónico | LATAM frecuencia | 47,57 % / 89,10 % / 43,99 % | 52,43 % / 10,90 % / 56,01 % | 96,84 % / 98,97 % / 99,51 % | 0,0490 / 0,0307 / 0,0392 | 5,21 % / 3,94 % / 8,33 % |
| canónico | Macro LATAM | 38,63 % / 80,39 % / 26,51 % | 61,37 % / 19,61 % / 73,49 % | 90,83 % / 94,44 % / 98,65 % | 0,1077 / 0,0821 / 0,0870 | 9,13 % / 3,72 % / 6,45 % |
| canónico | Macro países | 33,31 % / 77,24 % / 24,27 % | 66,69 % / 22,76 % / 75,73 % | 90,19 % / 93,27 % / 98,27 % | 0,1148 / 0,0966 / 0,0982 | 9,06 % / 3,70 % / 5,39 % |
| canónico | Macro zonas | 37,00 % / 79,06 % / 26,14 % | 63,00 % / 20,94 % / 73,86 % | 90,97 % / 93,99 % / 98,61 % | 0,1093 / 0,0874 / 0,0897 | 8,81 % / 3,55 % / 5,65 % |
| canónico | Total frecuencia | 42,94 % / 72,83 % / 23,88 % | 57,06 % / 27,17 % / 76,12 % | 86,97 % / 93,29 % / 99,37 % | 0,1405 / 0,0987 / 0,0878 | 11,20 % / 3,96 % / 6,65 % |
| canónico | Total nombres | 29,10 % / 72,55 % / 24,15 % | 70,90 % / 27,45 % / 75,85 % | 90,92 % / 91,97 % / 98,03 % | 0,1204 / 0,1110 / 0,1049 | 7,60 % / 2,86 % / 2,10 % |
| temporal | LATAM frecuencia | 48,52 % / 90,17 % / 95,42 % | 51,48 % / 9,83 % / 4,58 % | 96,91 % / 100,00 % / 100,00 % | 0,0834 / 0,0252 / 0,0163 | 21,25 % / 14,03 % / 8,94 % |
| temporal | Macro LATAM | 35,48 % / 83,33 % / 84,85 % | 64,52 % / 16,67 % / 15,15 % | 95,24 % / 99,82 % / 99,83 % | 0,1114 / 0,0372 / 0,0359 | 18,42 % / 11,27 % / 8,82 % |
| temporal | Macro países | 35,00 % / 70,00 % / 70,12 % | 65,00 % / 30,00 % / 29,88 % | 93,17 % / 99,08 % / 99,57 % | 0,1164 / 0,0576 / 0,0557 | 12,58 % / 13,85 % / 11,43 % |
| temporal | Macro zonas | 35,19 % / 72,06 % / 71,93 % | 64,81 % / 27,94 % / 28,07 % | 94,44 % / 99,31 % / 99,67 % | 0,1125 / 0,0530 / 0,0527 | 14,93 % / 13,38 % / 11,48 % |
| temporal | Total frecuencia | 33,03 % / 85,28 % / 81,93 % | 66,97 % / 14,72 % / 18,07 % | 93,80 % / 99,03 % / 99,14 % | 0,1125 / 0,0426 / 0,0492 | 17,65 % / 7,20 % / 6,10 % |
| temporal | Total nombres | 34,33 % / 38,31 % / 33,22 % | 65,67 % / 61,69 % / 66,78 % | 92,01 % / 97,77 % / 99,20 % | 0,1159 / 0,1005 / 0,1030 | 4,47 % / 19,70 % / 19,46 % |
| geográfico AR | LATAM frecuencia | 49,59 % / 98,27 % / 97,77 % | 50,41 % / 1,73 % / 2,23 % | 97,61 % / 100,00 % / 100,00 % | 0,0739 / 0,0070 / 0,0093 | 19,69 % / 4,91 % / 5,16 % |
| geográfico AR | Macro LATAM | 37,28 % / 94,08 % / 92,90 % | 62,72 % / 5,92 % / 7,10 % | 95,24 % / 100,00 % / 100,00 % | 0,1091 / 0,0158 / 0,0187 | 17,92 % / 6,53 % / 6,03 % |
| geográfico AR | Macro países | 37,28 % / 94,08 % / 92,90 % | 62,72 % / 5,92 % / 7,10 % | 95,24 % / 100,00 % / 100,00 % | 0,1091 / 0,0158 / 0,0187 | 17,92 % / 6,53 % / 6,03 % |
| geográfico AR | Macro zonas | 37,28 % / 94,08 % / 92,90 % | 62,72 % / 5,92 % / 7,10 % | 95,24 % / 100,00 % / 100,00 % | 0,1091 / 0,0158 / 0,0187 | 17,92 % / 6,53 % / 6,03 % |
| geográfico AR | Total frecuencia | 49,59 % / 98,27 % / 97,77 % | 50,41 % / 1,73 % / 2,23 % | 97,61 % / 100,00 % / 100,00 % | 0,0739 / 0,0070 / 0,0093 | 19,69 % / 4,91 % / 5,16 % |
| geográfico AR | Total nombres | 37,28 % / 94,08 % / 92,90 % | 62,72 % / 5,92 % / 7,10 % | 95,24 % / 100,00 % / 100,00 % | 0,1091 / 0,0158 / 0,0187 | 17,92 % / 6,53 % / 6,03 % |
| geográfico MX | LATAM frecuencia | 30,99 % / 77,38 % / 84,37 % | 69,01 % / 22,62 % / 15,63 % | 92,52 % / 99,12 % / 99,33 % | 0,1187 / 0,0444 / 0,0403 | 20,07 % / 10,99 % / 8,75 % |
| geográfico MX | Macro LATAM | 34,03 % / 43,78 % / 35,34 % | 65,97 % / 56,22 % / 64,66 % | 85,34 % / 93,91 % / 97,21 % | 0,1638 / 0,1207 / 0,1219 | 13,24 % / 15,54 % / 14,62 % |
| geográfico MX | Macro países | 34,03 % / 43,78 % / 35,34 % | 65,97 % / 56,22 % / 64,66 % | 85,34 % / 93,91 % / 97,21 % | 0,1638 / 0,1207 / 0,1219 | 13,24 % / 15,54 % / 14,62 % |
| geográfico MX | Macro zonas | 34,03 % / 43,78 % / 35,34 % | 65,97 % / 56,22 % / 64,66 % | 85,34 % / 93,91 % / 97,21 % | 0,1638 / 0,1207 / 0,1219 | 13,24 % / 15,54 % / 14,62 % |
| geográfico MX | Total frecuencia | 30,99 % / 77,38 % / 84,37 % | 69,01 % / 22,62 % / 15,63 % | 92,52 % / 99,12 % / 99,33 % | 0,1187 / 0,0444 / 0,0403 | 20,07 % / 10,99 % / 8,75 % |
| geográfico MX | Total nombres | 34,03 % / 43,78 % / 35,34 % | 65,97 % / 56,22 % / 64,66 % | 85,34 % / 93,91 % / 97,21 % | 0,1638 / 0,1207 / 0,1219 | 13,24 % / 15,54 % / 14,62 % |
| geográfico PR | LATAM frecuencia | 36,09 % / 85,13 % / 82,72 % | 63,91 % / 14,87 % / 17,28 % | 98,04 % / 99,95 % / 99,98 % | 0,0918 / 0,0320 / 0,0349 | 18,68 % / 8,50 % / 7,03 % |
| geográfico PR | Macro LATAM | 33,22 % / 67,99 % / 57,17 % | 66,78 % / 32,01 % / 42,83 % | 94,15 % / 99,45 % / 99,89 % | 0,1135 / 0,0588 / 0,0645 | 5,97 % / 11,03 % / 10,26 % |
| geográfico PR | Macro países | 33,22 % / 67,99 % / 57,17 % | 66,78 % / 32,01 % / 42,83 % | 94,15 % / 99,45 % / 99,89 % | 0,1135 / 0,0588 / 0,0645 | 5,97 % / 11,03 % / 10,26 % |
| geográfico PR | Macro zonas | 33,22 % / 67,99 % / 57,17 % | 66,78 % / 32,01 % / 42,83 % | 94,15 % / 99,45 % / 99,89 % | 0,1135 / 0,0588 / 0,0645 | 5,97 % / 11,03 % / 10,26 % |
| geográfico PR | Total frecuencia | 36,09 % / 85,13 % / 82,72 % | 63,91 % / 14,87 % / 17,28 % | 98,04 % / 99,95 % / 99,98 % | 0,0918 / 0,0320 / 0,0349 | 18,68 % / 8,50 % / 7,03 % |
| geográfico PR | Total nombres | 33,22 % / 67,99 % / 57,17 % | 66,78 % / 32,01 % / 42,83 % | 94,15 % / 99,45 % / 99,89 % | 0,1135 / 0,0588 / 0,0645 | 5,97 % / 11,03 % / 10,26 % |
| geográfico US | Macro países | 18,30 % / 65,55 % / 23,91 % | 81,70 % / 34,45 % / 76,09 % | 91,53 % / 90,93 % / 96,70 % | 0,1071 / 0,1266 / 0,1324 | 8,51 % / 4,29 % / 3,49 % |
| geográfico US | Macro zonas | 18,30 % / 65,55 % / 23,91 % | 81,70 % / 34,45 % / 76,09 % | 91,53 % / 90,93 % / 96,70 % | 0,1071 / 0,1266 / 0,1324 | 8,51 % / 4,29 % / 3,49 % |
| geográfico US | Total frecuencia | 21,16 % / 78,57 % / 72,14 % | 78,84 % / 21,43 % / 27,86 % | 85,49 % / 97,19 % / 98,50 % | 0,1450 / 0,0623 / 0,0657 | 18,40 % / 7,89 % / 6,87 % |
| geográfico US | Total nombres | 18,30 % / 65,55 % / 23,91 % | 81,70 % / 34,45 % / 76,09 % | 91,53 % / 90,93 % / 96,70 % | 0,1071 / 0,1266 / 0,1324 | 8,51 % / 4,29 % / 3,49 % |
| geográfico UY | LATAM frecuencia | 31,55 % / 85,82 % / 90,21 % | 68,45 % / 14,18 % / 9,79 % | 95,12 % / 99,26 % / 99,37 % | 0,1062 / 0,0305 / 0,0244 | 22,43 % / 9,40 % / 6,93 % |
| geográfico UY | Macro LATAM | 31,91 % / 57,12 % / 33,18 % | 68,09 % / 42,88 % / 66,82 % | 88,55 % / 91,60 % / 95,74 % | 0,1392 / 0,1250 / 0,1254 | 6,48 % / 7,03 % / 6,57 % |
| geográfico UY | Macro países | 31,91 % / 57,12 % / 33,18 % | 68,09 % / 42,88 % / 66,82 % | 88,55 % / 91,60 % / 95,74 % | 0,1392 / 0,1250 / 0,1254 | 6,48 % / 7,03 % / 6,57 % |
| geográfico UY | Macro zonas | 31,91 % / 57,12 % / 33,18 % | 68,09 % / 42,88 % / 66,82 % | 88,55 % / 91,60 % / 95,74 % | 0,1392 / 0,1250 / 0,1254 | 6,48 % / 7,03 % / 6,57 % |
| geográfico UY | Total frecuencia | 31,55 % / 85,82 % / 90,21 % | 68,45 % / 14,18 % / 9,79 % | 95,12 % / 99,26 % / 99,37 % | 0,1062 / 0,0305 / 0,0244 | 22,43 % / 9,40 % / 6,93 % |
| geográfico UY | Total nombres | 31,91 % / 57,12 % / 33,18 % | 68,09 % / 42,88 % / 66,82 % | 88,55 % / 91,60 % / 95,74 % | 0,1392 / 0,1250 / 0,1254 | 6,48 % / 7,03 % / 6,57 % |

Brier y ECE son métricas sobre casos puntuados antes de aplicar el umbral. El denominador puede diferir entre modelos. Macro países agrupa US y PR como un país; macro zonas les da un voto separado y macro LATAM incluye Puerto Rico con México, Uruguay y Argentina. La exactitud por nombre pondera la proporción observada de las clases con igual peso por nombre.

## Por fuente, país, clase y frecuencia

| escenario | grupo | Cobertura | Abstención | Exactitud aceptada | Brier | ECE |
| --- | --- | --- | --- | --- | --- | --- |
| canónico | AR Femenino frecuencia | 28,81 % / 99,97 % / 53,93 % | 71,19 % / 0,03 % / 46,07 % | 99,89 % / 100,00 % / 100,00 % | 0,0108 / 0,0006 / 0,0067 | 6,67 % / 1,57 % / 6,38 % |
| canónico | AR Masculino frecuencia | 40,82 % / 99,91 % / 32,87 % | 59,18 % / 0,09 % / 67,13 % | 100,00 % / 100,00 % / 100,00 % | 0,0157 / 0,0025 / 0,0517 | 10,29 % / 4,13 % / 15,54 % |
| canónico | AR frecuencia | 34,10 % / 99,94 % / 44,65 % | 65,90 % / 0,06 % / 55,35 % | 99,95 % / 100,00 % / 100,00 % | 0,0135 / 0,0014 / 0,0265 | 8,61 % / 2,68 % / 10,40 % |
| canónico | AR nombres | 40,62 % / 90,62 % / 25,00 % | 59,38 % / 9,38 % / 75,00 % | 92,31 % / 96,55 % / 100,00 % | 0,0593 / 0,0592 / 0,0676 | 10,11 % / 5,86 % / 14,07 % |
| canónico | Ambiguos inéditos frecuencia | 38,85 % / 50,76 % / 4,98 % | 61,15 % / 49,24 % / 95,02 % | 58,28 % / 51,93 % / 76,05 % | 0,3369 / 0,3260 / 0,3069 | 32,71 % / 27,18 % / 25,81 % |
| canónico | Ambiguos inéditos nombres | 22,72 % / 48,64 % / 4,79 % | 77,28 % / 51,36 % / 95,21 % | 54,93 % / 55,18 % / 59,59 % | 0,3372 / 0,3255 / 0,3059 | 27,17 % / 25,01 % / 21,21 % |
| canónico | Argentina país nombres | 40,62 % / 90,62 % / 25,00 % | 59,38 % / 9,38 % / 75,00 % | 92,31 % / 96,55 % / 100,00 % | 0,0593 / 0,0592 / 0,0676 | 10,11 % / 5,86 % / 14,07 % |
| canónico | Estados Unidos país nombres | 30,55 % / 73,81 % / 24,70 % | 69,45 % / 26,19 % / 75,30 % | 91,56 % / 92,24 % / 98,48 % | 0,1157 / 0,1081 / 0,1003 | 7,66 % / 2,80 % / 2,45 % |
| canónico | Femenino frecuencia | 48,09 % / 77,40 % / 28,42 % | 51,91 % / 22,60 % / 71,58 % | 81,51 % / 94,03 % / 99,34 % | 0,1663 / 0,0770 / 0,0771 | 25,68 % / 15,91 % / 18,45 % |
| canónico | Femenino nombres | 33,66 % / 78,93 % / 28,36 % | 66,34 % / 21,07 % / 71,64 % | 92,08 % / 94,64 % / 98,81 % | 0,1116 / 0,0794 / 0,0865 | 20,96 % / 15,80 % / 19,41 % |
| canónico | MX Femenino frecuencia | 62,10 % / 81,47 % / 57,57 % | 37,90 % / 18,53 % / 42,43 % | 93,06 % / 98,28 % / 99,88 % | 0,0752 / 0,0499 / 0,0516 | 13,73 % / 10,68 % / 13,12 % |
| canónico | MX Masculino frecuencia | 40,49 % / 84,80 % / 25,47 % | 59,51 % / 15,20 % / 74,53 % | 97,95 % / 98,65 % / 97,67 % | 0,0648 / 0,0422 / 0,0463 | 15,63 % / 11,24 % / 14,77 % |
| canónico | MX frecuencia | 51,26 % / 83,14 % / 41,47 % | 48,74 % / 16,86 % / 58,53 % | 95,00 % / 98,47 % / 99,20 % | 0,0709 / 0,0460 / 0,0489 | 6,45 % / 4,50 % / 7,66 % |
| canónico | MX nombres | 33,27 % / 73,86 % / 23,57 % | 66,73 % / 26,14 % / 76,43 % | 88,41 % / 93,27 % / 98,11 % | 0,1468 / 0,1016 / 0,1041 | 11,37 % / 2,49 % / 3,71 % |
| canónico | Masculino frecuencia | 36,81 % / 67,39 % / 18,48 % | 63,19 % / 32,61 % / 81,52 % | 95,45 % / 92,27 % / 99,41 % | 0,1012 / 0,1245 / 0,1005 | 21,25 % / 23,75 % / 22,44 % |
| canónico | Masculino nombres | 21,62 % / 62,09 % / 17,24 % | 78,38 % / 37,91 % / 82,76 % | 87,96 % / 86,39 % / 95,93 % | 0,1418 / 0,1625 / 0,1350 | 25,00 % / 28,62 % / 26,93 % |
| canónico | Menor frecuencia nombres | 26,66 % / 71,62 % / 23,72 % | 73,34 % / 28,38 % / 76,28 % | 90,48 % / 91,71 % / 97,55 % | 0,1239 / 0,1132 / 0,1083 | 7,87 % / 3,02 % / 2,29 % |
| canónico | México país nombres | 33,27 % / 73,86 % / 23,57 % | 66,73 % / 26,14 % / 76,43 % | 88,41 % / 93,27 % / 98,11 % | 0,1468 / 0,1016 / 0,1041 | 11,37 % / 2,49 % / 3,71 % |
| canónico | PR Femenino frecuencia | 68,71 % / 86,38 % / 54,36 % | 31,29 % / 13,62 % / 45,64 % | 97,28 % / 98,75 % / 100,00 % | 0,0490 / 0,0264 / 0,0297 | 12,55 % / 7,46 % / 10,67 % |
| canónico | PR Masculino frecuencia | 51,58 % / 86,02 % / 23,45 % | 48,42 % / 13,98 % / 76,55 % | 99,70 % / 99,20 % / 100,00 % | 0,0354 / 0,0385 / 0,0426 | 10,81 % / 11,35 % / 15,08 % |
| canónico | PR frecuencia | 58,17 % / 86,16 % / 35,34 % | 41,83 % / 13,84 % / 64,66 % | 98,60 % / 99,02 % / 100,00 % | 0,0417 / 0,0338 / 0,0377 | 6,95 % / 6,51 % / 11,02 % |
| canónico | PR nombres | 51,82 % / 86,41 % / 33,65 % | 48,18 % / 13,59 % / 66,35 % | 94,09 % / 96,90 % / 100,00 % | 0,0875 / 0,0502 / 0,0555 | 7,95 % / 2,88 % / 6,72 % |
| canónico | US Femenino frecuencia | 47,86 % / 76,93 % / 27,20 % | 52,14 % / 23,07 % / 72,80 % | 80,88 % / 93,80 % / 99,29 % | 0,1705 / 0,0789 / 0,0789 | 26,22 % / 16,27 % / 18,79 % |
| canónico | US Masculino frecuencia | 36,66 % / 66,47 % / 18,10 % | 63,34 % / 33,53 % / 81,90 % | 95,30 % / 91,89 % / 99,46 % | 0,1034 / 0,1284 / 0,1028 | 21,57 % / 24,35 % / 22,75 % |
| canónico | US frecuencia | 42,75 % / 72,16 % / 23,05 % | 57,25 % / 27,84 % / 76,95 % | 86,52 % / 93,00 % / 99,35 % | 0,1440 / 0,1015 / 0,0898 | 11,53 % / 4,24 % / 6,70 % |
| canónico | US nombres | 30,48 % / 73,74 % / 24,68 % | 69,52 % / 26,26 % / 75,32 % | 91,56 % / 92,21 % / 98,47 % | 0,1157 / 0,1085 / 0,1006 | 7,52 % / 2,83 % / 2,43 % |
| canónico | UY Femenino frecuencia | 70,16 % / 90,77 % / 69,10 % | 29,84 % / 9,23 % / 30,90 % | 97,74 % / 98,19 % / 99,89 % | 0,0273 / 0,0263 / 0,0280 | 7,22 % / 5,60 % / 8,46 % |
| canónico | UY Masculino frecuencia | 35,20 % / 84,96 % / 25,74 % | 64,80 % / 15,04 % / 74,26 % | 97,57 % / 98,76 % / 97,68 % | 0,0407 / 0,0494 / 0,0443 | 11,26 % / 11,83 % / 14,95 % |
| canónico | UY frecuencia | 55,73 % / 88,37 % / 51,20 % | 44,27 % / 11,63 % / 48,80 % | 97,70 % / 98,42 % / 99,43 % | 0,0307 / 0,0359 / 0,0347 | 4,17 % / 3,99 % / 7,01 % |
| canónico | UY nombres | 28,79 % / 70,67 % / 23,82 % | 71,21 % / 29,33 % / 76,18 % | 88,50 % / 91,03 % / 96,47 % | 0,1374 / 0,1174 / 0,1207 | 7,10 % / 3,67 % / 1,31 % |
| canónico | Uruguay país nombres | 28,79 % / 70,67 % / 23,82 % | 71,21 % / 29,33 % / 76,18 % | 88,50 % / 91,03 % / 96,47 % | 0,1374 / 0,1174 / 0,1207 | 7,10 % / 3,67 % / 1,31 % |
| temporal | AR Femenino frecuencia | 49,91 % / 91,93 % / 97,56 % | 50,09 % / 8,07 % / 2,44 % | 100,00 % / 100,00 % / 100,00 % | 0,0909 / 0,0251 / 0,0086 | 26,02 % / 14,30 % / 7,60 % |
| temporal | AR Masculino frecuencia | 48,58 % / 88,44 % / 94,92 % | 51,42 % / 11,56 % / 5,08 % | 93,53 % / 100,00 % / 100,00 % | 0,0754 / 0,0253 / 0,0209 | 22,53 % / 14,90 % / 10,55 % |
| temporal | AR frecuencia | 49,23 % / 90,15 % / 96,21 % | 50,77 % / 9,85 % / 3,79 % | 96,75 % / 100,00 % / 100,00 % | 0,0831 / 0,0252 / 0,0149 | 21,01 % / 14,48 % / 8,85 % |
| temporal | AR nombres | 36,36 % / 84,55 % / 92,73 % | 63,64 % / 15,45 % / 7,27 % | 97,50 % / 100,00 % / 100,00 % | 0,0999 / 0,0369 / 0,0217 | 20,29 % / 15,01 % / 8,72 % |
| temporal | Ambiguos conocidos frecuencia | 16,35 % / 7,69 % / 6,72 % | 83,65 % / 92,31 % / 93,28 % | 54,27 % / 79,41 % / 79,77 % | 0,2824 / 0,2432 / 0,2440 | 17,47 % / 0,94 % / 0,73 % |
| temporal | Ambiguos conocidos nombres | 22,17 % / 8,54 % / 6,92 % | 77,83 % / 91,46 % / 93,08 % | 53,42 % / 76,03 % / 76,67 % | 0,3267 / 0,2409 / 0,2423 | 24,68 % / 2,27 % / 2,00 % |
| temporal | Ambiguos inéditos frecuencia | 21,35 % / 52,49 % / 7,83 % | 78,65 % / 47,51 % / 92,17 % | 70,00 % / 56,95 % / 34,09 % | 0,2588 / 0,2982 / 0,2900 | 20,87 % / 21,82 % / 20,92 % |
| temporal | Ambiguos inéditos nombres | 15,38 % / 57,69 % / 11,54 % | 84,62 % / 42,31 % / 88,46 % | 61,49 % / 48,33 % / 36,27 % | 0,2999 / 0,3466 / 0,3349 | 25,43 % / 26,64 % / 26,13 % |
| temporal | Argentina país nombres | 36,36 % / 84,55 % / 92,73 % | 63,64 % / 15,45 % / 7,27 % | 97,50 % / 100,00 % / 100,00 % | 0,0999 / 0,0369 / 0,0217 | 20,29 % / 15,01 % / 8,72 % |
| temporal | Estados Unidos país nombres | 34,35 % / 38,25 % / 33,16 % | 65,65 % / 61,75 % / 66,84 % | 92,03 % / 97,77 % / 99,20 % | 0,1158 / 0,1005 / 0,1031 | 4,45 % / 19,72 % / 19,48 % |
| temporal | Femenino frecuencia | 32,89 % / 85,44 % / 82,64 % | 67,11 % / 14,56 % / 17,36 % | 92,06 % / 98,70 % / 98,76 % | 0,1308 / 0,0436 / 0,0487 | 29,40 % / 13,25 % / 13,40 % |
| temporal | Femenino nombres | 41,50 % / 40,78 % / 35,93 % | 58,50 % / 59,22 % / 64,07 % | 93,12 % / 98,86 % / 99,41 % | 0,1067 / 0,0906 / 0,0943 | 20,79 % / 25,51 % / 26,23 % |
| temporal | MX Femenino frecuencia | 33,32 % / 92,60 % / 92,96 % | 66,68 % / 7,40 % / 7,04 % | 92,36 % / 99,70 % / 99,70 % | 0,1382 / 0,0258 / 0,0224 | 31,05 % / 10,52 % / 8,75 % |
| temporal | MX Masculino frecuencia | 38,95 % / 90,50 % / 85,08 % | 61,05 % / 9,50 % / 14,92 % | 98,98 % / 99,65 % / 99,58 % | 0,0743 / 0,0322 / 0,0430 | 23,80 % / 12,21 % / 12,42 % |
| temporal | MX frecuencia | 36,14 % / 91,55 % / 89,01 % | 63,86 % / 8,45 % / 10,99 % | 95,94 % / 99,67 % / 99,64 % | 0,1052 / 0,0290 / 0,0327 | 19,91 % / 7,78 % / 6,86 % |
| temporal | MX nombres | 34,27 % / 87,22 % / 84,47 % | 65,73 % / 12,78 % / 15,53 % | 89,99 % / 99,47 % / 99,50 % | 0,1336 / 0,0356 / 0,0423 | 13,01 % / 6,82 % / 6,09 % |
| temporal | Masculino frecuencia | 33,17 % / 85,13 % / 81,26 % | 66,83 % / 14,87 % / 18,74 % | 95,43 % / 99,34 % / 99,49 % | 0,0944 / 0,0417 / 0,0497 | 25,71 % / 13,58 % / 14,08 % |
| temporal | Masculino nombres | 25,36 % / 35,21 % / 29,84 % | 74,64 % / 64,79 % / 70,16 % | 89,74 % / 96,19 % / 98,87 % | 0,1330 / 0,1128 / 0,1139 | 25,56 % / 28,97 % / 29,39 % |
| temporal | Menor frecuencia nombres | 33,90 % / 27,21 % / 21,61 % | 66,10 % / 72,79 % / 78,39 % | 92,31 % / 96,94 % / 99,37 % | 0,1123 / 0,1134 / 0,1149 | 4,60 % / 23,10 % / 22,98 % |
| temporal | México país nombres | 34,27 % / 87,22 % / 84,47 % | 65,73 % / 12,78 % / 15,53 % | 89,99 % / 99,47 % / 99,50 % | 0,1336 / 0,0356 / 0,0423 | 13,01 % / 6,82 % / 6,09 % |
| temporal | PR Femenino frecuencia | 30,06 % / 91,29 % / 90,90 % | 69,94 % / 8,71 % / 9,10 % | 99,58 % / 99,96 % / 99,96 % | 0,1172 / 0,0175 / 0,0159 | 30,63 % / 10,48 % / 8,90 % |
| temporal | PR Masculino frecuencia | 49,63 % / 89,46 % / 82,58 % | 50,37 % / 10,54 % / 17,42 % | 99,66 % / 100,00 % / 100,00 % | 0,0569 / 0,0286 / 0,0439 | 21,14 % / 12,56 % / 13,37 % |
| temporal | PR frecuencia | 41,18 % / 90,25 % / 86,18 % | 58,82 % / 9,75 % / 13,82 % | 99,64 % / 99,98 % / 99,98 % | 0,0832 / 0,0238 / 0,0318 | 24,22 % / 11,01 % / 10,43 % |
| temporal | PR nombres | 35,79 % / 78,22 % / 77,35 % | 64,21 % / 21,78 % / 22,65 % | 98,25 % / 100,00 % / 100,00 % | 0,1008 / 0,0391 / 0,0435 | 21,96 % / 11,99 % / 11,65 % |
| temporal | US Femenino frecuencia | 32,16 % / 85,14 % / 81,96 % | 67,84 % / 14,86 % / 18,04 % | 91,50 % / 98,64 % / 98,70 % | 0,1328 / 0,0445 / 0,0506 | 29,56 % / 13,21 % / 13,66 % |
| temporal | US Masculino frecuencia | 32,45 % / 84,97 % / 80,67 % | 67,55 % / 15,03 % / 19,33 % | 95,52 % / 99,31 % / 99,47 % | 0,0956 / 0,0424 / 0,0510 | 25,89 % / 13,53 % / 14,23 % |
| temporal | US frecuencia | 32,31 % / 85,06 % / 81,29 % | 67,69 % / 14,94 % / 18,71 % | 93,58 % / 98,98 % / 99,09 % | 0,1141 / 0,0434 / 0,0508 | 17,48 % / 6,88 % / 5,96 % |
| temporal | US nombres | 34,33 % / 38,26 % / 33,17 % | 65,67 % / 61,74 % / 66,83 % | 92,03 % / 97,77 % / 99,20 % | 0,1158 / 0,1005 / 0,1030 | 4,46 % / 19,71 % / 19,48 % |
| geográfico AR | AR Femenino frecuencia | 48,66 % / 96,97 % / 96,98 % | 51,34 % / 3,03 % / 3,02 % | 99,05 % / 100,00 % / 100,00 % | 0,0938 / 0,0097 / 0,0106 | 25,88 % / 5,54 % / 5,83 % |
| geográfico AR | AR Masculino frecuencia | 50,42 % / 99,44 % / 98,50 % | 49,58 % / 0,56 % / 1,50 % | 96,35 % / 100,00 % / 100,00 % | 0,0554 / 0,0046 / 0,0082 | 19,28 % / 4,87 % / 6,02 % |
| geográfico AR | AR frecuencia | 49,59 % / 98,27 % / 97,77 % | 50,41 % / 1,73 % / 2,23 % | 97,61 % / 100,00 % / 100,00 % | 0,0739 / 0,0070 / 0,0093 | 19,69 % / 4,91 % / 5,16 % |
| geográfico AR | AR nombres | 37,28 % / 94,08 % / 92,90 % | 62,72 % / 5,92 % / 7,10 % | 95,24 % / 100,00 % / 100,00 % | 0,1091 / 0,0158 / 0,0187 | 17,92 % / 6,53 % / 6,03 % |
| geográfico AR | Argentina país nombres | 37,28 % / 94,08 % / 92,90 % | 62,72 % / 5,92 % / 7,10 % | 95,24 % / 100,00 % / 100,00 % | 0,1091 / 0,0158 / 0,0187 | 17,92 % / 6,53 % / 6,03 % |
| geográfico AR | Femenino frecuencia | 48,66 % / 96,97 % / 96,98 % | 51,34 % / 3,03 % / 3,02 % | 99,05 % / 100,00 % / 100,00 % | 0,0938 / 0,0097 / 0,0106 | 25,88 % / 5,54 % / 5,83 % |
| geográfico AR | Femenino nombres | 32,18 % / 94,25 % / 95,40 % | 67,82 % / 5,75 % / 4,60 % | 92,86 % / 100,00 % / 100,00 % | 0,1493 / 0,0162 / 0,0159 | 32,73 % / 7,72 % / 7,73 % |
| geográfico AR | Masculino frecuencia | 50,42 % / 99,44 % / 98,50 % | 49,58 % / 0,56 % / 1,50 % | 96,35 % / 100,00 % / 100,00 % | 0,0554 / 0,0046 / 0,0082 | 19,28 % / 4,87 % / 6,02 % |
| geográfico AR | Masculino nombres | 42,68 % / 93,90 % / 90,24 % | 57,32 % / 6,10 % / 9,76 % | 97,14 % / 100,00 % / 100,00 % | 0,0689 / 0,0154 / 0,0216 | 22,03 % / 7,71 % / 9,10 % |
| geográfico AR | Menor frecuencia nombres | 43,75 % / 93,75 % / 93,75 % | 56,25 % / 6,25 % / 6,25 % | 85,71 % / 100,00 % / 100,00 % | 0,1438 / 0,0199 / 0,0199 | 28,12 % / 8,67 % / 8,64 % |
| geográfico MX | Ambiguos conocidos frecuencia | 17,81 % / 12,39 % / 8,12 % | 82,19 % / 87,61 % / 91,88 % | 54,43 % / 57,99 % / 61,46 % | 0,3061 / 0,2557 / 0,2509 | 25,01 % / 6,80 % / 5,13 % |
| geográfico MX | Ambiguos conocidos nombres | 32,17 % / 19,85 % / 14,86 % | 67,83 % / 80,15 % / 85,14 % | 56,46 % / 63,13 % / 63,60 % | 0,3215 / 0,2541 / 0,2522 | 25,07 % / 9,49 % / 7,09 % |
| geográfico MX | Ambiguos inéditos frecuencia | 12,55 % / 39,65 % / 4,34 % | 87,45 % / 60,35 % / 95,66 % | 54,36 % / 50,56 % / 50,45 % | 0,3283 / 0,3322 / 0,3129 | 26,09 % / 24,89 % / 22,49 % |
| geográfico MX | Ambiguos inéditos nombres | 15,37 % / 42,93 % / 5,37 % | 84,63 % / 57,07 % / 94,63 % | 54,75 % / 56,28 % / 57,48 % | 0,3236 / 0,3121 / 0,3002 | 25,18 % / 22,65 % / 20,57 % |
| geográfico MX | Femenino frecuencia | 29,16 % / 78,07 % / 83,89 % | 70,84 % / 21,93 % / 16,11 % | 85,27 % / 98,64 % / 98,99 % | 0,1635 / 0,0467 / 0,0422 | 33,96 % / 16,02 % / 14,23 % |
| geográfico MX | Femenino nombres | 36,03 % / 44,00 % / 35,02 % | 63,97 % / 56,00 % / 64,98 % | 81,35 % / 93,79 % / 97,19 % | 0,1927 / 0,1224 / 0,1254 | 31,75 % / 28,41 % / 29,16 % |
| geográfico MX | MX Femenino frecuencia | 29,16 % / 78,07 % / 83,89 % | 70,84 % / 21,93 % / 16,11 % | 85,27 % / 98,64 % / 98,99 % | 0,1635 / 0,0467 / 0,0422 | 33,96 % / 16,02 % / 14,23 % |
| geográfico MX | MX Masculino frecuencia | 32,72 % / 76,72 % / 84,82 % | 67,28 % / 23,28 % / 15,18 % | 98,63 % / 99,59 % / 99,64 % | 0,0797 / 0,0423 / 0,0385 | 25,02 % / 15,55 % / 13,51 % |
| geográfico MX | MX frecuencia | 30,99 % / 77,38 % / 84,37 % | 69,01 % / 22,62 % / 15,63 % | 92,52 % / 99,12 % / 99,33 % | 0,1187 / 0,0444 / 0,0403 | 20,07 % / 10,99 % / 8,75 % |
| geográfico MX | MX nombres | 34,03 % / 43,78 % / 35,34 % | 65,97 % / 56,22 % / 64,66 % | 85,34 % / 93,91 % / 97,21 % | 0,1638 / 0,1207 / 0,1219 | 13,24 % / 15,54 % / 14,62 % |
| geográfico MX | Masculino frecuencia | 32,72 % / 76,72 % / 84,82 % | 67,28 % / 23,28 % / 15,18 % | 98,63 % / 99,59 % / 99,64 % | 0,0797 / 0,0423 / 0,0385 | 25,02 % / 15,55 % / 13,51 % |
| geográfico MX | Masculino nombres | 30,69 % / 43,41 % / 35,88 % | 69,31 % / 56,59 % / 64,12 % | 93,20 % / 94,11 % / 97,25 % | 0,1067 / 0,1178 / 0,1160 | 23,30 % / 27,98 % / 28,02 % |
| geográfico MX | Menor frecuencia nombres | 33,85 % / 37,92 % / 26,08 % | 66,15 % / 62,08 % / 73,92 % | 84,80 % / 91,67 % / 95,83 % | 0,1679 / 0,1382 / 0,1392 | 13,79 % / 16,22 % / 15,60 % |
| geográfico MX | México país nombres | 34,03 % / 43,78 % / 35,34 % | 65,97 % / 56,22 % / 64,66 % | 85,34 % / 93,91 % / 97,21 % | 0,1638 / 0,1207 / 0,1219 | 13,24 % / 15,54 % / 14,62 % |
| geográfico PR | Ambiguos conocidos frecuencia | 30,48 % / 21,60 % / 0,00 % | 69,52 % / 78,40 % / 100,00 % | 71,12 % / 58,49 % / — | 0,2824 / 0,2662 / 0,2500 | 22,99 % / 11,44 % / 6,72 % |
| geográfico PR | Ambiguos conocidos nombres | 36,36 % / 18,18 % / 0,00 % | 63,64 % / 81,82 % / 100,00 % | 65,38 % / 52,25 % / — | 0,2871 / 0,2744 / 0,2500 | 21,62 % / 15,58 % / 7,27 % |
| geográfico PR | Ambiguos inéditos frecuencia | 0,00 % / 0,00 % / 0,00 % | 100,00 % / 100,00 % / 100,00 % | — / — / — | 0,3419 / 0,4861 / 0,2832 | 43,20 % / 57,51 % / 35,76 % |
| geográfico PR | Ambiguos inéditos nombres | 0,00 % / 0,00 % / 0,00 % | 100,00 % / 100,00 % / 100,00 % | — / — / — | 0,3419 / 0,4861 / 0,2832 | 43,20 % / 57,51 % / 35,76 % |
| geográfico PR | Estados Unidos país nombres | 33,22 % / 67,99 % / 57,17 % | 66,78 % / 32,01 % / 42,83 % | 94,15 % / 99,45 % / 99,89 % | 0,1135 / 0,0588 / 0,0645 | 5,97 % / 11,03 % / 10,26 % |
| geográfico PR | Femenino frecuencia | 32,37 % / 87,39 % / 84,64 % | 67,63 % / 12,61 % / 15,36 % | 96,21 % / 99,91 % / 99,97 % | 0,1198 / 0,0229 / 0,0236 | 28,03 % / 8,91 % / 7,76 % |
| geográfico PR | Femenino nombres | 34,29 % / 68,16 % / 56,13 % | 65,71 % / 31,84 % / 43,87 % | 93,62 % / 99,54 % / 99,91 % | 0,1181 / 0,0568 / 0,0583 | 23,82 % / 16,20 % / 16,73 % |
| geográfico PR | Masculino frecuencia | 38,46 % / 83,69 % / 81,50 % | 61,54 % / 16,31 % / 18,50 % | 99,02 % / 99,97 % / 99,99 % | 0,0741 / 0,0378 / 0,0422 | 23,12 % / 11,38 % / 10,77 % |
| geográfico PR | Masculino nombres | 31,63 % / 67,75 % / 58,71 % | 68,37 % / 32,25 % / 41,29 % | 95,01 % / 99,31 % / 99,87 % | 0,1066 / 0,0618 / 0,0736 | 24,37 % / 17,29 % / 19,18 % |
| geográfico PR | Menor frecuencia nombres | 32,89 % / 63,55 % / 49,76 % | 67,11 % / 36,45 % / 50,24 % | 93,60 % / 99,22 % / 99,83 % | 0,1175 / 0,0682 / 0,0738 | 6,65 % / 12,21 % / 12,02 % |
| geográfico PR | PR Femenino frecuencia | 32,37 % / 87,39 % / 84,64 % | 67,63 % / 12,61 % / 15,36 % | 96,21 % / 99,91 % / 99,97 % | 0,1198 / 0,0229 / 0,0236 | 28,03 % / 8,91 % / 7,76 % |
| geográfico PR | PR Masculino frecuencia | 38,46 % / 83,69 % / 81,50 % | 61,54 % / 16,31 % / 18,50 % | 99,02 % / 99,97 % / 99,99 % | 0,0741 / 0,0378 / 0,0422 | 23,12 % / 11,38 % / 10,77 % |
| geográfico PR | PR frecuencia | 36,09 % / 85,13 % / 82,72 % | 63,91 % / 14,87 % / 17,28 % | 98,04 % / 99,95 % / 99,98 % | 0,0918 / 0,0320 / 0,0349 | 18,68 % / 8,50 % / 7,03 % |
| geográfico PR | PR nombres | 33,22 % / 67,99 % / 57,17 % | 66,78 % / 32,01 % / 42,83 % | 94,15 % / 99,45 % / 99,89 % | 0,1135 / 0,0588 / 0,0645 | 5,97 % / 11,03 % / 10,26 % |
| geográfico US | Ambiguos conocidos frecuencia | 17,37 % / 34,78 % / 33,38 % | 82,63 % / 65,22 % / 66,62 % | 55,61 % / 64,32 % / 64,64 % | 0,3425 / 0,2587 / 0,2654 | 31,32 % / 13,19 % / 12,38 % |
| geográfico US | Ambiguos conocidos nombres | 22,40 % / 16,10 % / 15,99 % | 77,60 % / 83,90 % / 84,01 % | 53,82 % / 61,51 % / 61,11 % | 0,3515 / 0,2606 / 0,2618 | 29,67 % / 8,24 % / 6,78 % |
| geográfico US | Ambiguos inéditos frecuencia | 10,11 % / 52,72 % / 4,30 % | 89,89 % / 47,28 % / 95,70 % | 55,55 % / 54,58 % / 53,72 % | 0,3240 / 0,3262 / 0,3094 | 25,92 % / 25,26 % / 22,33 % |
| geográfico US | Ambiguos inéditos nombres | 10,56 % / 52,19 % / 7,73 % | 89,44 % / 47,81 % / 92,27 % | 55,50 % / 52,89 % / 54,19 % | 0,3401 / 0,3420 / 0,3239 | 27,87 % / 27,45 % / 24,24 % |
| geográfico US | Estados Unidos país nombres | 18,30 % / 65,55 % / 23,91 % | 81,70 % / 34,45 % / 76,09 % | 91,53 % / 90,93 % / 96,70 % | 0,1071 / 0,1266 / 0,1324 | 8,51 % / 4,29 % / 3,49 % |
| geográfico US | Femenino frecuencia | 21,88 % / 79,66 % / 72,16 % | 78,12 % / 20,34 % / 27,84 % | 74,67 % / 97,11 % / 98,23 % | 0,2197 / 0,0614 / 0,0667 | 36,77 % / 16,06 % / 16,96 % |
| geográfico US | Femenino nombres | 21,51 % / 72,00 % / 28,46 % | 78,49 % / 28,00 % / 71,54 % | 91,12 % / 94,50 % / 98,04 % | 0,1074 / 0,0928 / 0,1067 | 19,43 % / 18,78 % / 23,20 % |
| geográfico US | Masculino frecuencia | 20,45 % / 77,50 % / 72,12 % | 79,55 % / 22,50 % / 27,88 % | 96,80 % / 97,27 % / 98,77 % | 0,0798 / 0,0631 / 0,0648 | 23,72 % / 17,33 % / 17,40 % |
| geográfico US | Masculino nombres | 12,94 % / 54,81 % / 16,32 % | 87,06 % / 45,19 % / 83,68 % | 92,65 % / 83,10 % / 92,82 % | 0,1062 / 0,1838 / 0,1759 | 20,45 % / 32,15 % / 32,90 % |
| geográfico US | Menor frecuencia nombres | 17,04 % / 66,72 % / 22,06 % | 82,96 % / 33,28 % / 77,94 % | 92,04 % / 90,67 % / 96,55 % | 0,1023 / 0,1273 / 0,1337 | 8,31 % / 4,32 % / 3,07 % |
| geográfico US | US Femenino frecuencia | 21,88 % / 79,66 % / 72,16 % | 78,12 % / 20,34 % / 27,84 % | 74,67 % / 97,11 % / 98,23 % | 0,2197 / 0,0614 / 0,0667 | 36,77 % / 16,06 % / 16,96 % |
| geográfico US | US Masculino frecuencia | 20,45 % / 77,50 % / 72,12 % | 79,55 % / 22,50 % / 27,88 % | 96,80 % / 97,27 % / 98,77 % | 0,0798 / 0,0631 / 0,0648 | 23,72 % / 17,33 % / 17,40 % |
| geográfico US | US frecuencia | 21,16 % / 78,57 % / 72,14 % | 78,84 % / 21,43 % / 27,86 % | 85,49 % / 97,19 % / 98,50 % | 0,1450 / 0,0623 / 0,0657 | 18,40 % / 7,89 % / 6,87 % |
| geográfico US | US nombres | 18,30 % / 65,55 % / 23,91 % | 81,70 % / 34,45 % / 76,09 % | 91,53 % / 90,93 % / 96,70 % | 0,1071 / 0,1266 / 0,1324 | 8,51 % / 4,29 % / 3,49 % |
| geográfico UY | Ambiguos conocidos frecuencia | 43,65 % / 37,52 % / 32,06 % | 56,35 % / 62,48 % / 67,94 % | 53,10 % / 66,91 % / 67,13 % | 0,3448 / 0,2595 / 0,2580 | 29,23 % / 10,48 % / 9,79 % |
| geográfico UY | Ambiguos conocidos nombres | 34,64 % / 33,58 % / 30,42 % | 65,36 % / 66,42 % / 69,58 % | 54,78 % / 61,71 % / 62,23 % | 0,3311 / 0,2732 / 0,2695 | 26,38 % / 12,47 % / 10,61 % |
| geográfico UY | Ambiguos inéditos frecuencia | 20,84 % / 58,26 % / 17,77 % | 79,16 % / 41,74 % / 82,23 % | 60,54 % / 61,96 % / 73,33 % | 0,2936 / 0,2972 / 0,2886 | 21,42 % / 22,82 % / 20,50 % |
| geográfico UY | Ambiguos inéditos nombres | 23,05 % / 54,21 % / 15,26 % | 76,95 % / 45,79 % / 84,74 % | 57,58 % / 58,60 % / 63,53 % | 0,3167 / 0,3194 / 0,3064 | 24,11 % / 24,78 % / 21,97 % |
| geográfico UY | Femenino frecuencia | 32,56 % / 85,34 % / 90,35 % | 67,44 % / 14,66 % / 9,65 % | 92,79 % / 99,40 % / 99,54 % | 0,1327 / 0,0260 / 0,0190 | 29,63 % / 11,40 % / 8,76 % |
| geográfico UY | Femenino nombres | 36,51 % / 57,54 % / 36,67 % | 63,49 % / 42,46 % / 63,33 % | 88,66 % / 93,67 % / 97,39 % | 0,1384 / 0,1087 / 0,1113 | 23,75 % / 22,51 % / 24,16 % |
| geográfico UY | Masculino frecuencia | 30,60 % / 86,27 % / 90,08 % | 69,40 % / 13,73 % / 9,92 % | 97,48 % / 99,13 % / 99,21 % | 0,0812 / 0,0347 / 0,0295 | 25,13 % / 12,41 % / 10,19 % |
| geográfico UY | Masculino nombres | 25,44 % / 56,52 % / 28,26 % | 74,56 % / 43,48 % / 71,74 % | 88,32 % / 88,63 % / 92,73 % | 0,1405 / 0,1468 / 0,1442 | 26,15 % / 27,90 % / 28,75 % |
| geográfico UY | Menor frecuencia nombres | 31,67 % / 56,32 % / 31,36 % | 68,33 % / 43,68 % / 68,64 % | 88,46 % / 91,24 % / 95,43 % | 0,1399 / 0,1281 / 0,1286 | 6,53 % / 7,27 % / 6,72 % |
| geográfico UY | UY Femenino frecuencia | 32,56 % / 85,34 % / 90,35 % | 67,44 % / 14,66 % / 9,65 % | 92,79 % / 99,40 % / 99,54 % | 0,1327 / 0,0260 / 0,0190 | 29,63 % / 11,40 % / 8,76 % |
| geográfico UY | UY Masculino frecuencia | 30,60 % / 86,27 % / 90,08 % | 69,40 % / 13,73 % / 9,92 % | 97,48 % / 99,13 % / 99,21 % | 0,0812 / 0,0347 / 0,0295 | 25,13 % / 12,41 % / 10,19 % |
| geográfico UY | UY frecuencia | 31,55 % / 85,82 % / 90,21 % | 68,45 % / 14,18 % / 9,79 % | 95,12 % / 99,26 % / 99,37 % | 0,1062 / 0,0305 / 0,0244 | 22,43 % / 9,40 % / 6,93 % |
| geográfico UY | UY nombres | 31,91 % / 57,12 % / 33,18 % | 68,09 % / 42,88 % / 66,82 % | 88,55 % / 91,60 % / 95,74 % | 0,1392 / 0,1250 / 0,1254 | 6,48 % / 7,03 % / 6,57 % |
| geográfico UY | Uruguay país nombres | 31,91 % / 57,12 % / 33,18 % | 68,09 % / 42,88 % / 66,82 % | 88,55 % / 91,60 % / 95,74 % | 0,1392 / 0,1250 / 0,1254 | 6,48 % / 7,03 % / 6,57 % |

## Ablación: respaldo ajustado 80 % uniforme frente a umbral seleccionado

| Escenario | Grupo | Cobertura 80 → 95 | Exactitud 80 → 95 |
| --- | --- | --- | --- |
| canónico | Total frecuencia | 66,43 % → 23,88 % | 94,72 % → 99,37 % |
| canónico | Total nombres | 66,61 % → 24,15 % | 93,94 % → 98,03 % |
| canónico | Macro LATAM | 71,20 % → 26,51 % | 95,94 % → 98,65 % |
| canónico | Ambiguos inéditos frecuencia | 52,02 % → 4,98 % | 63,25 % → 76,05 % |
| canónico | Ambiguos inéditos nombres | 37,84 % → 4,79 % | 55,87 % → 59,59 % |
| temporal | Total frecuencia | 82,06 % → 81,93 % | 99,12 % → 99,14 % |
| temporal | Total nombres | 36,62 % → 33,22 % | 98,34 % → 99,20 % |
| temporal | Macro LATAM | 84,93 % → 84,85 % | 99,83 % → 99,83 % |
| temporal | Ambiguos inéditos frecuencia | 52,14 % → 7,83 % | 58,70 % → 34,09 % |
| temporal | Ambiguos inéditos nombres | 53,85 % → 11,54 % | 50,00 % → 36,27 % |
| geográfico AR | Total frecuencia | 97,77 % → 97,77 % | 100,00 % → 100,00 % |
| geográfico AR | Total nombres | 92,90 % → 92,90 % | 100,00 % → 100,00 % |
| geográfico AR | Macro LATAM | 92,90 % → 92,90 % | 100,00 % → 100,00 % |
| geográfico MX | Total frecuencia | 84,74 % → 84,37 % | 99,27 % → 99,33 % |
| geográfico MX | Total nombres | 42,50 % → 35,34 % | 95,27 % → 97,21 % |
| geográfico MX | Macro LATAM | 42,50 % → 35,34 % | 95,27 % → 97,21 % |
| geográfico MX | Ambiguos inéditos frecuencia | 29,01 % → 4,34 % | 55,46 % → 50,45 % |
| geográfico MX | Ambiguos inéditos nombres | 33,41 % → 5,37 % | 56,74 % → 57,48 % |
| geográfico PR | Total frecuencia | 83,36 % → 82,72 % | 99,97 % → 99,98 % |
| geográfico PR | Total nombres | 64,60 % → 57,17 % | 99,76 % → 99,89 % |
| geográfico PR | Macro LATAM | 64,60 % → 57,17 % | 99,76 % → 99,89 % |
| geográfico PR | Ambiguos inéditos frecuencia | 0,00 % → 0,00 % | — → — |
| geográfico PR | Ambiguos inéditos nombres | 0,00 % → 0,00 % | — → — |
| geográfico US | Total frecuencia | 77,24 % → 72,14 % | 97,52 % → 98,50 % |
| geográfico US | Total nombres | 56,71 % → 23,91 % | 91,60 % → 96,70 % |
| geográfico US | Ambiguos inéditos frecuencia | 37,00 % → 4,30 % | 54,45 % → 53,72 % |
| geográfico US | Ambiguos inéditos nombres | 40,44 % → 7,73 % | 52,79 % → 54,19 % |
| geográfico UY | Total frecuencia | 90,94 % → 90,21 % | 99,27 % → 99,37 % |
| geográfico UY | Total nombres | 53,76 % → 33,18 % | 92,31 % → 95,74 % |
| geográfico UY | Macro LATAM | 53,76 % → 33,18 % | 92,31 % → 95,74 % |
| geográfico UY | Ambiguos inéditos frecuencia | 48,71 % → 17,77 % | 62,09 % → 73,33 % |
| geográfico UY | Ambiguos inéditos nombres | 46,73 % → 15,26 % | 57,88 % → 63,53 % |

## Interpretación y límites

- Canónico: exactitud aceptada por frecuencia 86,97 % / 93,29 % / 99,37 %, a costa de cobertura 42,94 % / 72,83 % / 23,88 %. Por nombre, la exactitud ajustada es 98,03 % y cobertura 24,15 %. Es la prueba más exigente para el respaldo porque todos los nombres están excluidos del diccionario.

- Temporal: 81,93 % de cobertura y 99,14 % de exactitud aceptada para el ajustado, frente a 85,28 % y 99,03 % del ampliado. Macro LATAM por nombre mejora de 83,33 % a 84,85 % de cobertura y de 99,82 % a 99,83 % de exactitud. La cobertura LATAM por frecuencia aumenta de 90,17 % a 95,42 %, con exactitud observada de 100 %. Uruguay no tiene cohortes posteriores a 2012 en este recurso.

- Canónico, ambigüedad inédita: cobertura por frecuencia baja de 50,76 % a 4,98 % y exactitud aceptada sube de 51,93 % a 76,05 %. Por nombre, la cobertura baja a 4,79 % y la exactitud es 59,59 %. El modelo todavía produce errores relevantes al aceptar nombres ambiguos que desconoce.

- Temporal, ambigüedad inédita: el ajustado acepta 7,83 % de observaciones y acierta 34,09 % de las aceptadas (11,54 % de cobertura por nombre, 36,27 % de exactitud). Es una regresión de exactitud condicional frente al ampliado, aunque disminuye mucho la proporción de errores respecto del total. La categoría ambigua conocida de los ensayos usa evidencia de la prueba para identificar nombres ambiguos que aparecen en el corpus de entrenamiento; no implica que su ambigüedad ya fuera observable durante el entrenamiento. El veto de cero aceptados del diccionario final sí se refiere a evidencia disponible en el corpus de ajuste.

- Calibración: el Brier canónico por frecuencia mejora de 0,0987 a 0,0878 respecto al ampliado, pero ECE empeora de 3,96 % a 6,65 %. Por nombre, ambos mejoran (Brier 0,1110 → 0,1049, ECE 2,86 % → 2,10 %). El Brier temporal por frecuencia empeora de 0,0426 a 0,0492, mientras ECE mejora de 7,20 % a 6,10 %. Las probabilidades no son garantías individuales.

- Ponderación: MX 32,79 %, UY 14,31 %, AR 5,68 %, PR 35,41 %, US 11,80 % de la masa de ajuste. US mantiene un peso elevado en las métricas por frecuencia por su tamaño de corpus. El recurso argentino es un ranking truncado y sus métricas cercanas a 100 % son optimistas para el conjunto de nombres de una población.

- Selección: la exactitud entre aceptados y la abstención responsable son prioridades superiores a maximizar cobertura. Se recomienda el ajustado y conservar los otros dos como referencia. No existe validación específica costarricense. La variable Sexo estimado describe asociación estadística convencional del nombre, nunca identidad de género ni sexo real.

## Integración

El resumen de entrenamiento confirma comparación con los libros de Sprint 1 y 121.939 registros procesados. Mayores 40,79 s y menores 88,08 s. Los picos RSS muestreados fueron 860,27 MiB y 890,34 MiB, con memoria inicial de 768,33 MiB y 823,33 MiB respectivamente, pues la prueba se realizó en el mismo intérprete que entrenó. Estas cifras no son picos de una ejecución fresca.

El modelo activo se conserva hasta la confirmación de promoción. La evaluación y esta revisión no realizaron reentrenamientos ni modificaciones de hiperparámetros.


### Cotejo independiente de los archivos ENU

Se comparó byte por byte el contenido de sheetData de Clientes eliminando exclusivamente la columna Q del archivo enriquecido. Coincidieron valores, tipos, estilos y orden de las 16 columnas originales en los 121.939 registros. Los XML completos de Modalidades y Control de calidad coincidieron byte por byte. El encabezado Q es Sexo estimado y sus valores pertenecen al dominio permitido.

| Formato | Registros | Masculino | Femenino | Indefinido |
|---|---:|---:|---:|---:|
| Mayores | 42.237 | 14.849 | 14.762 | 12.626 |
| Menores | 79.702 | 28.047 | 27.774 | 23.881 |
| Total | 121.939 | 42.896 | 42.536 | 36.507 |

La cobertura de integración sobre nombres sintéticos es 70,06 %. No mide exactitud poblacional. Se verificó el SHA-256 del modelo operativo original (50469d9969c1ee8bfc71d3d01cf7a4301035c54958b07ee564090641b5ab4a1c), del ampliado (cee5e435206424aff040a86a1575605d59fa7edb1dc673d40bca9b9e05812311) y del ajustado (8c5f2dee26e6b836562e1295853a8216e5aefd3304f64430e0cb9fb4bd75fbbc). La primera comprobación independiente fue interrumpida por la revisión automática al detectar telemetría de Visual Studio; se completó el cotejo mediante biblioteca estándar Python con bloqueo de conexiones y subprocesos.

Cierre del Sprint 2.1: evaluación, integración y recomendación de selección completadas. Promoción del artefacto ajustado pendiente de confirmación.

## Activación aprobada · 2 de diciembre de 2026

El usuario aprobó la promoción del artefacto ajustado. La configuración activa y la trazabilidad constan en [Cierre-sprint-2-1.md](Cierre-sprint-2-1.md).
