# Sprint 2.1 · Ampliación del corpus

El modelo operativo conserva los 760 nombres canónicos del Sprint 2. Los seis archivos se recibieron localmente. Se incorporan cinco fuentes; el XLSX de España se excluye porque está truncado dentro de xl/sharedStrings.xml y carece del directorio central ZIP. Los originales se mantienen intactos y excluidos de Git.

## Archivos originales necesarios

Guardar los archivos en `formacion/originales/`, con los nombres locales de la tabla. El comando de adquisición intenta las mismas rutas. Para CDMX el enlace al catálogo oficial devuelve la URL directa en `result.url`. También está disponible el botón Descargar en la ficha del recurso.

| Fuente | Nombre local | Descarga oficial y restricciones |
|---|---|---|
| Registro Civil de CDMX | `cdmx-completo.csv` | «Nombres registrados (completa)», 5,7 MiB, actualizado el 3 de marzo de 2023. CC BY 4.0. Suprime conteos inferiores a seis por alcaldía, mes y año y separa los nombres de pila. [Resolución de URL por CKAN](https://datos.cdmx.gob.mx/api/3/action/resource_show?id=7f31d33b-45b2-46c4-8801-22aa0261a6dd) · [Ficha y botón Descargar](https://datos.cdmx.gob.mx/dataset/nombres-registrados-en-actas-del-registro-civil/resource/7f31d33b-45b2-46c4-8801-22aa0261a6dd) |
| Registro Civil de Montevideo | `nombre_nacim_x_anio_sexo.csv` | Nacimientos por nombre, año, mes y sexo. Licencia de Datos Abiertos de Gobierno de Uruguay. [CSV directo](https://ckan-data.montevideo.gub.uy/dataset/05609f8f-3141-4000-8d4c-ae3f698e0d9c/resource/6c40038a-4f49-4e9d-8bc6-f8ffa3f95363/download/nombre_nacim_x_anio_sexo.csv) · [Catálogo](https://catalogodatos.gub.uy/dataset/intendencia-montevideo-partidas-de-registro-civil-de-montevideo1) |
| SSA Puerto Rico | `namesbyterritory.zip` | Archivo masivo territorial. Dejar el ZIP intacto. Se lee el miembro PR.TXT. SSA publica conteos de al menos cinco y sus obras federales son de dominio público. [ZIP directo](https://www.ssa.gov/oact/babynames/territory/namesbyterritory.zip) · [Catálogo federal](https://catalog.data.gov/dataset/baby-names-from-social-security-card-applications-territory-data) |
| RENAPER Argentina | `nombres_propios_frecuentes_anio_sexo_provincia_2012_2024.csv` | Recurso 8.4, con sexo y cantidad. CSV completo de ese recurso, truncado al top 20 por provincia, año y sexo. CC BY 4.0. [CSV directo](https://datosabiertos.renaper.gob.ar/nombres_propios_frecuentes_anio_sexo_provincia_2012_2024.csv) · [Catálogo y licencia](https://www.datos.gob.ar/dataset/renaper-nombres-propios-argentina) |
| INE España | `nombres_por_edad_media.xlsx` | Tabla completa publicada de nombres de residentes con frecuencia igual o superior a 20 al 01/01/2025. Es un corte transversal de residentes. Elaboración propia con datos extraídos del sitio web del INE. [XLSX directo](https://www.ine.es/daco/daco42/nombyapel/nombres_por_edad_media.xlsx) · [Resultados](https://www.ine.es/dyngs/INEbase/operacion.htm?c=Estadistica_C&cid=1254736177009&idp=1254735572981&menu=resultados) · [Condiciones de reutilización](https://www.ine.es/ine/aviso_legal.htm) |
| SSA Estados Unidos | `names.zip` | Archivo masivo nacional con archivos yobYYYY.txt. Excluye territorios y suprime conteos menores de cinco. [ZIP directo](https://www.ssa.gov/oact/babynames/names.zip) · [Metodología](https://www.ssa.gov/oact/babynames/limits.html) · [Política de copyright de SSA](https://www.ssa.gov/policy/accessibility.html) |

El INE ofrece además [nomnac25.xlsx](https://www.ine.es/daco/daco42/nombyapel/nomnac25.xlsx), con un ranking neonatal. El flujo prioriza la tabla extensa de residentes para ampliar vocabulario y excluye ese corte transversal del ensayo temporal. El recurso de RENAPER de frecuencia general sin sexo tampoco sustituye al 8.4.

## Ejecución desde la raíz del repositorio

```powershell
python -m pip install -r requirements.txt -r formacion/requirements.txt
python -m formacion.masivos MX UY AR PR US ES
python -m formacion.sin_red --excluir ES --salida formacion/artefactos/sprint-2-1
```

La última orden requiere por lo menos un original que amplíe el vocabulario. La ingestión acepta solo los nombres locales declarados y exige estructura de frecuencias agregadas con evidencia de ambos sexos. Los archivos se procesan sin enviar información a internet. Los adaptadores de las cinco fuentes válidas se contrastaron con sus archivos reales. La compatibilidad de INE queda pendiente de una copia íntegra. Si aparece un encabezado distinto, el proceso detiene la incorporación para ajustar la correspondencia con el archivo oficial.

Para cada zona SSA se emplea el masivo cuando está disponible. En zonas SSA sin masivo solo se conservan como base los rankings ya verificados del Sprint 2. Se mantienen los compuestos y se agregan únicamente por nombre canónico, fuente y año. El maestro conserva frecuencias observadas y cotas de publicación. Los CSV de CDMX y Montevideo recibidos contienen datos anuales con frecuencias desde uno. Se conserva la frecuencia observada y se usa cota cero en la ausencia de una regla de supresión comprobable para estos archivos. CDMX excluye 1.042 filas con sexo NA. El catálogo de CDMX describe una granularidad distinta a la del archivo recibido, por lo que su regla de supresión mensual no se extrapola. En RENAPER se excluye provincia_id 99 (total país) para evitar duplicar provincias. En RENAPER el mínimo publicado por estrato aproxima el límite del ranking. Las cotas se usan para evidencia de un sexo totalmente ausente dentro de una cohorte. Un conteo parcial también puede contener supresión dentro de algunos estratos.

La semivida del candidato es de nueve años. CDMX, Montevideo y Puerto Rico pesan 3 por fuente, Argentina 2,5, España 1 y SSA nacional 0,65. El peso de cada zona en el respaldo se normaliza por el número de nombres de la fuente. La ambigüedad observada con soporte regional o el desacuerdo entre zonas activan abstención para nombres conocidos. Se conserva la arquitectura JSON y el umbral de referencia de 0,80.

La carpeta de salida contiene el maestro, el modelo vigente copiado, el JSON candidato, las sumas SHA-256 de los originales, los tamaños y la latencia de inferencia. El candidato queda separado del modelo operativo para revisar la comparación antes de activarlo.

## Evaluación

Las dos versiones vuelven a entrenarse por ensayo y se cotejan sobre exactamente las mismas observaciones en cada conjunto común. Se evalúan tanto el corpus de referencia como el ampliado. La partición canónica retiene todos los registros de cada nombre excluido. La temporal reserva cohortes a partir de 2023. La geográfica excluye una fuente completa y la de ambigüedad retiene por nombre canónico los casos con clase minoritaria de al menos 15 %. El CSV incluye cobertura, abstención, exactitud aceptada, Brier y ECE por método, fuente, clase y frecuencia para los seis umbrales del Sprint 2. También incluye el denominador de casos con puntuación para interpretar la calibración. El rendimiento de ambos artefactos se mide con los mismos nombres de consulta. Las pruebas técnicas con datos simulados no se usan como evidencia de precisión. Los ensayos sobre estos recursos no cubren población costarricense.


## Estado de ejecución

El usuario confirmó que el XLSX español no se puede reparar y autorizó su exclusión. Las otras cinco fuentes están disponibles. Los seis originales están excluidos de Git y ninguno está registrado en el índice. La ejecución automatizada fue interrumpida por el control del entorno al detectar una conexión de telemetría de Visual Studio de destino no autorizado. La segunda ejecución, con un gancho de auditoría Python que bloquea sockets y subprocesos, también fue interrumpida por ese control. El bloqueo de Python no controla procesos externos al intérprete.

El comando sin_red es el punto de entrada reproducible para el entrenamiento en un entorno local sin red. El usuario ejecutó el entrenamiento manualmente y generó los artefactos. Se verificaron 2.327.462 filas, 126.364 nombres canónicos y un JSON candidato de 5.284.122 bytes. El modelo activo conserva SHA-256 50469d9969c1ee8bfc71d3d01cf7a4301035c54958b07ee564090641b5ab4a1c y 760 nombres. La revisión comparativa está disponible en [Resultados-sprint-2-1.md](Resultados-sprint-2-1.md). Se recomienda revisar la abstención en nombres ambiguos y la ponderación de RENAPER antes de activar el candidato.

## Activación aprobada · 2 de diciembre de 2026

El usuario aprobó la promoción del artefacto ajustado. La configuración activa y la trazabilidad constan en [Cierre-sprint-2-1.md](Cierre-sprint-2-1.md).
