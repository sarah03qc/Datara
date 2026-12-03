# Datara · Asociación convencional de nombres

Desde la raíz del proyecto, con las dependencias de Sprint 1 instaladas:

```powershell
python datara.py procesar "entrada.xlsx" "salida.xlsx" --sexo-estimado
python datara.py procesar "entrada.xlsx" "salida-85.xlsx" --sexo-estimado --umbral 0.85
```

La opción añade al final de Clientes la columna **Sexo estimado** con los valores Masculino, Femenino o Indefinido. El modo predeterminado mantiene el esquema de Sprint 1. La variable describe una asociación convencional del nombre. El sexo registrado o la identidad de una persona requieren información independiente.

### Reproducción

La aplicación lee `asociaciones.json` desde su directorio. La inferencia solo usa la biblioteca estándar de Python. El modelo es un JSON de datos, sin objetos ejecutables serializados. La caché en memoria retiene hasta 8.192 claves de nombres de pila por ejecución. El motor no escribe historiales.

Para preparar o evaluar el modelo se recomienda usar otro entorno virtual con Python 3.12. La instalación, la adquisición y el entrenamiento son operaciones separadas:

```powershell
python -m pip install -r requirements.txt -r formacion/requirements.txt
python -m formacion.adquirir
python -m formacion.preparar
python -m formacion.entrenar
python -m formacion.comprobar
```

La adquisición actualiza la instantánea pública de rangos y requiere acceso a SSA. Para reproducir la versión entregada, omita ese paso y use el CSV incluido. La reproducción histórica genera el modelo y las métricas sin red en `formacion/artefactos/reproduccion-sprint-2/`. El modelo operativo aprobado del Sprint 2.1 está documentado en [Cierre-sprint-2-1.md](Cierre-sprint-2-1.md). `formacion.preparar.maestro()` produce registros por nombre canónico, fuente geográfica, período, frecuencias observadas M/F y límites de publicación. El CSV conserva la grafía publicada. PR corresponde a Puerto Rico y US al agregado nacional estadounidense que lo excluye. El período US 2000 representa 2000–2009 y 2010 representa 2010–2019. En PR el período es el año de nacimiento.

La comprobación requiere las dos copias de desarrollo y los dos limpios del Sprint 1 en `privado`. Compara cada valor, encabezado y fila en las tres hojas con una ejecución desactivada y con el resultado histórico. Mide cada procesamiento en un proceso independiente. Los XLSX y temporales están excluidos de Git.

### Fuentes, atribución y transformaciones

