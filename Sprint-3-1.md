# Datara · Sprint 3.1

## Objetivo y referencia

Primera implementación de la interfaz de escritorio con PySide6. La referencia visual aprobada es «Interfaz Datara para procesar reportes Excel.png», con isotipo de matriz teal, cabecera compacta, zona de carga centrada, opción inferior y pie discreto. La propuesta usa una ventana inicial de 960 × 720 unidades independientes de dispositivo, barra de título nativa de Windows, layout adaptable y desplazamiento vertical cuando la altura disponible es reducida.

La referencia se inspeccionó localmente. La implementación todavía requiere cotejo visual real en Qt antes de aprobar su fidelidad.

## Inicio

Desde la raíz del repositorio en PowerShell con Python 3.12:

```powershell
python -m pip install -r requirements.txt
python -m gui
```

PySide6 se instala una sola vez. Durante la ejecución todos los recursos y procesamiento son locales. Se selecciona una fuente instalada (Inter, Segoe UI Variable o Segoe UI) sin descargar tipografías.

## Estructura

| Archivo | Responsabilidad |
|---|---|
| gui/__main__.py | QApplication y arranque |
| gui/__init__.py | Versión única de la aplicación (1.0.0) |
| gui/tema.py | Tokens, estilo, tipografía y carga de SVG |
| gui/componentes.py | Zona de carga con estados, interruptor, controles e iconos |
| gui/ventana.py | Layout, diálogos nativos, selección, estado de trabajo y apertura del resultado |
| gui/trabajo.py | Adaptación de Reporte y datara.ejecutar a señales Qt y mensajes de error |
| gui/recursos/ | SVG vectoriales locales de identidad e iconografía |
| tests/test_gui.py | Pruebas Qt con XLSX ficticios generados al vuelo |

## Flujo y contrato

Se valida un único XLSX mediante Reporte, que verifica estructura, encabezados y rangos combinados y detecta menores/mayores. Se comprueba la existencia de un primer registro lógico; el procesamiento completo valida el resto de los registros mediante el motor existente. Tanto la validación como la transformación se ejecutan en un QObject trasladado a QThread. Las señales de éxito, fallo y terminación actualizan la ventana desde su hilo principal. El progreso indeterminado describe la actividad real, dado que el motor no publica porcentajes.

El interruptor está apagado inicialmente. Activarlo usa el modelo local aprobado y los umbrales predeterminados, sin controles de configuración. El archivo elegido se mantiene en lectura. El diálogo Guardar propone el nombre con sufijo «- procesado». Un destino existente o igual al origen se rechaza y el motor conserva su protección de escritura.

Se muestran estados de selección, validación, procesamiento, éxito y error. Durante el trabajo se deshabilitan las acciones que podrían modificar la entrada o provocar procesamiento concurrente. Se espera la terminación antes de cerrar. Los mensajes no contienen trazas, identidad de beneficiarios ni valores de celdas. La interfaz no registra historiales. Las acciones Abrir archivo y Abrir carpeta usan el mecanismo local de Windows.

## Comprobación de la interfaz

```powershell
python -m unittest discover -s tests -v
$env:DATARA_CAPTURAS = "capturas"
python -m unittest discover -s tests -p "test_gui.py" -v
$env:QT_SCALE_FACTOR = "1.25"
python -m unittest discover -s tests -p "test_gui.py" -v
Remove-Item Env:QT_SCALE_FACTOR
Remove-Item Env:DATARA_CAPTURAS
```

En Windows las pruebas Qt usan la plataforma nativa para utilizar las fuentes del sistema. Pueden generar capturas PNG reales de los estados inicial, archivo seleccionado, error, trabajo y éxito mediante DATARA_CAPTURAS. Para ver la ventana nativa, ejecutar `python -m gui`. Los reportes de prueba se construyen con datos ficticios en una carpeta temporal.

En el entorno de implementación se verificó la compilación sintáctica y pasaron las dos pruebas de regresión del motor y modelo (ambos formatos ENU). PySide6 no estaba disponible y el intento de instalarlo desde pip falló con «No matching distribution found». Las pruebas Qt quedaron omitidas de manera explícita y el arranque devolvió ModuleNotFoundError. Se requiere instalar la dependencia en un entorno local con acceso a los paquetes para ejecutar las pruebas gráficas y generar capturas. No se ha declarado conformidad visual ni se han generado instaladores.

El hash del JSON aprobado permanece 8c5f2dee26e6b836562e1295853a8216e5aefd3304f64430e0cb9fb4bd75fbbc. Las reglas nutricionales, el contrato de la CLI y la estructura del motor se conservaron. La estimación representa una asociación estadística de nombres de pila, no determina el sexo o género real de la persona y sigue sin validación específica para Costa Rica.

La primera prueba se completó con el plugin Windows. La ejecución automatizada posterior fue interrumpida por la revisión del entorno al detectar telemetría externa de Visual Studio. La suite local utiliza el plugin Windows por defecto y mantiene el bucle de eventos activo mientras espera al hilo.
