# Datara 1.0.3

Aplicación de escritorio para transformar reportes de evaluación nutricional (ENU) de menores y mayores de cinco años en libros XLSX estructurados. El procesamiento, las reglas y la estimación estadística opcional se ejecutan localmente, sin servicios externos.

## Uso

En Windows x64, ejecutar `Datara 1.0.3 - Instalador.exe`: instala para la cuenta actual, sin permisos de administrador, en `%LOCALAPPDATA%\Programs\Datara`, crea el acceso del menú Inicio (y opcionalmente del escritorio) y registra la desinstalación en Configuración > Aplicaciones. Alternativa portable: extraer la carpeta completa y ejecutar `Datara.exe`. Mantener junto al EXE la carpeta `_internal`, `Licencias` y `manifest.json`. Seleccionar un XLSX compatible, comprobar el grupo detectado y elegir un destino nuevo. El libro contiene Clientes, Modalidades y Control de calidad. Sexo estimado está desactivado por defecto; es una inferencia orientativa, no un dato demográfico confirmado.

## Mantenimiento

Desde la raíz del repositorio, con Python 3.12 x64:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-qa.txt
.\.venv\Scripts\python.exe -m gui
.\.venv\Scripts\python.exe datara.py procesar "entrada.xlsx" "salida.xlsx"
.\.venv\Scripts\python.exe datara.py procesar "entrada.xlsx" "salida-con-sexo.xlsx" --sexo-estimado
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Las dependencias de formación se instalan en un entorno separado con requirements.txt y formacion/requirements.txt. No se requieren para la aplicación.

Compilar únicamente cuando corresponda, desde Windows x64, PowerShell y Python 3.12:

```powershell
.\compilar.ps1 -InstalarDependencias -DirectorioDist dist/nueva
.\verificar-portable.ps1 -Carpeta dist/nueva/Datara
```

El instalador se genera desde la distribución verificada `dist/Datara`, con el compilador .NET Framework incluido en Windows (sin herramientas adicionales):

```powershell
.\empaquetado\instalar.ps1
```

Produce `dist/Datara 1.0.3 - Instalador.exe`. `empaquetado/Datara.iss` es una definición equivalente para Inno Setup, opcional, si se dispone de esa herramienta.

Para ejecución sin red de la compilación, instalar previamente las ruedas autorizadas de requirements-build.txt en .venv-build y omitir -InstalarDependencias. El destino debe ser nuevo. La distribución vigente se verifica con .\verificar-portable.ps1; no necesita regenerarse por cambios de documentación o herramientas excluidas del paquete.

## Estructura

- Motor: datara.py, lectura.py, transformar.py, exportar.py, nombres.py, asociaciones.json y reglas.json.
- gui/: interfaz PySide6 y recursos gráficos.
- empaquetado/: entrada, icono, metadatos, inventario, avisos e instalador.
- formacion/: adquisición explícita de fuentes públicas y reproducción del modelo, separadas de la aplicación.
- tests/ y qa/: regresiones, generación y comprobación de fixtures, mediciones y estrés.
- documentacion/: manuales y evidencia técnica definitiva.

## Documentación

- [Manual técnico (PDF)](documentacion/Manual%20técnico%20-%20Datara%201.0.3.pdf)
- [Manual de usuario (PDF)](documentacion/Manual%20de%20usuario%20-%20Datara%201.0.3.pdf)
- [Informe de auditoría técnica](documentacion/Informe%20de%20auditoría%20técnica%20-%20Datara%201.0.3.md)
- [Trazabilidad y reproducción del modelo](documentacion/Trazabilidad%20y%20reproducción%20del%20modelo.md)
- [Avisos de terceros](empaquetado/avisos.md)
- [Registro de cambios](CHANGELOG.md)

## Privacidad y distribución

Conservar entradas y salidas en almacenamiento local autorizado, evitar carpetas sincronizadas y utilizar permisos restringidos. Datara no cifra los libros. Las acciones Abrir archivo y Abrir carpeta delegan al sistema operativo; la sincronización y red de aplicaciones externas no son controladas por Datara.

La versión 1.0.3 está funcionalmente validada. La distribución institucional permanece condicionada a cierre de licencias, revisión de seguridad, prueba de conectividad y Windows limpio, y aprobación institucional. No existe una licencia propia de redistribución del código declarada en este repositorio.
