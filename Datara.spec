# -*- mode: python ; coding: utf-8 -*-
from pathlib import Path

root = Path(SPECPATH)
a = Analysis(
    [str(root / 'empaquetado' / 'inicio.py')],
    pathex=[str(root)],
    binaries=[],
    datas=[(str(root / 'asociaciones.json'), '.'),
           (str(root / 'reglas.json'), '.'),
           (str(root / 'gui' / 'recursos' / '*.svg'), 'gui/recursos'),
           (str(root / 'gui' / 'recursos' / 'datara.ico'), 'gui/recursos')],
    hiddenimports=['PySide6.QtSvg'],
    excludes=['numpy', 'scipy', 'sklearn', 'pandas', 'matplotlib', 'PIL',
              'PySide6.QtWebEngineCore', 'PySide6.QtWebEngineWidgets',
              'PySide6.QtQml', 'PySide6.QtQuick', 'PySide6.QtPdf',
              'PySide6.QtNetwork', 'formacion', 'sinteticos', 'qa', 'tests', 'pytest', 'tkinter'],
    noarchive=False,
)
pyz = PYZ(a.pure)
exe = EXE(pyz, a.scripts, [], exclude_binaries=True, name='Datara',
          debug=False, strip=False, upx=False, console=False,
          icon=str(root / 'gui' / 'recursos' / 'datara.ico'),
          version=str(root / 'empaquetado' / 'version.txt'),
          uac_admin=False, uac_uiaccess=False)
coll = COLLECT(exe, a.binaries, a.datas, strip=False, upx=False, name='Datara')
