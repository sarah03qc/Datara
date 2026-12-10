"""Audita el candidato y recopila avisos locales sin acceder a la red."""
import hashlib
import importlib.metadata as md
import json
from pathlib import Path
import shutil
import sys

ROOT=Path(__file__).resolve().parents[1]
dist=Path(sys.argv[1]).resolve()
approved='8c5f2dee26e6b836562e1295853a8216e5aefd3304f64430e0cb9fb4bd75fbbc'
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()

exe=dist/'Datara.exe';assert exe.is_file()
inside=dist/'_internal'
assert sha(inside/'asociaciones.json')==sha(ROOT/'asociaciones.json')==approved
assert sha(inside/'reglas.json')==sha(ROOT/'reglas.json')
for p in (ROOT/'gui'/'recursos').glob('*'):
    if p.suffix in ('.svg','.ico'):assert sha(inside/'gui'/'recursos'/p.name)==sha(p)
assert any(inside.rglob('qwindows.dll'))
assert any(inside.rglob('qsvg.dll')) or any(inside.rglob('qsvgicon.dll'))
for p in inside.rglob('*'):
    assert not any(k in p.name.lower() for k in ('numpy','sklearn','scipy','qt6webengine','qt6qml'))
    assert p.suffix.lower() not in ('.xlsx','.xls','.csv','.tmp')
    assert p.suffix.lower()!='.zip' or p.name=='base_library.zip'
lic=dist/'Licencias';lic.mkdir(exist_ok=True)
shutil.copyfile(ROOT/'empaquetado'/'avisos.md',lic/'Avisos.md')
for n in ('PySide6-Essentials','shiboken6','openpyxl','et-xmlfile','lxml','defusedxml','PyInstaller'):
    d=md.distribution(n);target=lic/n;target.mkdir(exist_ok=True)
    (target/'METADATA.txt').write_text(d.read_text('METADATA') or '',encoding='utf8')
    for f in d.files or []:
        if f.name.lower().startswith(('license','licence','copying','notice','authors','copyright')) and d.locate_file(f).is_file():
            shutil.copyfile(d.locate_file(f),target/f.name)
for p in (Path(sys.base_prefix)/'LICENSE.txt',Path(sys.base_prefix)/'LICENSE'):
    if p.is_file():shutil.copyfile(p,lic/'Python-LICENSE.txt');break
manifest={'version':'1.0.3','exe_sha256':sha(exe),'modelo_sha256':sha(inside/'asociaciones.json'),
          'reglas_sha256':sha(inside/'reglas.json'),'bytes_distribucion_sin_manifest':sum(p.stat().st_size for p in dist.rglob('*') if p.is_file() and p.name!='manifest.json'),
          'entorno_build':{d.metadata['Name']:d.version for d in md.distributions() if d.metadata['Name']},
          'archivos':{str(p.relative_to(dist)).replace('\\','/'):sha(p) for p in sorted(dist.rglob('*')) if p.is_file() and p.name!='manifest.json'},
          'licencias':'Candidato interno: revisión de textos y fuentes correspondientes pendiente'}
(dist/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf8')
print('Modelo verificado; bytes distribución:',manifest['bytes_distribucion_sin_manifest'])
print('SHA-256 ejecutable:',manifest['exe_sha256'])
