# Datara 1.0.0 — compilación portable para Windows

**Actualización:** la configuración de compilación prepara el candidato 1.0.3; consulte `Correccion-definitiva-malnutricion.md`. Use `.\compilar.ps1 -DirectorioDist dist/1.0.3` para una compilación limpia sin sobrescribir candidatos anteriores. Las notas históricas de compilación 1.0.0 se preservan abajo.

## Estado de entrega

QA integral aprobado para el alcance nacional y hasta 250.000 registros; véase `QA-integral.md` (se mantiene intacto). Sin empaquetado probado aún: PyInstaller no está instalado en el entorno de desarrollo y `pip install --no-index PyInstaller==6.17.0` no encontró una distribución local. La red del entorno no permite descargar desde PyPI. Se prepara la configuración para PyInstaller 6.22.3 y hooks 2026.10, que deberán instalarse localmente. No se afirma que exista Datara.exe ni se inventan su tamaño, huella o resultados de ejecución. El ICO real fue generado y leído con siete resoluciones, de 16 a 256 px.

## Compilación local

Windows x64, Python 3.12 x64; desde la raíz en PowerShell (no necesita elevación):

```powershell
.\compilar.ps1 -InstalarDependencias
```

La primera ejecución crea `.venv-build` e instala las versiones fijadas de `requirements-build.txt`; se utiliza PySide6 Essentials en lugar de los complementos completos. La red se utiliza únicamente al adquirir herramientas de compilación, no en Datara. En un entorno sin red, proveer previamente las ruedas autorizadas mediante pip `--no-index --find-links <carpeta-de-ruedas>` en esa venv. Posteriormente ` .\compilar.ps1` reutiliza el entorno. No desactivar la política de ejecución de scripts: si esta lo bloquea, ejecutar los comandos individuales siguientes desde una terminal autorizada:

```powershell
python -m venv .venv-build
.\.venv-build\Scripts\python.exe -m pip install -r requirements-build.txt
.\.venv-build\Scripts\python.exe empaquetado\icono.py
.\.venv-build\Scripts\python.exe -m PyInstaller --clean --noconfirm Datara.spec
.\.venv-build\Scripts\python.exe empaquetado\inventario.py dist\Datara
```

Los comandos individuales no protegen un destino existente: usar solo si `dist\Datara` no existe. El script principal sí rechaza un destino existente. Configuración reproducible y versiones directas fijadas; las versiones transitivas realmente instaladas se registran en manifest.json, sin afirmar equivalencia binaria byte a byte entre compilaciones. Para reproducir una construcción concreta conservar el inventario, ruedas y versión exacta de Python/Windows.

## Distribución esperada

```
dist/Datara/
  Datara.exe
  _internal/
    asociaciones.json
    reglas.json
    gui/recursos/*.svg, datara.ico
    Python, bibliotecas Qt y plugins de plataforma/imagen
  Licencias/
  manifest.json
```

