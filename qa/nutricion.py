"""Perfil agregado y verificación nacional independiente; no muestra identidades."""
import argparse
from collections import Counter
from datetime import datetime
import itertools,json,re,unicodedata
from pathlib import Path
from zipfile import ZipFile
from lxml import etree
from openpyxl import load_workbook

ROOT=Path(__file__).resolve().parents[1]
IND=('Peso para Edad','Peso para Talla','Talla para Edad','IMC para Peso')
# Oráculo explícito e independiente de transformar.py y reglas.json.
POS=({'bajo peso','bajo peso severo','peso alto'},{'desnutricion','desnutricion severa','sobrepeso','obesidad'},{'baja talla','baja talla severa','alto','muy alto'},{'desnutricion','desnutricion severa','sobrepeso','obesidad'})
def normal(v):
    if v is None:return ''
    if not isinstance(v,str):return None
    return re.sub(r'\s+',' ',''.join(c for c in unicodedata.normalize('NFKD',v.lower()) if unicodedata.category(c)!='Mn')).strip()
def esperado(vals,indices):
    estados=[normal(vals[i]) for i in indices]
    positivos=sum(x in POS[i] for i,x in zip(indices,estados))
    return ('Sí' if positivos else 'No' if 'normal' in estados and all(x in ('normal','no aplica','') for x in estados) else 'No determinable'),positivos

def perfil(archivo,indices):
    # Salidas QA previas cotejadas íntegramente con fuente; solo lee columnas K:O.
    frecuencia=[Counter() for _ in IND];antes=Counter();despues=Counter();pendientes=Counter();multi=0
    with ZipFile(archivo) as z,z.open('xl/worksheets/sheet1.xml') as f:
        for _,row in etree.iterparse(f,events=('end',),tag='{*}row',resolve_entities=False,no_network=True):
            if row.get('r')!='1':
                campos={}
                for c in row:
                    col=re.match(r'[A-Z]+',c.get('r',''))
                    if col and col.group() in 'K L M N O'.split():campos[col.group()]=''.join(c.itertext())
                vals=[campos.get(c) or None for c in 'KLMN'];old=campos.get('O');antes[old]+=1
                out,n=esperado(vals,indices);despues[out]+=1;multi+=n>1
                for i in indices:frecuencia[i][vals[i] or '(vacío)']+=1
                if out=='No determinable':pendientes[tuple(vals[i] or '(vacío)' for i in indices)]+=1
            row.clear()
            while row.getprevious() is not None:del row.getparent()[0]
    return {'antes':dict(antes),'despues_esperado':dict(despues),'multiples_positivos':multi,'frecuencias':{IND[i]:dict(frecuencia[i]) for i in indices},'combinaciones_no_determinables':[{'valores':k,'cantidad':v} for k,v in pendientes.most_common()]}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archivo",type=Path,help="Salida ENU ficticia procesada por Datara")
    parser.add_argument("--grupo",choices=("mayores","menores"),required=True)
    args=parser.parse_args()
    indices=(2,3) if args.grupo=="mayores" else (0,1,2)
    r=perfil(args.archivo,indices)
    assert r["antes"]==r["despues_esperado"], "Clasificación no coincide con oráculo"
    print(json.dumps(r,ensure_ascii=False,indent=2))


if __name__=="__main__":
    main()
