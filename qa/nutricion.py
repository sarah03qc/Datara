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
BASELINE=ROOT/'Resultados QA'/'20261203-114206-348439'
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

def verificar(entrada,old,new,indices,cantidad):
    from lectura import Reporte
    rep=Reporte(entrada);a,b=(load_workbook(p,read_only=True) for p in (old,new))
    conteo=Counter();multi=0;vistas=0
    try:
        assert a.sheetnames==b.sheetnames==['Clientes','Modalidades','Control de calidad']
        assert rep.ind==[IND[i] for i in indices]
        aa,bb=(iter(w['Clientes'].values) for w in (a,b));assert next(aa)==next(bb)
        for rec,x,y in itertools.zip_longest(rep.registros(),aa,bb):
            assert rec is not None and x is not None and y is not None
            vals=[rec[1].get(k) for k in IND];estado,n=esperado(vals,indices)
            assert tuple(vals[i] for i in indices)==tuple(y[10+i] for i in indices)
            assert x[:14]+x[15:]==y[:14]+y[15:] and y[14]==estado
            conteo[estado]+=1;multi+=n>1;vistas+=1
        assert vistas==cantidad
        for x,y in itertools.zip_longest(a['Modalidades'].values,b['Modalidades'].values):assert x==y
        control=dict(list(b['Control de calidad'].values)[1:])
        control_anterior=dict(list(a['Control de calidad'].values)[1:])
        actual={k.split(' ',2)[-1]:v for k,v in control.items() if isinstance(k,str) and k.startswith('Condición ')}
        assert actual==dict(conteo), 'Contadores de condición inconsistentes'
        def es_regla(k):return isinstance(k,str) and any(k.startswith(ind+' ') for ind in IND)
        def sin_condicion(d):return {k:v for k,v in d.items() if not k.startswith(('Condición ','Anomalía nutricional ')) and k!='Agregación' and not es_regla(k)}
        assert sin_condicion(control_anterior)==sin_condicion(control), 'Otros controles modificados'
        return {'registros':vistas,'despues_real':dict(conteo),'multiples_positivos':multi,'otras_columnas_identicas':True,'modalidades_identicas':True,'control_conciliado':True}
    finally:rep.wb.close();a.close();b.close()

def main():
    from .worker import INTENTOS
    from transformar import cargar,condicion_nutricional
    reglas=cargar(ROOT/'reglas.json')
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--perfil',action='store_true',help='Solo perfil de las salidas nacionales QA previas');parser.add_argument('--perfil-guardado',type=Path,help='Reutilizar exclusivamente el agregado ya calculado');args=parser.parse_args()
    guardado=json.loads(args.perfil_guardado.read_text(encoding='utf8')) if args.perfil_guardado else None
    dest=ROOT/'Resultados QA'/('nutricion-'+datetime.now().strftime('%Y%m%d-%H%M%S-%f'));dest.mkdir(parents=True)
    resumen={}
    for grupo,caso,indices,n in [('Mayores','QA-ENU-02',(2,3),42237),('Menores','QA-ENU-04',(0,1,2),79702)]:
        previo=BASELINE/caso/'gui.xlsx';r=guardado[grupo] if guardado else perfil(previo,indices);resumen[grupo]=r
        assert sum(r['antes'].values())==n
        matriz=[]
        for combinacion in itertools.product(*(r['frecuencias'][IND[i]] for i in indices)):
            valores=dict(zip((IND[i] for i in indices),combinacion));vals=[valores.get(k) for k in IND]
            e,_=esperado(vals,indices);a=condicion_nutricional([IND[i] for i in indices],valores,reglas)
            assert e==a;matriz.append({'valores':combinacion,'esperado':e,'obtenido':a})
        r['matriz_observada']=len(matriz)
        (dest/('matriz-'+grupo+'.json')).write_text(json.dumps(matriz,ensure_ascii=False,indent=2),encoding='utf8')
        r['estado']='perfil esperado, no reprocesado'
        (dest/'resumen.json').write_text(json.dumps(resumen,ensure_ascii=False,indent=2),encoding='utf8')
        if not (args.perfil or guardado):
            from datara import ejecutar
            from .integridad import sha
            entrada,=(ROOT/'excels_modificados').glob(f'*{grupo.lower()}*sint*.xlsx');h=sha(entrada)
            salida=dest/(grupo+'.xlsx');ejecutar('procesar',entrada,salida,sexo_estimado=True)
            r.update(verificar(entrada,previo,salida,indices,n));assert sha(entrada)==h
            assert r['despues_real']==r['despues_esperado']
            r['estado']='reprocesado y verificado'
        (dest/'resumen.json').write_text(json.dumps(resumen,ensure_ascii=False,indent=2),encoding='utf8')
        print(grupo,r['antes'],r['despues_esperado'],r['estado'],flush=True)
    assert not INTENTOS
    print(dest)

if __name__=='__main__':main()
