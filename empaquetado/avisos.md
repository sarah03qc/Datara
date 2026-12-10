# Datara 1.0.3 — avisos de terceros (uso local individual)

Datara no afirma titularidad institucional, firma digital ni certificación UTIC.

## Componentes de ejecución

| Componente | Licencia declarada en la versión de compilación |
|---|---|
| CPython 3.12 | Python Software Foundation License y avisos de componentes incluidos |
| PySide6 Essentials / shiboken6 6.12.1 | LGPL-3.0 / GPL según metadatos del paquete comunitario; alternativa comercial con licencia correspondiente |
| Qt 6.12.1 | LGPL/GPL o comercial según módulos y componentes; revisar avisos específicos |
| openpyxl 3.1.5 | MIT |
| et-xmlfile 2.0.0 | MIT |
| lxml 6.1.1 | BSD-3-Clause y avisos libxml2/libxslt |
| defusedxml 0.7.1 | PSFL |
| PyInstaller 6.22.3 | GPL con excepción para distribuir aplicaciones generadas; revisar bootloader y avisos |

Los textos presentes en el entorno de build se copian en `Licencias/` por el script. Los metadatos no sustituyen los textos completos. El cierre para uso local individual no acredita autorización de redistribución a terceros. Antes de redistribuir, completar obligaciones de licencias y fuentes correspondientes. Para LGPL, conservar bibliotecas compartidas reemplazables, avisos y derechos de modificación/reemplazo y proporcionar el código fuente correspondiente de las versiones redistribuidas conforme a las condiciones aplicables. No asumir una licencia comercial. Revisar también los componentes Qt de terceros y el runtime de Microsoft que efectivamente se incluya.

Referencias oficiales: https://doc.qt.io/qt-6/licensing.html ; https://doc.qt.io/qtforpython-6/licenses.html ; https://doc.qt.io/qtforpython-6/overviews/qtdoc-lgpl.html ; https://pyinstaller.org/en/stable/license.html ; https://docs.python.org/3/license.html .

## Modelo local y datos de origen

El artefacto `asociaciones.json` es una elaboración estadística agregada, con normalización, ponderaciones, suavizado, calibración y vetos; no incluye registros individuales. Se conserva su SHA-256 aprobado. El INE España e IBGE Brasil no se utilizaron.

- Registro Civil de Ciudad de México: Nombres registrados, CC BY 4.0. https://datos.cdmx.gob.mx/dataset/nombres-registrados-en-actas-del-registro-civil/resource/7f31d33b-45b2-46c4-8801-22aa0261a6dd
- Intendencia de Montevideo: Partidas de Registro Civil, licencia de datos abiertos del Gobierno de Uruguay. https://catalogodatos.gub.uy/dataset/intendencia-montevideo-partidas-de-registro-civil-de-montevideo1
- RENAPER Argentina: Nombres propios frecuentes por año, sexo y provincia, CC BY 4.0. https://www.datos.gob.ar/dataset/renaper-nombres-propios-argentina
- Social Security Administration, Estados Unidos y Puerto Rico: datos agregados de nombres de solicitudes de tarjetas, obra federal de dominio público según documentación del proyecto. https://www.ssa.gov/oact/babynames/ y https://www.ssa.gov/oact/babynames/territory/

CC BY 4.0: https://creativecommons.org/licenses/by/4.0/ . Atribuciones y transformaciones detalladas en documentacion/Trazabilidad y reproducción del modelo.md. No implica aval de las fuentes. La asociación estadística no determina el sexo o género real y no está validada específicamente en población costarricense. No se redistribuyen archivos de entrenamiento.

## Textos adicionales y procedencia

Se incorporan los textos LICENCE de las ruedas instaladas de openpyxl y et-xmlfile, así como el texto general GPL v3 disponible localmente. LGPL v3: https://www.gnu.org/licenses/lgpl-3.0.html ; fuentes Qt: https://download.qt.io/archive/qt/ ; fuentes PySide/Shiboken: https://code.qt.io/cgit/pyside/pyside-setup.git/ . Estos enlaces no sustituyen una oferta o entrega válida del código correspondiente; no se acredita el cumplimiento integral para redistribución.
