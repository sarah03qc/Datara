# Datara · Cierre definitivo Sprint 2.1

Estado: **cerrado, modelo ajustado activo**, aprobado por el usuario el 2 de diciembre de 2026 (Costa Rica).

## Configuración operativa

- `asociaciones.json`: JSON aprobado de 5.041.465 bytes, 126.364 nombres canónicos.
- Diccionario (80 %) y respaldo de n-gramas (95 %). Los 6.728 vetos por ambigüedad o conflicto tienen prioridad; cero de los 5.409 nombres con ambigüedad agregada conocida son aceptados.
- La opción `--sexo-estimado` habilita la clasificación exclusivamente en la columna Q de Clientes, con los valores Masculino, Femenino e Indefinido. La ejecución ordinaria conserva el esquema de 16 columnas.
- El modelo funciona localmente mediante la biblioteca estándar de Python.

## Trazabilidad

| Versión | Ruta | SHA-256 |
|---|---|---|
| Sprint 2 original | modelos/asociaciones-sprint-2.json | 50469d9969c1ee8bfc71d3d01cf7a4301035c54958b07ee564090641b5ab4a1c |
| Sprint 2.1 ampliado | modelos/asociaciones-sprint-2-1-ampliado.json | cee5e435206424aff040a86a1575605d59fa7edb1dc673d40bca9b9e05812311 |
| Sprint 2.1 ajustado (activo) | asociaciones.json | 8c5f2dee26e6b836562e1295853a8216e5aefd3304f64430e0cb9fb4bd75fbbc |

Se promovió el candidato mediante copia exacta. Se conservan las versiones históricas de forma explícita. La formación histórica escribe sus nuevos resultados en carpetas de artefactos excluidas de Git; la comparación ampliada toma el modelo original de su ruta histórica. No se ejecutó ningún entrenamiento para la promoción.

## Evidencia previa y fuentes

| Ensayo | Cobertura | Exactitud aceptada | Brier | ECE |
|---|---:|---:|---:|---:|
| Canónico inédito, frecuencia | 23,88 % | 99,37 % | 0,0878 | 6,65 % |
| Temporal, frecuencia | 81,93 % | 99,14 % | 0,0492 | 6,10 % |
| Canónico inédito, ambiguos | 4,98 % | 76,05 % | 0,3069 | 25,81 % |

Se incorpora el corpus agregado de 2.327.462 filas de CDMX, Montevideo, RENAPER, SSA Puerto Rico y SSA nacional. El Excel de INE España se excluyó por corrupción. La participación efectiva del ajuste fue MX 32,79 %, UY 14,31 %, AR 5,68 %, PR 35,41 %, US 11,80 %. Las fuentes, licencias, metodologías y métricas completas constan en [Sprint-2-1.md](Sprint-2-1.md), [Ajuste-final-sprint-2-1.md](Ajuste-final-sprint-2-1.md) y [Seleccion-sprint-2-1.md](Seleccion-sprint-2-1.md).

## Regresión de activación

El comando `python -m unittest discover -s tests -v` pasó dos pruebas: huella y política del modelo predeterminado (incluye veto y límites de respaldo), y procesamiento de ambos diseños ENU con la estimación apagada y encendida. Las entradas de prueba son ficticias. Se verificaron encabezados, valores de las columnas originales, Modalidades y Control de calidad.

Además, usando el modelo predeterminado recién promovido, se recalcularon las estimaciones de los 121.939 registros de desarrollo y coincidieron con los resultados previamente generados por el candidato explícito. Se repitió el cotejo byte por byte de los datos originales de Clientes y de las hojas Modalidades y Control de calidad.

| Formato | Registros | Masculino | Femenino | Indefinido |
|---|---:|---:|---:|---:|
| Mayores | 42.237 | 14.849 | 14.762 | 12.626 |
| Menores | 79.702 | 28.047 | 27.774 | 23.881 |

La cobertura de integración sobre nombres sintéticos (70,06 %) comprueba funcionalidad. La corrida anterior del candidato explícito tardó 40,79 s y 88,08 s respectivamente. No representa exactitud poblacional.

## Limitaciones y privacidad

La estimación representa una asociación estadística basada en nombres. No constituye una determinación del sexo o género real de la persona y no existe todavía una validación específica sobre población costarricense. La aceptación de nombres ambiguos inéditos sigue siendo una limitación, particularmente en la prueba temporal. La categoría Indefinido debe conservarse en el análisis.

Los originales de formación, los XLSX institucionales y de prueba, archivos temporales y carpetas de resultados masivos se excluyen mediante `.gitignore`. Se versionan los JSON de datos agregados de inferencia y los documentos técnicos necesarios para trazabilidad. El Sprint 3 queda fuera del presente cierre.
