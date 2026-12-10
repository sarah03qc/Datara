# Datara 1.0.3 — cierre definitivo de malnutrición

La aclaración del usuario sustituye el tratamiento de excepciones de 1.0.2 sin cambiar el resto del contrato.

- Menores: Peso para Edad, Peso para Talla, Talla para Edad.
- Mayores: Talla para Edad e IMC para Peso.
- Cualquier categoría nutricional válida distinta de Normal y No Aplica es positiva. Peso Alto pertenece a Peso para Edad; Alto y Muy Alto a Talla para Edad.
- Vacío (nulo, cadena vacía o espacios) equivale a No Aplica exclusivamente para calcular la condición. No se altera el indicador original; se conserva su conteo de faltantes.
- Si existe algún positivo, Sí. Si todos son No Aplica o vacíos, No determinable. Si hay Normal y el resto es Normal, No Aplica o vacío, No.
- Una categoría de otro dominio, número u otro contenido no reconocido no equivale a diagnóstico ni a No Aplica. Se conserva el control de calidad y la regla conservadora anterior: sin positivo reconocido queda No determinable; un positivo válido prevalece.
- Los conteos Sí, No y No determinable son mutuamente excluyentes; no se añade ninguna fórmula de prevalencia ni se altera la edad, modalidad o sexo estimado.
- No quedan decisiones funcionales pendientes sobre las categorías observadas o los vacíos.

## Validación final 1.0.3

25/25 pruebas aprobadas en Windows nativo (13,322 s). Matriz de 4 estados completa: 16 combinaciones de mayores y 64 de menores, más pruebas de catálogo, permutaciones y anomalías.

| Formato | Registros | Sí 1.0.2 → 1.0.3 | No 1.0.2 → 1.0.3 | No determinable 1.0.2 → 1.0.3 |
|---|---:|---:|---:|---:|
| Mayores | 42.237 | 11.257 → 11.343 | 30.824 → 30.824 | 156 → 70 |
| Menores | 79.702 | 11.626 → 12.195 | 67.459 → 67.459 | 617 → 48 |
| Total | 121.939 | 22.883 → 23.538 | 98.283 → 98.283 | 773 → 118 |

Única transición: No determinable a Sí (86 mayores y 569 menores, total 655). Los 118 restantes contienen exclusivamente No Aplica en todos los indicadores pertinentes: 70 mayores y 48 menores. No se observaron vacíos ni etiquetas ajenas al dominio en los reportes nacionales sintéticos. Se probaron vacíos mediante fixtures específicos. Las 133.530 relaciones de Modalidades, las restantes columnas de Clientes y Sexo estimado permanecen idénticas; los conteos y diferencias de Control de calidad concilian. No hay fórmulas Excel adicionales en la exportación; los tres conteos derivados son exclusivos. Los archivos de entrada se preservaron.

Evidencia agregada en Resultados QA/malnutricion-1.0.3/resumen.json. Reproducción del cotejo desde un destino nuevo mediante qa.cierre_nutricion.

### Portable 1.0.3

Compilación limpia con PyInstaller 6.22.3; inventario 247 archivos, 112.423.065 bytes. SHA256 EXE: 7fd597b7dd65805a210ed95fd962aada58aca27d0fdb64e0c1e6160bb42652a2. Modelo local intacto y reglas empaquetadas idénticas a fuente. Versión PE y UI 1.0.3.

Prueba desde dist/Datara/Datara.exe: 16 mayores (7 Sí, 5 No, 4 No determinable) con sexo estimado, 64 menores (37 Sí, 19 No, 8 No determinable) sin sexo estimado. Ambas salidas cotejadas íntegramente contra fuente, oráculo independiente y valores originales. Copia versionada conservada en dist/1.0.3/Datara; respaldo de 1.0.2 en dist/Datara-anterior-1.0.2.

No se elaboraron manuales, ni se hizo commit o push. Continúan únicamente las comprobaciones técnicas previas a distribución institucional: firma digital, licencias, Windows limpio y trazado nativo de red; no son decisiones funcionales nutricionales.

## Historial 1.0.2 (superado)

Los resultados siguientes documentan únicamente la versión histórica, no reglas vigentes.

# Datara 1.0.2 — decisión funcional definitiva de malnutrición

