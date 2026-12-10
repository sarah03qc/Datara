# Trazabilidad y reproducción del modelo

## Artefacto vigente

asociaciones.json; SHA-256 8c5f2dee26e6b836562e1295853a8216e5aefd3304f64430e0cb9fb4bd75fbbc; 5.041.465 bytes, 126.364 entradas de diccionario y 53.984 pesos de n-gramas. Aprobado el 2/12/2026. Contiene nombres de pila canónicos, probabilidades y parámetros agregados; no nombres completos asociados a identidades, identificaciones, expedientes ni registros individuales. No descargar ni entrenar durante la operación normal.

## Fuentes aprobadas y custodia

Cinco originales públicos, conservados fuera de Git y del portable. Las huellas siguientes corresponden a las copias locales inspeccionadas. No usar versiones actualizadas sin identificar el cambio de corpus.

| Zona y atribución | Archivo | SHA-256 | Reutilización |
|---|---|---|---|
| Registro Civil CDMX | cdmx-completo.csv | 50daebd126e9c5d3c2c64391394a25ccf57792aa55a5482459976161ef8d32bd | CC BY 4.0 |
| Intendencia Montevideo | nombre_nacim_x_anio_sexo.csv | a8913205b9d2b2fc842b80cf4307902fdcfe1b0f4b71be01197fd9036fc76d66 | DAG Uruguay |
| RENAPER Argentina | nombres_propios_frecuentes_anio_sexo_provincia_2012_2024.csv | 5a94351078f32874b61ab00e42cffee9e928cf7062fb4a734f25326aad1cac60 | CC BY 4.0 según catálogo, verificar recurso exacto |
| SSA Puerto Rico | namesbyterritory.zip | 0a387cfd536287d3332a7680da98286db2fab6ea67244470eae18f03086f72a9 | Datos agregados públicos federales; confirmar términos vigentes |
| SSA Estados Unidos | names.zip | cd78e975ed7bb358e018dd62fbe14ced89295e9581c49172ca4eedcb011b3724 | Igual que SSA Puerto Rico |

Fuentes y enlaces oficiales en [avisos de terceros](../empaquetado/avisos.md) y en formacion/fuentes.py. No se emplearon INE España (archivo incompatible) ni IBGE Brasil. Las transformaciones incluyen normalización, agregación, ponderación, calibración y clasificación estadística; no implican respaldo de las entidades de origen.

## Corpus y metodología

2.327.462 filas agregadas por nombre canónico, fuente y año, con recuentos M/F y cotas de publicación. NFC, casefold, espacios, tildes y diéresis; se conserva ñ. Exclusión de etiquetas no equivalentes, datos inválidos y provincia 99 argentina (total duplicado). CDMX excluyó 1.042 filas NA. Cotas cero donde la supresión no pudo verificarse en los CSV anuales (no extrapolar el criterio mensual del catálogo CDMX); SSA supresión <5; ranking RENAPER mínimo por estrato. Se conservan compuestos atestiguados.

Diccionario suavizado Beta(2,2), límites por censura, ponderación por fuente y calibración prospectiva por nombre. Semivida nueve años dentro de fuente y 18 entre fuentes, con piso 35 %. Presupuestos MX 3, UY 2, AR 0,5, PR 3, US 1; contribución aditiva normalizada por soporte hasta 100. Masas efectivas 32,79 %, 14,31 %, 5,68 %, 35,41 %, 11,80 % respectivamente. Los 6.728 vetos incluyen ambigüedad global/regional (minoría ≥15 %) o conflicto; 5.409 nombres globalmente ambiguos no son aceptados. Un veto 0,5 impide respaldo.

Respaldo por n-gramas 2–4, regresión logística y calibración mediante regresión logística; longitud 3–18, mínimo seis gramas presentes y 70 % de cobertura. Hash canónico SHA-256 módulo diez: entrenamiento 4–9, calibración 0–1, selección 2–3; en prueba canónica se separan 8–9 antes del ajuste. Prueba temporal reserva 2023 en adelante y geográfica excluye cada zona. Selección por cobertura con exactitud macro ≥95 % y cobertura ambigua ≤10 %. Umbrales operativos: 80 % diccionario, 95 % respaldo; abstención ante confianza insuficiente o nombre inválido.

## Métricas del candidato aprobado

| Ensayo (frecuencia) | Cobertura | Exactitud aceptada | Brier | ECE |
|---|---:|---:|---:|---:|
| Canónico inédito | 23,88 % | 99,37 % | 0,0878 | 6,65 % |
| Temporal | 81,93 % | 99,14 % | 0,0492 | 6,10 % |
| Canónico ambiguos inéditos | 4,98 % | 76,05 % | 0,3069 | 25,81 % |

Selección interna del respaldo: cobertura macro 32,98 %, exactitud 98,75 %, cobertura ambigua 6,66 %. Brier/ECE antes del umbral; exactitud condicionada a los aceptados. No existe validación demográfica independiente costarricense. No utilizar en decisiones individuales ni sustituir el dato registrado; conservar Indefinido. Los resultados nacionales sintéticos validan integración, no exactitud de población.

## Reproducción y mantenimiento

1. Crear entorno de formación Python 3.12; instalar requirements.txt y formacion/requirements.txt (versiones de formación fijadas). Recuperar originales autorizados con huellas de tabla. La adquisición es explícita: `python -m formacion.masivos MX UY AR PR US` cuando se necesite; comparar hash porque los recursos públicos cambian. Conservar los originales fuera de Git.
2. Ejecutar `python -m formacion.sin_red --final --salida formacion/artefactos/reproduccion-nueva`. Requiere las cinco fuentes presentes; excluye ES, no usa modelos anteriores. Alternativamente proporcionar el maestro agregado original con --corpus RUTA. El archivo rangos-ssa.csv se conserva como entrada de la utilidad maestro() utilizada por corpus().
3. El flujo genera evaluación por particiones, resumen y asociaciones-candidato.json en un destino nuevo. No reemplaza asociaciones.json. Los algoritmos de ajuste y política permanecen intactos. Se retiraron las comparaciones experimentales antiguas; si se requiere reproducirlas, recuperar el árbol completo del commit e7d7db9 de Git, sin modificar el árbol vigente. Los CSV maestro/evaluación y gráfico históricos se regeneraban y no son entradas de la política final.
4. Revisar métricas, vetos, fuentes, umbrales y hash del candidato; ejecutar regresión de ambos formatos y publicar una nueva huella solo con aprobación. La equivalencia bit a bit de un entrenamiento repetido no se garantiza sin controlar versiones numéricas, orden y entorno. La auditoría actual no reentrena ni afirma haber reproducido el candidato nuevo.

Modelos sustituidos recuperables en e7d7db9: modelos/asociaciones-sprint-2.json (50469d9969c1ee8bfc71d3d01cf7a4301035c54958b07ee564090641b5ab4a1c) y modelos/asociaciones-sprint-2-1-ampliado.json (cee5e435206424aff040a86a1575605d59fa7edb1dc673d40bca9b9e05812311).
