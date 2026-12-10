param([string]$Salida = (Join-Path $PSScriptRoot '..\dist\Datara 1.0.3 - Instalador.exe'))
$ErrorActionPreference='Stop'
$root=(Resolve-Path (Join-Path $PSScriptRoot '..')).Path
$portable=Join-Path $root 'dist\Datara'
& (Join-Path $root 'verificar-portable.ps1') -Carpeta $portable | Out-Host
$csc=Join-Path $env:WINDIR 'Microsoft.NET\Framework64\v4.0.30319\csc.exe'
if(-not (Test-Path -LiteralPath $csc)){throw 'Se requiere compilador .NET Framework x64.'}
$work=Join-Path $root ('build\instalador-1.0.3-'+[Guid]::NewGuid().ToString('N'))
if(Test-Path -LiteralPath $work){throw 'Use un directorio de compilación nuevo o retire previamente el temporal de instalador.'}
New-Item -ItemType Directory -Path $work | Out-Null
$payload=Join-Path $work 'payload.zip'
$files=Join-Path $work 'files.txt'
$uninstall=Join-Path $work 'uninstaller.exe'
Add-Type -AssemblyName System.IO.Compression.FileSystem
[IO.Compression.ZipFile]::CreateFromDirectory($portable,$payload,[IO.Compression.CompressionLevel]::Optimal,$false)
$names=@(Get-ChildItem -LiteralPath $portable -Recurse -File | ForEach-Object {$_.FullName.Substring($portable.Length+1).Replace('\','/')})
[IO.File]::WriteAllLines($files,$names,[Text.Encoding]::UTF8)
$source=Join-Path $PSScriptRoot 'Instalador.cs'
$icon=Join-Path $root 'gui\recursos\datara.ico'
$common=@('/nologo','/target:winexe','/platform:x64','/optimize+','/r:System.Windows.Forms.dll','/r:System.Drawing.dll','/r:Microsoft.CSharp.dll','/r:System.IO.Compression.dll',"/win32icon:$icon","/resource:$files,files")
& $csc @common '/define:UNINSTALL' "/out:$uninstall" $source
if($LASTEXITCODE -ne 0){throw 'Compilación del desinstalador fallida.'}
& $csc @common "/resource:$payload,payload" "/resource:$uninstall,uninstaller" "/out:$Salida" $source
if($LASTEXITCODE -ne 0){throw 'Compilación del instalador fallida.'}
Get-Item -LiteralPath $Salida | Select FullName,Length

