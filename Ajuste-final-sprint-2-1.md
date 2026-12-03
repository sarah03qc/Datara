# Datara · Ajuste final y selección

## Política propuesta

El diccionario tiene prioridad. Un valor 0,5 exige abstención y bloquea el respaldo; la aplicación conserva el umbral configurable del 80 %. El JSON ajustado incluye un umbral de respaldo distinto. Si es 1,01, la abstención de nombres desconocidos es total.

Cada ajuste utiliza solo las filas de entrenamiento del ensayo. Se veta un nombre si la minoría de sus frecuencias observadas agregadas o de alguna fuente alcanza el 15 %, si la evidencia reciente de una fuente con soporte ponderado mínimo de 20 es ambigua, o si hay conflicto entre fuentes. La calibración del diccionario puede reducir la confianza y nunca elimina un veto. Las etiquetas de la prueba solo sirven para medir los resultados.

El respaldo se entrena con los hashes 4–9 disponibles dentro del conjunto de entrenamiento, reserva 0–1 para calibración y 2–3 para selección. En el ensayo canónico se excluyen antes todos los nombres con hashes 8–9. Los ensayos temporal y geográficos excluyen sus cohortes y fuentes respectivas desde el principio. La selección prioriza cobertura entre umbrales de 90, 95, 98 y 99 % que alcancen al menos 95 % de exactitud macro por nombre y zona, con cobertura de nombres ambiguos no superior al 10 % en la validación de selección. El 80 % uniforme se evalúa como referencia descriptiva. Si ninguna opción satisface los criterios, se deshabilita el respaldo. No se cambia el umbral a partir de las métricas de prueba.

## Ponderación

Los presupuestos nominales se fijan a priori. MX y PR reciben 3, UY 2, AR 0,5 y US 1. El descuento de AR responde al ranking limitado. El peso de actualidad dentro de cada fuente tiene semivida de nueve años. Entre fuentes se aplica una semivida de 18 años con piso de 35 %. Cada presupuesto se distribuye entre los nombres de entrenamiento de la fuente según soporte ponderado hasta 100 y se normaliza por la suma de esos soportes. Las contribuciones de un mismo nombre se suman. La diversidad del vocabulario determina el reparto dentro de la fuente sin concentrar un presupuesto desproporcionado en un ranking reducido.

Auditoría ejecutada sobre el maestro de 2.327.462 filas.

| Fuente | Nominal | Ajustado por recencia | Masa anterior atribuida al máximo | Masa nueva aditiva |
|---|---:|---:|---:|---:|
| MX | 3,00 | 2,778 | 15,60 % | 32,79 % |
| UY | 2,00 | 1,212 | 0,09 % | 14,31 % |
| AR | 0,50 | 0,481 | 63,26 % | 5,68 % |
| PR | 3,00 | 3,000 | 17,34 % | 35,41 % |
| US | 1,00 | 1,000 | 3,71 % | 11,80 % |

La distribución anterior atribuía cada nombre a la fuente de máximo peso. La nueva distribuye la masa aditivamente, de modo que ambas columnas describen mecanismos diferentes. El volumen estadounidense sigue dominando las frecuencias de evaluación, por lo que se reportan métricas equilibradas por zona y país.

Se verificaron los 126.364 nombres canónicos, 5.409 ambiguos según frecuencias agregadas y los 147 ambiguos aceptados por el candidato previo. La regla propuesta los deja en 0,5 antes de calibración. Los vetos regionales y de conflicto elevan a 6.728 el total de nombres vetados. Este diagnóstico usa el corpus completo para el futuro artefacto, y no constituye una métrica de prueba.

## Evaluación y resultados

Las tres versiones se ajustan por separado para cada partición equivalente. Se usa el maestro ya preparado, sin volver a descargar ni normalizar los originales. Se reportan métricas ponderadas por frecuencia, votos iguales por nombre (exactitud esperada según la proporción observada), macro por país y zona, macro LATAM (incluye Puerto Rico), por fuente y por clase. Los nombres ambiguos conocidos e inéditos se definen con la misma pertenencia al corpus ampliado de entrenamiento de cada ensayo. La clasificación por frecuencia baja usa el total observado de cada nombre en la prueba, inferior a 100. Brier y ECE se calculan antes del umbral sobre los casos puntuados.

La selección de umbral se repite solo con la partición interna de selección de cada ensayo. Las métricas test del candidato con umbral uniforme son una ablación, no un criterio de selección. Los resultados de la revisión del Sprint 2.1 anterior ya eran conocidos al diseñar esta política: la comparación nueva no equivale a una validación externa inédita. No se dispone de una muestra independiente costarricense.

## Ejecución reproducible

Desde PowerShell en la raíz del proyecto, en el entorno Python con las dependencias de formación instaladas:

```powershell
python -m formacion.sin_red --final --salida formacion/artefactos/sprint-2-1-ajustado-completo
```

La carpeta nueva `formacion/artefactos/sprint-2-1-ajustado-completo/` contiene la comparación, el resumen de selección y ponderación, el JSON candidato y ambos ENU procesados. El programa exige una carpeta nueva para proteger ejecuciones existentes. Si una corrida se interrumpe después de crearla, se puede indicar otra carpeta con `--salida`.

Las pruebas de integración comparan ambas hojas de datos y control con las salidas de Sprint 1, incluyendo cardinalidad y valores de la columna opcional. Se mide el tiempo de procesamiento y el pico RSS muestreado en el proceso que ya ejecutó el entrenamiento. La inferencia admite la ruta explícita mediante `--modelo` sin activar el candidato.

La comprobación técnica de entrenamiento, selección separada, evaluación e inferencia JSON pasó con datos de prueba. También pasó una comprobación independiente que bloquea las importaciones de scikit-learn, scipy y numpy durante la inferencia, incluye un veto y prueba el umbral diferenciado. Las métricas reales de los ensayos y los tiempos ENU del candidato requieren completar la corrida.

El modelo original y el ampliado anterior se mantienen intactos. La clasificación representa una asociación estadística convencional del nombre; no determina el sexo ni el género real de una persona. La recomendación de promoción se emitirá tras revisar las métricas comparativas de la última corrida.

La ejecución completa automatizada volvió a ser interrumpida por la revisión del entorno al detectar una solicitud de telemetría de Visual Studio de destino no autorizado y contenido indeterminado, pese al bloqueo de red y subprocesos Python. La carpeta inicial contiene únicamente un CSV vacío. La orden documentada usa otra carpeta para la ejecución manual. El hash del original es 50469d9969c1ee8bfc71d3d01cf7a4301035c54958b07ee564090641b5ab4a1c y el del candidato previo es cee5e435206424aff040a86a1575605d59fa7edb1dc673d40bca9b9e05812311.

## Cierre de la evaluación

La ejecución manual completó los ensayos e integración. La recomendación final y el cotejo independiente se documentan en [Seleccion-sprint-2-1.md](Seleccion-sprint-2-1.md). El candidato ajustado se recomienda para promoción tras confirmación, con umbrales 80 % y 95 %.

## Activación aprobada · 2 de diciembre de 2026

El usuario aprobó la promoción del artefacto ajustado. La configuración activa y la trazabilidad constan en [Cierre-sprint-2-1.md](Cierre-sprint-2-1.md).