Decisión acordada con Alina Gamboa Segura el 10 de diciembre de 2026. Sustituye las reglas de agregación incompatibles de 1.0.1; no modifica el catálogo de equivalencias nutricionales.

## Indicadores pertinentes

- Menores: Peso para Edad, Peso para Talla y Talla para Edad.
- Mayores: Talla para Edad e IMC para Peso.
- Los indicadores fuera del formato no participan.

## Agregación

Cualquier condición reconocida de malnutrición tiene prioridad (OR). Si hay al menos un Normal y todos los demás son Normal o No aplica, el resultado es No. Si todos son explícitamente No aplica (AND), el resultado es No determinable. La regla anterior requería todos normales para No.

Las etiquetas se normalizan mediante minúsculas, eliminación de acentos y espacios redundantes. No aplica es un estado explícito; vacío y categoría no reconocida son anomalías diferentes. Conservan la política anterior: sin positivo reconocido quedan No determinable; con positivo reconocido quedan Sí. La hoja Control de calidad registra contadores separados por indicador y tipo de anomalía, incluso en registros con resultado Sí. No se alteran columnas ni etiquetas originales. En 1.0.2, Peso Alto, Alto y Muy Alto aún no estaban incorporados al catálogo positivo; esa limitación quedó resuelta en 1.0.3.

## Versionamiento

1.0.1 → 1.0.2 (patch). El modelo de sexo estimado, reglas positivas, detección ENU y UI se conservan. No se incluyen manuales. El candidato portable requiere revisión de licencias, firma y prueba en Windows limpio antes de distribución institucional.

## Validación ejecutada

- 24/24 pruebas automatizadas aprobadas en Windows nativo; 729 combinaciones de etiquetas verificadas en todas las permutaciones de indicadores (4.050 evaluaciones). El ensayo inicial offscreen falló en redimensionamiento; con el plugin Windows pasó sin cambios de UI.
- Reportes nacionales sintéticos: 121.939 registros, no se alteraron las entradas. Cotejo fila a fila, modalidades, columnas no derivadas (incluido sexo estimado), conciliación de controles y oráculo independiente satisfactorios.
- Mayores (42.237): Sí 11.257 → 11.257; No 29.013 → 30.824; No determinable 1.967 → 156. Única transición: 1.811 de No determinable a No.
- Menores (79.702): Sí 11.626 → 11.626; No 66.920 → 67.459; No determinable 1.156 → 617. Única transición: 539 de No determinable a No.
- Anomalías por indicador: mayores, 361 etiquetas no reconocidas de Talla para Edad; menores, 2.785 de Peso para Edad y 647 de Talla para Edad. Son ocurrencias de indicadores, no necesariamente registros distintos.
- Evidencia agregada: Resultados QA/malnutricion-1.0.2/resumen.json; archivos comparativos y fixtures en esa carpeta (ignorada por Git).

## Portable validado

Compilación limpia con PyInstaller 6.22.3 y Python 3.12.2; inventario aprobado (247 archivos, 112.422.948 bytes incluido manifest). SHA-256 EXE: 63f73d6e388d88e0a7ef8d70a6c60881888416a7a931ee1880b6fd82a32893b2. Modelo aprobado y recursos verificados. Metadatos y UI indican 1.0.2.

Prueba sobre la GUI del EXE numerada: mayores, las 9 combinaciones válidas con sexo estimado activo (5 Sí, 3 No, 1 No determinable); menores, 27 combinaciones sin sexo estimado (19 Sí, 7 No, 1 No determinable). Se compararon integralmente las hojas con salidas del motor fuente y un oráculo independiente; ambas coincidieron. El modelo generó Femenino para el nombre ficticio de prueba. Se completaron ambos ciclos en una misma instancia.

Ruta habitual actualizada: dist/Datara/Datara.exe. Copia versionada: dist/1.0.2/Datara/Datara.exe. Ambas distribuciones tienen el mismo inventario íntegro; la antigua 1.0.0 se preservó en dist/Datara-anterior-1.0.0. La 1.0.1 versionada se conserva. No se realizó commit ni push.

No se realizó una prueba de Windows limpio sin Python instalado ni una captura de tráfico nativo; el funcionamiento local se mantiene por diseño y el paquete no incluye conexiones o servicios añadidos. Firma digital ausente y revisión de licencias institucional pendiente.
