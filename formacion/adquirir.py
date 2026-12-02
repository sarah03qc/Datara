"""Descarga exclusivamente tablas agregadas oficiales de SSA."""
import csv
import io
from pathlib import Path
from urllib.request import urlopen
from lxml import html

CARPETA = Path(__file__).parent

def adquirir():
    filas = []
    for zona,periodos in (("PR",range(2012,2026)),("US",(2000,2010))):
        for periodo in periodos:
            recurso = (f"territory/puertorico{periodo}.html" if zona=="PR"
                       else f"decades/names{periodo}s.html")
            with urlopen("https://www.ssa.gov/oact/babynames/"+recurso, timeout=45) as respuesta:
                doc=html.fromstring(respuesta.read())
            tabla=[]
            for tr in doc.xpath("//tr"):
                c=[" ".join(td.text_content().split()) for td in tr.xpath("./td")]
                if len(c)==5 and c[0].isdigit():
                    tabla.append([zona,periodo,int(c[0]),c[1],int(c[2].replace(",","")),c[3],int(c[4].replace(",",""))])
            n=100 if zona=="PR" else 200
            if [f[2] for f in tabla]!=list(range(1,n+1)):
                raise ValueError("Estructura de ranking incompatible")
            filas.extend(tabla)
    buffer=io.StringIO()
    writer=csv.writer(buffer,lineterminator="\n")
    writer.writerow("fuente periodo rango nombre_m frecuencia_m nombre_f frecuencia_f".split())
    writer.writerows(filas)
    destino=CARPETA/"rangos-ssa.csv"
    destino.with_suffix(".tmp").write_text(buffer.getvalue(),encoding="utf-8")
    destino.with_suffix(".tmp").replace(destino)

if __name__=="__main__":
    adquirir()