| Organismo | Recurso y decisión |
|---|---|
| U.S. Social Security Administration, Office of the Chief Actuary | 14 tablas de Puerto Rico, top 100 por sexo por año entre 2012 y 2025. Dos tablas nacionales, top 200 por sexo por década. Se extrajeron rango, nombre y frecuencia para cada sexo directamente de las tablas HTML oficiales. Se distribuyen los conteos transformados y el modelo. SSA describe sus obras oficiales federales como de dominio público. [Puerto Rico 2024](https://www.ssa.gov/oact/babynames/territory/puertorico2024.html) · [EE. UU. 2000](https://www.ssa.gov/oact/babynames/decades/names2000s.html) · [EE. UU. 2010](https://www.ssa.gov/oact/babynames/decades/names2010s.html) · [Política de SSA](https://www.ssa.gov/policy/accessibility.html) |
| Dirección General del Registro Civil de CDMX | El catálogo identifica una base completa por mes, año y alcaldía, CC BY 4.0. Se descomponen los nombres y se suprimen frecuencias inferiores a seis. La descarga no estuvo disponible en el entorno de adquisición. Excluida. [Ficha oficial](https://datos.cdmx.gob.mx/dataset/nombres-registrados-en-actas-del-registro-civil/resource/7f31d33b-45b2-46c4-8801-22aa0261a6dd) |
| Intendencia de Montevideo | El catálogo identifica nacimientos agregados por nombre, año, mes y sexo bajo la Licencia de Datos Abiertos de Gobierno de Uruguay. El recurso CSV oficial no pudo leerse aquí. Excluido. [Ficha oficial](https://catalogodatos.gub.uy/dataset/intendencia-montevideo-partidas-de-registro-civil-de-montevideo1) |
| RENAPER, Dirección Nacional de Población | El recurso 8.4 publica los 20 nombres más frecuentes por provincia, año y sexo, con cantidad, 2012–2024. El catálogo declara CC BY 4.0. La descarga CSV oficial no pudo materializarse. Excluido. [Catálogo](https://www.datos.gob.ar/dataset/renaper-nombres-propios-argentina) |
| INE España | La tabla de recién nacidos contiene los 100 nombres más frecuentes a escala nacional. El portal ofreció XLSX y el entorno no recuperó sus bytes. Excluido antes de la preparación. [Resultados](https://www.ine.es/dyngs/INEbase/operacion.htm?c=Estadistica_C&cid=1254736177009&idp=1254735572981&menu=resultados) |
| IBGE Brasil | Excluido según la decisión inicial sobre reutilización. |

Solo se entrenó con las tablas públicas agregadas de SSA. Las dependencias científicas se usaron localmente para el entrenamiento. Se usaron las tablas HTML accesibles porque el entorno carecía de descarga directa de los ficheros masivos. Las dos zonas comparten organismo y metodología; el ensayo geográfico mide transferencia entre poblaciones y no entre organismos. No se obtuvo una muestra de evaluación costarricense.

### Diccionario, respaldo y abstención

* Se normaliza Unicode a NFC, se unifican caja, espacios, tildes vocálicas, diéresis y variantes de guion y apóstrofo. Se distingue ñ de n. Se conservan los espacios internos de los compuestos.
* Se suman observaciones solo dentro de la misma zona con semivida temporal de 15 años. Se suavizan los conteos con dos observaciones por clase. Para un sexo ausente, se usa como cota el último conteo publicado de ese sexo en el período observado. La confianza se acerca así a 0,5. Esta cota cubre los períodos en que el nombre entró en al menos uno de los dos rankings.
* Se promedian proporciones entre zonas, con peso base PR:US de 3:1, atenuado cuando el soporte ponderado de la zona es inferior a 100. La ponderación es una decisión de diseño. Un conflicto marcado entre zonas produce abstención. Un nombre conocido conserva la decisión del diccionario.
* Para limitar la confianza del diccionario se contrastan períodos anteriores contra el último período disponible de cada zona en el conjunto de ajuste. En cinco bandas de confianza se calcula el acierto por nombre, suavizado con una previa Beta(2,2). La confianza final usa el menor valor entre la cota por truncamiento y el techo empírico de su banda.
* La regresión logística usa presencia de n-gramas de 2 a 4 caracteres con marcas de inicio y fin. Aprende de las proporciones observadas y limita el peso por nombre. Un 20 % nominal de los nombres, separado por hash SHA-256, queda reservado para el ajuste sigmoide de sus puntajes. Las etiquetas de entrenamiento son binarias. Para aceptar un nombre nuevo se exigen de 3 a 18 caracteres, al menos seis n-gramas conocidos, al menos 70 % de cobertura de n-gramas y el umbral solicitado.
* La entrada esperada empieza por el nombre de pila. Se toma el primer componente o un compuesto documentado al inicio cuando quedan al menos dos componentes posteriores. Los prefijos compuestos de varias palabras requieren evidencia exacta. Las tablas utilizadas en esta edición no aportaron compuestos con espacios. La aplicación no deduce un orden apellido–nombre sin delimitadores. Una coma, una inicial aislada o una entrada ilegible producen abstención. Un nombre de pila y un apellido homógrafos siguen siendo indistinguibles si aparecen aislados.
* Un valor de 0,80 es un umbral experimental de aceptación. Los puntajes dependen de rankings truncados y la calibración externa muestra errores relevantes. «Indefinido» también cubre la insuficiencia de evidencia.

### Lectura de la evaluación

[Resultados medidos, comparación y curva de riesgo–cobertura](Resultados-sprint-2.md).

`formacion/evaluacion.csv` contiene las curvas riesgo–cobertura discretas de los tres métodos a 70, 75, 80, 85, 90 y 95 %. Cada fila identifica escenario, método, umbral y estrato. El riesgo es la fracción de error entre resultados aceptados. Cobertura, exactitud y Brier se ponderan por las frecuencias publicadas de cada clase. Brier y ECE (10 intervalos) incluyen los puntajes disponibles antes del umbral. «Puntuadas» identifica su denominador. Una métrica sin denominador queda vacía.

El ensayo canónico reserva el 20 % nominal de nombres mediante otro tramo del mismo hash; se excluyen de todas las fuentes y períodos de entrenamiento y calibración. El ensayo temporal entrena con datos anteriores a 2023 y evalúa PR 2023–2025. Las décadas de US finalizan en 2019. Cada ensayo geográfico excluye por completo una zona. En ensayos temporales o geográficos algunos nombres reaparecen en la población de prueba. Todas las particiones vuelven a ajustar sus propios parámetros. El artefacto de entrega se ajusta después de la evaluación.

Los estratos separan los nombres cuya clase minoritaria alcanza el 15 % en la prueba y las observaciones con frecuencia inferior a 100 por zona y período. El estrato de menor frecuencia sigue perteneciendo a un ranking de nombres populares. El ensayo adicional reserva los tres nombres canónicos que alcanzan el criterio de ambigüedad en todo el corpus y mide la reacción del respaldo al desconocer esa ambigüedad. Los resultados sobre tres nombres son muy inestables. Las clases minoritarias omitidas por las listas pueden elevar artificialmente la exactitud observada. Los nombres sintéticos se usaron exclusivamente en las comprobaciones del motor.
