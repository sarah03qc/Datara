[CmdletBinding()]
param([string]$Carpeta = (Join-Path $PSScriptRoot 'dist\Datara'))
$ErrorActionPreference = 'Stop'
$root = (Resolve-Path -LiteralPath $Carpeta).Path
$manifest = Get-Content -LiteralPath (Join-Path $root 'manifest.json') -Raw -Encoding UTF8 | ConvertFrom-Json
$expected = @($manifest.archivos.PSObject.Properties)
$actual = @(Get-ChildItem -LiteralPath $root -Recurse -File | Where-Object { $_.FullName -ne (Join-Path $root 'manifest.json') })
if ($expected.Count -ne $actual.Count) { throw 'Cantidad de archivos distinta al inventario.' }
foreach ($entry in $expected) {
    $p = [IO.Path]::GetFullPath((Join-Path $root $entry.Name))
    if (-not $p.StartsWith($root.TrimEnd('\')+'\',[StringComparison]::OrdinalIgnoreCase)) { throw 'Ruta fuera de la distribución.' }
    if ((Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash -ne $entry.Value) { throw 'Huella distinta al inventario.' }
}
$exe = Join-Path $root 'Datara.exe'
$bytes = [IO.File]::ReadAllBytes($exe)
if ([BitConverter]::ToUInt16($bytes,0) -ne 0x5a4d) { throw 'No es un ejecutable PE.' }
$offset = [BitConverter]::ToInt32($bytes,60)
if ([BitConverter]::ToUInt32($bytes,$offset) -ne 0x4550 -or [BitConverter]::ToUInt16($bytes,$offset+4) -ne 0x8664) { throw 'El ejecutable no es Windows x64.' }
if ($manifest.modelo_sha256 -ne '8c5f2dee26e6b836562e1295853a8216e5aefd3304f64430e0cb9fb4bd75fbbc') { throw 'Modelo distinto al aprobado.' }
if ((Get-FileHash -LiteralPath (Join-Path $root '_internal\asociaciones.json')).Hash -ne $manifest.modelo_sha256) { throw 'Modelo distribuido inválido.' }
[PSCustomObject]@{ Estado='Inventario aprobado'; Archivos=$actual.Count; Bytes=($actual | Measure-Object Length -Sum).Sum + (Get-Item -LiteralPath (Join-Path $root 'manifest.json')).Length; SHA256=(Get-FileHash -LiteralPath $exe).Hash; ModeloSHA256=$manifest.modelo_sha256; Arquitectura='x64'; Firma=(Get-AuthenticodeSignature -LiteralPath $exe).Status }
