"""Reprocesamiento y cotejo agregado de 1.0.2 a 1.0.3."""
import argparse,json
from collections import Counter
from itertools import zip_longest
from pathlib import Path
from openpyxl import load_workbook
from datara import ejecutar
from qa.nutricion import esperado,normal,IND
from qa.integridad import sha

def validar(grupo):
    indices=(2,3) if grupo=='mayores' else (0,1,2)
    destino=Path('Resultados QA/malnutricion-1.0.3')
    destino.mkdir(exist_ok=True)
    previo=Path('Resultados QA/malnutricion-1.0.2')/(grupo+'-despues.xlsx')
    entrada,=Path('excels_modificados').glob('*'+grupo+'*sint*.xlsx')
    h=sha(entrada)
    salida=destino/(grupo+'-despues.xlsx')
    ejecutar('procesar',entrada,salida,sexo_estimado=True)
    assert sha(entrada)==h
    a,b=[load_workbook(f,read_only=True) for f in (previo,salida)]
    try:
        assert a.sheetnames==b.sheetnames==['Clientes','Modalidades','Control de calidad']
        aa,bb=(iter(w['Clientes'].values) for w in (a,b))
        assert next(aa)==next(bb)
        trans=Counter(); antes=Counter(); despues=Counter(); nd=Counter()
        frecuencias=[Counter() for _ in IND]
        for x,y in zip_longest(aa,bb):
            assert x is not None and y is not None
            assert x[:14]+x[15:]==y[:14]+y[15:]
            assert y[14]==esperado(y[10:14],indices)[0]
            for i in indices: frecuencias[i][y[10+i] or '(vacío)']+=1
            if x[14]!=y[14]:
                assert x[14]=='No determinable' and y[14] in ('No','Sí')
                if y[14]=='Sí': assert any(normal(y[10+i]) in ('peso alto','alto','muy alto') for i in indices)
                else: assert any(y[10+i] is None or normal(y[10+i])=='' for i in indices)
            if y[14]=='No determinable': nd[tuple(y[10+i] or '(vacío)' for i in indices)]+=1
            trans[x[14]+' -> '+y[14]]+=1; antes[x[14]]+=1; despues[y[14]]+=1
        for x,y in zip_longest(a['Modalidades'].values,b['Modalidades'].values): assert x==y
        ca,cb=[dict(list(w['Control de calidad'].values)[1:]) for w in (a,b)]
        def original(k):
            return not k.startswith(('Condición','Anomalía nutricional')) and k!='Agregación' and not any(k.startswith(i+' · ') for i in IND)
        assert {k:v for k,v in ca.items() if original(k)}=={k:v for k,v in cb.items() if original(k)}
        assert cb['Diferencia de registros']==cb['Diferencia de modalidades']==0
        assert sum(despues.values())==cb['Clientes de salida']
        assert all(cb['Condición · '+k]==v for k,v in despues.items())
        assert despues['Sí']+despues['No']==sum(despues.values())-despues['No determinable']
        resultado={'antes':dict(antes),'despues':dict(despues),'transiciones':dict(trans),
                  'no_determinables':[{'valores':k,'cantidad':v} for k,v in nd.items()],
                  'frecuencias':{IND[i]:dict(frecuencias[i]) for i in indices},
                  'anomalias':{k:v for k,v in cb.items() if k.startswith('Anomalía nutricional')},
                  'modalidades':cb['Relaciones de salida'],'registro_integridad':True}
        (destino/(grupo+'-resumen.json')).write_text(json.dumps(resultado,ensure_ascii=False,indent=2),encoding='utf8')
        print(grupo,json.dumps(resultado,ensure_ascii=False),flush=True)
    finally: a.close(); b.close()

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('grupo',choices=['mayores','menores'])
    validar(parser.parse_args().grupo)
