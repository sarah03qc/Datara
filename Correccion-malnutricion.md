# Datara — Corrección de condición de malnutrición (candidato 1.0.1)

> Documento histórico de 1.0.1, sustituido por la decisión definitiva de 1.0.3 en [Correccion-definitiva-malnutricion.md](Correccion-definitiva-malnutricion.md). No usar las categorías pendientes históricas como reglas vigentes.

## Causa y alcance

La configuración 1.0.0 contenía exclusivamente `Normal → No` en los cuatro indicadores. El OR en `transformar.py` ya daba precedencia a Sí, pero ninguna categoría positiva estaba configurada. Se aplica el criterio funcional confirmado por el usuario (reunión Alina Gamboa Segura y Martín Solís, aprox. 15:10, no se ha consultado aquí la transcripción original). No se añaden equivalencias clínicas no autorizadas.

| Indicador | Sí | No | Pendiente |
|---|---|---|---|
| Peso para Edad | Bajo Peso; Bajo Peso Severo | Normal | Peso Alto |
| Peso para Talla | Desnutrición; Desnutrición Severa; Sobrepeso; Obesidad | Normal | — |
| Talla para Edad | Baja Talla; Baja Talla Severa | Normal | Alto; Muy Alto |
| IMC para Peso | Desnutrición; Desnutrición Severa; Sobrepeso; Obesidad | Normal | — |

Vacío, No Aplica y desconocidos no generan un positivo ni negativo. Los indicadores fuera del formato se excluyen. Se mantiene Sí si hay al menos un positivo, No si todos los aplicables son normales y No determinable en cualquier otro caso. Se normalizan exclusivamente mayúsculas, acentos y espacios para búsqueda; no se alteran etiquetas originales. Se observó `Baja Talla severa` en ambos formatos y `Desnutrición severa` en mayores. Se preservan nombres de indicadores originales.

## Pruebas ejecutadas

23/23 pruebas de regresión existentes y nuevas aprobadas (12,622 s). La matriz parametrizada incluye 648 combinaciones de menores y 81 de mayores (729); cubre categorías autorizadas, pendientes, vacío, desconocido, No Aplica, fuera del formato, coexistencia de déficit/exceso y normalidad. Se comprobaron variantes ortográficas y exclusión de indicadores no aplicables. El caso Bajo Peso Severo + Desnutrición Severa + Normal da Sí. Matriz específica del vocabulario observado: 180 combinaciones de menores y 36 de mayores, 216/216 aprobadas. Evidencia agregada `Resultados QA/nutricion-20261203-134019-798028/` (matrices JSON y resumen). No se repitió estrés.

## Perfil nacional: antes real, después esperado independiente

Se leyeron las columnas K:O de las salidas nacionales previas con sexo estimado (QA-ENU-02 y QA-ENU-04), que habían sido cotejadas íntegramente con las fuentes. Se calcularon las siguientes cifras con un oráculo independiente del catálogo y de la función productiva; no son todavía una certificación de las nuevas salidas.

| Formato | Categoría | Antes | % | Después esperado | % |
|---|---|---:|---:|---:|---:|
| Mayores | Sí | 0 | 0 | 11257 | 26,65 |
| Mayores | No | 29013 | 68,69 | 29013 | 68,69 |
| Mayores | No determinable | 13224 | 31,31 | 1967 | 4,66 |
| Menores | Sí | 0 | 0 | 11626 | 14,59 |
| Menores | No | 66920 | 83,96 | 66920 | 83,96 |
| Menores | No determinable | 12782 | 16,04 | 1156 | 1,45 |
| Total | Sí | 0 | 0 | 22883 | 18,77 |
| Total | No | 95933 | 78,67 | 95933 | 78,67 |
| Total | No determinable | 26006 | 21,33 | 3123 | 2,56 |

Múltiples indicadores positivos: mayores 478; menores 2690; total 3168. Registros de referencia 121939. No hay categorías vacías en el perfil observado; No Aplica sí existe.

### Frecuencias exactas (etiquetas originales)

| Formato | Indicador | Frecuencias |
|---|---|---|
| Mayores | Talla para Edad | Normal 37870; Baja Talla 3035; Baja Talla severa 312; Alto 313; Muy Alto 48; No Aplica 659 |
| Mayores | IMC para Peso | Normal 32367; Obesidad 3289; Sobrepeso 3811; Desnutrición 1125; Desnutrición severa 163; No Aplica 1482 |
| Menores | Peso para Edad | Normal 73648; Bajo Peso 2691; Bajo Peso Severo 285; Peso Alto 2785; No Aplica 293 |
| Menores | Peso para Talla | Normal 73625; Sobrepeso 2846; Obesidad 1635; Desnutrición 1073; Desnutrición Severa 126; No Aplica 397 |
| Menores | Talla para Edad | Normal 72734; Baja Talla 5262; Baja Talla severa 817; Alto 529; Muy Alto 118; No Aplica 242 |

