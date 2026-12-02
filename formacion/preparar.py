import csv
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
from nombres import canon

@dataclass(frozen=True)
class Registro:
    nombre:str
    fuente:str
    periodo:int
    m:int
    f:int
    limite_m:int
    limite_f:int

def maestro():
    datos=defaultdict(lambda:[0,0])
    cortes={}
    with Path(__file__).with_name("rangos-ssa.csv").open(encoding="utf-8-sig") as f:
        for fila in csv.DictReader(f):
            fuente=fila["fuente"]
            periodo=int(fila["periodo"])
            par=(fuente,periodo)
            for i,sexo in enumerate(("m","f")):
                n=canon(fila["nombre_"+sexo])
                cuenta=int(fila["frecuencia_"+sexo])
                datos[n,*par][i]+=cuenta
                clave=(*par,i)
                cortes[clave]=min(cortes.get(clave,cuenta),cuenta)
    return [Registro(n,s,y,m,f,cortes[s,y,0],cortes[s,y,1]) for (n,s,y),(m,f) in sorted(datos.items())]

if __name__=="__main__":
    destino=Path(__file__).with_name("maestro.csv")
    with destino.open("w",encoding="utf-8-sig",newline="") as stream:
        writer=csv.writer(stream)
        writer.writerow(["nombre canónico","organismo","país","ámbito","desde","hasta","frecuencia M observada","frecuencia F observada","corte M","corte F"])
        for r in maestro():
            writer.writerow([r.nombre,"SSA","Estados Unidos","Puerto Rico" if r.fuente=="PR" else "Nacional sin territorios",r.periodo,r.periodo if r.fuente=="PR" else r.periodo+9,r.m,r.f,r.limite_m,r.limite_f])
