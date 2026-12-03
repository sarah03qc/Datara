[CmdletBinding()]
param([switch]$InstalarDependencias,[string]$DirectorioDist='dist')
$ErrorActionPreference = 'Stop'
$root = $PSScriptRoot
Push-Location -LiteralPath $root
try {
    $distRoot = [IO.Path]::GetFullPath((Join-Path $root $DirectorioDist))
    $distBase = [IO.Path]::GetFullPath((Join-Path $root 'dist'))
    if ($distRoot -ne $distBase -and -not $distRoot.StartsWith($distBase+'\',[StringComparison]::OrdinalIgnoreCase)) { throw 'El directorio debe estar dentro de dist.' }
    $destino = Join-Path $distRoot 'Datara'
    if (Test-Path -LiteralPath $destino) { throw 'Ya existe la distribución indicada. Seleccione un directorio nuevo.' }
    $venv = Join-Path $root '.venv-build'
    $py = Join-Path $venv 'Scripts\python.exe'
    if (-not (Test-Path -LiteralPath $py)) {
        python -m venv $venv
        if ($LASTEXITCODE -ne 0) { throw 'No pudo crearse el entorno de compilación.' }
    }
    & $py -c "import sys,struct; assert sys.platform=='win32' and sys.version_info[:2]==(3,12) and struct.calcsize('P')==8"
    if ($LASTEXITCODE -ne 0) { throw 'Se requiere Python 3.12 Windows x64.' }
    if ($InstalarDependencias) {
        & $py -m pip install -r requirements-build.txt
        if ($LASTEXITCODE -ne 0) { throw 'No se pudieron instalar las dependencias de compilación.' }
    }
    & $py -m pip check
    if ($LASTEXITCODE -ne 0) { throw 'Dependencias incompatibles.' }
    & $py -c "import importlib.metadata as m; from pathlib import Path; assert all(m.version(n)==v for n,v in (s.split('==') for s in Path('requirements-build.txt').read_text().splitlines() if '==' in s))"
    if ($LASTEXITCODE -ne 0) { throw 'Versiones no coinciden. Use -InstalarDependencias.' }
    & $py empaquetado/icono.py
    if ($LASTEXITCODE -ne 0) { throw 'No se pudo generar el icono.' }
    & $py -m PyInstaller --clean --noconfirm --distpath $distRoot Datara.spec
    if ($LASTEXITCODE -ne 0) { throw 'PyInstaller falló.' }
    & $py empaquetado/inventario.py $destino
    if ($LASTEXITCODE -ne 0) { throw 'La auditoría del candidato falló; no distribuir.' }
    $exe = Join-Path $destino 'Datara.exe'
    $version = (Get-Item -LiteralPath $exe).VersionInfo
    if ($version.ProductName -ne 'Datara' -or $version.ProductVersion -ne '1.0.1') { throw 'Metadatos de versión incorrectos.' }
    Get-AuthenticodeSignature -LiteralPath $exe | Select-Object Status,StatusMessage
    $version | Select-Object ProductName,ProductVersion,FileDescription,FileVersion
    & (Join-Path $root 'verificar-portable.ps1') -Carpeta $destino
    Write-Output "Candidato portable: $destino"
    Write-Output 'No distribuir hasta validar licencias, seguridad y Windows limpio.'
} finally { Pop-Location }