### Combinaciones que permanecen no determinables

No tienen condición positiva reconocida y al menos una categoría pendiente o No Aplica. Los siguientes valores están en orden Talla para Edad / IMC para Peso (mayores) o Peso para Edad / Peso para Talla / Talla para Edad (menores).

#### Mayores

| Combinación | Registros |
|---|---:|
| Normal / No Aplica | 1332 |
| No Aplica / Normal | 479 |
| Alto / Normal | 70 |
| No Aplica / No Aplica | 70 |
| Muy Alto / Normal | 12 |
| Alto / No Aplica | 4 |

#### Menores

| Combinación | Registros |
|---|---:|
| Peso Alto / Normal / Normal | 212 |
| Normal / Normal / Alto | 194 |
| Normal / Normal / No Aplica | 164 |
| Normal / No Aplica / Normal | 152 |
| No Aplica / No Aplica / Normal | 143 |
| Peso Alto / Normal / Alto | 95 |
| No Aplica / Normal / Normal | 61 |
| No Aplica / No Aplica / No Aplica | 48 |
| Normal / Normal / Muy Alto | 38 |
| Peso Alto / Normal / Muy Alto | 20 |
| No Aplica / Normal / No Aplica | 14 |
| Normal / No Aplica / No Aplica | 5 |
| Peso Alto / No Aplica / Normal | 3 |
| No Aplica / No Aplica / Alto | 3 |
| No Aplica / No Aplica / Muy Alto | 1 |
| Peso Alto / No Aplica / No Aplica | 1 |
| Normal / No Aplica / Alto | 1 |
| Peso Alto / No Aplica / Muy Alto | 1 |

## Verificación nacional y empaquetado pendientes

El intento de reprocesamiento nacional en el entorno fue interrumpido por el control de seguridad ante una conexión HTTPS de telemetría Visual Studio de origen/contenido no verificado. No se atribuye a Datara ni se elude el bloqueo. No quedó una salida nacional final; se retiró únicamente el temporal vacío creado por ese intento. Los resultados después de corrección anteriores son esperados, no nuevos archivos comprobados.

Ejecutar localmente desde PowerShell (preferiblemente sin conectividad y sin desactivar controles):

```powershell
python -m qa.nutricion
```

Reprocesa ambos XLSX sintéticos existentes con el modelo definitivo, no regenera identidades; comprueba hash de entrada, 121939 registros, valores de indicadores directamente de la fuente, oráculo independiente, igualdad de todas las otras columnas frente a salidas QA previas (incluido sexo estimado), modalidades, conciliación de controles y ausencia de positivos mal clasificados. Guarda salidas y agregados en nueva carpeta ignorada `Resultados QA/nutricion-*`. No ejecuta estrés ni QA integral. La aceptación nacional requiere que ambos grupos indiquen `reprocesado y verificado`.

Se propone 1.0.1 como versión de corrección (metadatos del candidato preparados; no es una publicación). Tras la verificación nacional:

```powershell
.\compilar.ps1 -DirectorioDist 'dist/1.0.1'
.\verificar-portable.ps1 -Carpeta 'dist/1.0.1/Datara'
Get-FileHash reglas.json,dist/1.0.1/Datara/_internal/reglas.json -Algorithm SHA256
```

Si faltan dependencias de build, añadir `-InstalarDependencias` a la compilación. Ambos hashes de reglas deben coincidir con `99f3a0cb4c67d0f929150f763aa6523a0a1ce87cc2aa3b7c62445b0c88b1ded6`. La distribución antigua `dist/Datara` conserva reglas anteriores (SHA-256 `d65a21b81f912f5bcd4ce51a095ca7a28c29ccac80759713b7db924326abe740`). No usarla como candidato corregido. La compilación en subcarpeta nueva preserva la anterior y la auditoría comprueba reglas y modelo automáticamente. Verificar en el ejecutable 1.0.1 el caso que originó el defecto, ambos formatos y controles pendientes de validación portable descritos en Empaquetado-Windows.md. No distribuir todavía.

Modelo definitivo intacto SHA-256 `8c5f2dee26e6b836562e1295853a8216e5aefd3304f64430e0cb9fb4bd75fbbc`; umbrales y vetos intactos por regresión. No se cambió lectura, celdas combinadas, modalidades, clasificación de nombres, diseño visual ni CLI. Git mantiene exclusión de archivos institucionales, resultados y distribución. No se realizó commit ni se publicó un ejecutable.
