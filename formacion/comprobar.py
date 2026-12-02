"""Ejecutar con python -m formacion.comprobar. Requiere los XLSX locales de desarrollo."""
import subprocess
import sys
import tempfile
from itertools import zip_longest
from pathlib import Path
from time import perf_counter
import psutil
from openpyxl import load_workbook
from nombres import clasificador

def procesar(origen,salida,enriquecer):
    cmd=[sys.executable,"datara.py","procesar",str(origen),str(salida)]
    inicio=perf_counter()
    with subprocess.Popen(cmd+(["--sexo-estimado"] if enriquecer else []),stdout=subprocess.DEVNULL) as process:
        p=psutil.Process(process.pid)
        peak=0
        while process.poll() is None:
            try:
                info=p.memory_info()
                peak=max(peak,getattr(info,"peak_wset",info.rss))
                process.wait(timeout=.2)
            except subprocess.TimeoutExpired:
                continue
            except psutil.NoSuchProcess:
                break
        if process.wait(): raise RuntimeError("Falló el procesamiento")
    return round(perf_counter()-inicio,2),round(peak/2**20,2)

def comparar(base,otro,total):
    libros=[load_workbook(p,read_only=True) for p in (base,otro)]
    try:
        assert libros[0].sheetnames==libros[1].sheetnames==["Clientes","Modalidades","Control de calidad"]
        for indice,hojas in enumerate(zip(*(l.worksheets for l in libros))):
            filas=[h.iter_rows(values_only=True) for h in hojas]
            for n,(a,b) in enumerate(zip_longest(*filas),1):
                assert a is not None and b is not None
                if indice==0:
                    # openpyxl omite celdas vacías al final en modo de solo lectura.
                    assert a+(None,)*(16-len(a))==b[:-1]
                    assert b[-1] in ({"Sexo estimado"} if n==1 else {"Indefinido","Masculino","Femenino"})
                else: assert a==b
            if indice==0: assert n==total+1
    finally:
        for l in libros: l.close()

if __name__=="__main__":
    resolver=clasificador()
    assert all(resolver(x)=="Indefinido" for x in (None,""," A ","?","123","Pérez, Ana"))
    with tempfile.TemporaryDirectory() as temp:
        for grupo,total in (("mayores",42237),("menores",79702)):
            origen=Path("privado")/(grupo+"-desarrollo.xlsx")
            base=Path(temp)/(grupo+".xlsx")
            salida=Path("privado")/(grupo+"-sexo-estimado.xlsx")
            if salida.exists():
                salida=Path(temp)/salida.name
            sin=procesar(origen,base,False)
            con=procesar(origen,salida,True)
            comparar(base,salida,total)
            comparar(Path("privado")/(grupo+"-limpio.xlsx"),salida,total)
            print(grupo,total,"base s/MiB",sin,"activo s/MiB",con,flush=True)