Transferir la carpeta completa; no separar el EXE de `_internal`. `Path(__file__)` ya resuelve los recursos en desarrollo y en PyInstaller con la misma estructura relativa (https://pyinstaller.org/en/stable/runtime-information.html). Se usa `onedir` para evitar extracción del programa a temporales al iniciar y conservar bibliotecas Qt reemplazables. El punto de entrada absoluto `empaquetado/inicio.py` llama a la GUI existente. La única adaptación del motor es importar el generador sintético únicamente si se invoca el comando CLI de desarrollo, para excluirlo del paquete GUI; no altera la transformación. La ventana utiliza el mismo logo SVG; el ejecutable incorpora el ICO y metadatos 1.0.0, sin consola ni elevación.

La auditoría comprueba SHA-256 del JSON y reglas, SVG/ICO, plugins qwindows y SVG, exclusiones de datasets, archivos Excel y librerías ML, tamaño y hash de cada archivo. El modelo aprobado tiene SHA-256 `8c5f2dee26e6b836562e1295853a8216e5aefd3304f64430e0cb9fb4bd75fbbc`. Se excluyen datos institucionales, formación, modelos históricos, QA, numpy/scipy/sklearn, complementos WebEngine/QML/PDF y herramientas de desarrollo. `base_library.zip` es parte del runtime Python y no un dataset. Verificar también el listado de módulos de PyInstaller antes de aprobar el paquete.

## Validación del candidato (pendiente de compilación)

1. Inspeccionar `dist\Datara\manifest.json`, ejecutar `.\verificar-portable.ps1 -Carpeta dist\Datara` (también funciona sin Python, antes y después de mover/usar la carpeta), `Get-Item dist\Datara\Datara.exe | Select-Object -ExpandProperty VersionInfo` y `Get-AuthenticodeSignature dist\Datara\Datara.exe`. Confirmar arquitectura x64, modelo y reglas; verificar el ICO Explorer/barra de tareas y que no aparezca consola. El inventario detecta archivos modificados, faltantes o añadidos y mide el tamaño total incluido el manifest; no sustituye una firma digital.
2. Copiar la carpeta completa a una ubicación nueva con tildes y espacios fuera del árbol del código, p. ej. `C:\Users\Public\Datara prueba á` en una máquina de prueba (preferiblemente una carpeta privada de la cuenta estándar). Iniciar EXE desde un directorio de trabajo distinto; desconectar red en entorno de prueba autorizado, sin desactivar controles de seguridad. Comprobar diálogo nativo, arrastre, guardar en una carpeta privada y no escribir dentro de la distribución. Contrastar manifest antes y después.
3. Ejecutar ambos formatos con/sin opción de sexo mediante GUI usando los reportes sintéticos locales autorizados. Guardar en `Resultados QA\portable`, no en la distribución. Comparar semánticamente todas las hojas con `python -m qa.worker comparar <salida-portable.xlsx> <salida-GUI-previa.xlsx> <resultado.json> --registros 1` desde el repositorio (las rutas son argumentos entre comillas). Usar las salidas GUI anteriores de QA-ENU-01 a 04. Verificar que el ejecutable no requiere fuentes del repositorio.
4. Usar una única instancia para mayores con opción, menores sin opción y mayores con opción; comprobar cierre protegido, reintento después de fallo, no sobrescritura, memoria privada y handles antes/después de cada ciclo, hilos y temporales. `Get-Process Datara | Select-Object Id,WorkingSet64,PrivateMemorySize64,HandleCount,CPU`; mantener observación de respuesta de interfaz. Verificar que no queden temporales en el directorio de destino ni en TEMP tras error controlado. Abrupto: únicamente con fixture completamente ficticio y TEMP separado; no garantizar limpieza después de apagado forzado.
5. Inspección de red nativa con `resmon.exe`, pestaña Red, filtrando Datara durante inicio y ciclos. Complementar con `Get-NetTCPConnection -OwningProcess (Get-Process Datara).Id` y `Get-NetUDPEndpoint -OwningProcess (Get-Process Datara).Id` cuando haya un solo proceso Datara. Si se requiere evidencia de conexiones efímeras, TI debe realizar trazado de eventos/paquetes por PID autorizado. La inspección Python previa no certifica red nativa.
6. Completar los casos físicos pendientes del QA: archivos cifrados, bloqueados, permisos reales, resolución/escalado de Windows, diálogos y apertura de archivos; usando datos ficticios. Repetir arranque y procesamiento de ambos formatos con/sin opción en Windows limpio x64 sin Python ni PySide6 instalados y bajo cuenta estándar. Registrar versión Windows, tiempos, RAM, resultados, incidencias. No se declara aprobado hasta ejecución real.

## Licencias y firma

Ver `empaquetado/avisos.md`. La compilación recopila los textos/avisos disponibles en las ruedas y metadatos instalados. En el entorno inspeccionado los metadatos de PySide6 Essentials/shiboken6 ofrecen LGPL/GPL, pero los únicos archivos de licencia de las ruedas detectados son `LicenseRef-Qt-Commercial.txt`; no presume licencia comercial ni que el cumplimiento esté completo. Conseguir textos completos LGPL/GPL, fuentes correspondientes y avisos de Qt y dependencias de las versiones concretamente redistribuidas antes de distribución institucional. Revisar atribuciones y condiciones de los datos agregados, incluyendo las licencias indicadas en Sprint 2.1. La distribución es candidato interno mientras no se acredite cumplimiento.

No se dispone de certificado de firma; el script no firma. Verificar el estado real con Authenticode después de generar. Un ejecutable sin firma o reputación puede generar advertencias SmartScreen (https://learn.microsoft.com/windows/apps/package-and-deploy/smartscreen-reputation). No desactivar SmartScreen, Defender ni controles de ejecución; solicitar autorización UTIC y firma institucional si corresponde.

## Entrega y estado

Código, icono, configuración y avisos listos para revisión; `dist`, `build`, `.venv-build`, ejecutables y datos privados ignorados. No publicar ni realizar commit. La distribución autónoma, tamaño real, SHA-256 ejecutable, firma, comportamiento portable y validación Windows limpio permanecen pendientes hasta ejecutar la compilación y las comprobaciones sobre el candidato.

### Comprobaciones ejecutadas en el entorno de desarrollo

- Compilación sintáctica de los módulos, punto de entrada y archivo spec: aprobada; análisis sintáctico PowerShell de ambos scripts: aprobado.
- Regresión de modelo y formatos ENU (`python -m unittest discover -s tests -p test_regresion_modelo.py -v`): 2/2 aprobadas (2,593 s), incluyendo ambos formatos y opción sexo. No se repitió QA nacional.
- ICO generado desde SVG: 15.749 bytes, resoluciones 16/24/32/48/64/128/256 confirmadas mediante lector independiente; SHA-256 `ff857b60ba4caf19e8fce348565ac2b696511261e4b90923846a86176b84c428`.
- SHA-256 del modelo fuente coincide con el aprobado. No hay ejecutable generado; su huella, tamaño, metadatos PE, firma y funcionamiento autónomo quedan pendientes. Exclusiones Git verificadas; ningún XLSX o EXE rastreado.
