"""Cotejos locales. Solo se devuelven conteos agregados."""
from collections import Counter
from itertools import zip_longest
from pathlib import Path
from zipfile import ZipFile
import hashlib,json,random
from datetime import datetime,date
from openpyxl import load_workbook
from lectura import BASE, Reporte
from transformar import HEAD, cargar, convertir
from sinteticos import ficticio
from nombres import MODELO, canon, valido, clasificador

DOMINIO={"Masculino","Femenino","Indefinido"}

def sha(path):
    with Path(path).open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()

def iguales(a,b,con_sexo=False):
    with ZipFile(a) as x,ZipFile(b) as y:
        hojas=[f"xl/worksheets/sheet{i}.xml" for i in (1,2,3)]
        def digest(z,n):
            with z.open(n) as f:return hashlib.file_digest(f,"sha256").digest()
        exactos=[digest(x,n)==digest(y,n) for n in hojas]
    aa,bb=(load_workbook(p,read_only=True,data_only=False) for p in (a,b))
    try:
        assert aa.sheetnames==bb.sheetnames==["Clientes","Modalidades","Control de calidad"]
        for i,(sa,sb) in enumerate(zip(aa,bb)):
            # Comparación de valores y tipos de todas las celdas; se ignoran metadatos ZIP.
            for ra,rb in zip_longest(sa.iter_rows(),sb.iter_rows()):
                assert ra is not None and rb is not None
                x=[(c.value,c.data_type) for c in ra]
                y=[(c.value,c.data_type) for c in rb]
                if con_sexo and i==0:
                    assert y[-1][0] in DOMINIO|{"Sexo estimado"}
                    y=y[:-1]
                assert x==y,"Diferencia semántica en hoja de salida"
        return {"equivalencia_semantica":True,"xml_identico":exactos}
    finally:
        aa.close();bb.close()

def via_nombre(modelo, texto):
    # Instrumentación de la ruta de inferencia: mismos prefijos admitidos, sin sustituir la decisión.
    texto=canon(texto)
    if not valido(texto) or len(texto)>160:return "sin ruta"
    partes=texto.split()
    primero=partes[0]
    if len(primero)<2 or primero in {"de","del","la","sin","no","desconocido","desconocida","cliente","pendiente"}:
        return "sin ruta"
    for n in range(min(4,len(partes)-2),1,-1):
        if " ".join(partes[:n]) in modelo["diccionario"]:
            return "diccionario"
    return "diccionario" if primero in modelo["diccionario"] else "ngramas"

def tasa(grupo):
    total=sum(grupo.values())
    return {"distribucion":dict(grupo),"total":total,
            "cobertura":(total-grupo["Indefinido"])/total if total else 0,
            "abstencion":grupo["Indefinido"]/total if total else 0}

def cotejar(entrada,salida,esperados,sexo,replay=False):
    rep=Reporte(entrada)
    wb=load_workbook(salida,read_only=True,data_only=False)
    stats=Counter();labels=Counter();rutas=Counter();estrategias={};variaciones={};ids=set()
    reglas=cargar(Path(__file__).resolve().parents[1]/"reglas.json")
    resolver=clasificador() if sexo else None
    modelo=json.loads(MODELO.read_text(encoding="utf8")) if sexo else None
    rng=random.Random(f"13:{rep.group}")
    equivalentes=0
    try:
        assert wb.sheetnames==["Clientes","Modalidades","Control de calidad"]
        clientes=iter(wb["Clientes"].values);relaciones=iter(wb["Modalidades"].values)
        assert tuple(next(clientes))==tuple(HEAD+(["Sexo estimado"] if sexo else []))
        assert next(relaciones)==("ID de registro","Modalidad")
        count=0
        for rec in rep.registros():
            ref,rels=convertir(rep,rec,reglas,stats)
            row=next(clientes)
            comparable=tuple(v.date() if isinstance(v,datetime) else v for v in row[:16])
            assert tuple(ref)==comparable and ref[0] not in ids
            ids.add(ref[0]);count+=1
            for mod in rels:assert next(relaciones)==(ref[0],mod)
            if sexo:
                label=row[16]
                assert label in DOMINIO and label==resolver(ref[4])
                labels[label]+=1
                if label!="Indefinido":rutas[via_nombre(modelo,ref[4])]+=1
                if replay:
                    original,pila,estrategia,compuesto,vars_,ap=ficticio(rng)
                    assert " ".join(original.split())==ref[4]
                    estrategias.setdefault(estrategia,Counter())[label]+=1
                    for v in vars_+["pila compuesta" if compuesto else "pila simple"]:
                        variaciones.setdefault(v,Counter())[label]+=1
                # Repite inferencia con variantes equivalentes del nombre completo.
                if isinstance(ref[4],str) and ref[4]:
                    assert resolver("  "+ref[4].upper().replace(" ","  ")+"  ")==label
                    assert resolver(canon(ref[4]))==label
                    equivalentes+=1
        assert next(clientes,None) is None and next(relaciones,None) is None and count==esperados
        control=dict(list(wb["Control de calidad"].values)[1:])
        assert control["Clientes de salida"]==count==control["Registros de entrada"]
        assert control["Diferencia de registros"]==control["Diferencia de modalidades"]==0
        # El motor no emite fórmulas y conserva tipos. No se imprime contenido de celdas.
        with ZipFile(salida) as z:
            for i in (1,2,3):
                bytes_=z.read(f"xl/worksheets/sheet{i}.xml")
                assert b"<f>" not in bytes_ and b"<f " not in bytes_ and b"<mergeCell" not in bytes_
        return {"registros":count,"modalidades":control["Relaciones de salida"],"duplicadas":control["Modalidades repetidas"],
                "sexo":tasa(labels) if sexo else None,"rutas_aceptadas":dict(rutas),
                "estrategias":{k:tasa(v) for k,v in estrategias.items()},
                "variantes":{k:tasa(v) for k,v in variaciones.items()},
                "equivalentes_comprobados":equivalentes}
    finally:
        rep.wb.close();wb.close()
