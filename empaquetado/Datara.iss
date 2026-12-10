[Setup]
AppId={{A31C63DA-4158-43B2-AAD4-96C8B089A103}
AppName=Datara
AppVersion=1.0.3
DefaultDirName={localappdata}\Programs\Datara
DefaultGroupName=Datara
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
OutputDir=..\dist
OutputBaseFilename=Datara 1.0.3 - Instalador
SetupIconFile=..\gui\recursos\datara.ico
UninstallDisplayIcon={app}\Datara.exe
Compression=lzma2
SolidCompression=yes
DisableProgramGroupPage=yes
[Languages]
Name: "spanish"; MessagesFile: "compiler:Languages\Spanish.isl"
[Tasks]
Name: "desktopicon"; Description: "Crear acceso directo en el escritorio"
[Files]
Source: "..\dist\Datara\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs
[Icons]
Name: "{userprograms}\Datara"; Filename: "{app}\Datara.exe"
Name: "{userdesktop}\Datara"; Filename: "{app}\Datara.exe"; Tasks: desktopicon
[Run]
Filename: "{app}\Datara.exe"; Description: "Ejecutar Datara"; Flags: nowait postinstall skipifsilent
