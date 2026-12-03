"""Reporte de estrés creado desde cero, con XML secuencial y modalidades múltiples."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from xml.sax.saxutils import escape
import tempfile
from openpyxl import Workbook
from openpyxl.utils import get_column_letter
from lectura import BASE, IND, MOD
from sinteticos import ficticio
import random

def crear(ruta, n, grupo="Menores"):
    if n<=0 or 2+n+n//4>1048576:
        raise ValueError("Límite de filas de Excel.")
    indicadores=IND[:3] if grupo=="Menores" else IND[2:]
    with tempfile.TemporaryDirectory(dir=ruta.parent) as tmp:
        plantilla=Path(tmp)/"base.xlsx"
        w=Workbook()
        w.save(plantilla)
        with ZipFile(plantilla) as base, ZipFile(ruta,"x",ZIP_DEFLATED) as out:
            for info in base.infolist():
                if info.filename!="xl/worksheets/sheet1.xml":
                    out.writestr(info,base.read(info))
            with out.open("xl/worksheets/sheet1.xml","w",force_zip64=True) as f:
                def write(s):f.write(s.encode("utf8"))
                def fila(r,values):
                    cells=[]
                    for i,v in values.items():
                        if v is not None:
                            cells.append(f'<c r="{get_column_letter(i)}{r}" t="inlineStr"><is><t>{escape(str(v))}</t></is></c>')
                    write(f'<row r="{r}">'+''.join(cells)+'</row>')
                write('<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><sheetData>')
                # E/F/I/J/K/L/M, indicadores N.. y modalidad a continuación.
                colbase=(5,6,9,10,11,12,13)
                mod=14+len(indicadores)
                fila(1,{**dict(zip(colbase,BASE)),14:"Indicadores",mod:MOD})
                fila(2,{14+i:v for i,v in enumerate(indicadores)})
                rng=random.Random(137)
                r=3
                for i in range(1,n+1):
                    nombre,*_=ficticio(rng)
                    values=dict(zip(colbase,("Región ficticia","Oficina ficticia","Centro ficticio",nombre,
                                             f"STRESS-{i:07}", "4 años" if grupo=="Menores" else "6 años","2026-01-01")))
                    values.update({14+j:"Normal" for j in range(len(indicadores))})
                    values[mod]="Modalidad A"
                    fila(r,values)
                    if i%4==0:
                        r+=1
                        fila(r,{mod:"Modalidad B"})
                    r+=1
                write('</sheetData><mergeCells>')
                r=3
                for i in range(1,n+1):
                    end=r+(i%4==0)
                    write(f'<mergeCell ref="F{r}:H{end}"/>')
                    r=end+1
                write('</mergeCells></worksheet>')
