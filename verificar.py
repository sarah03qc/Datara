"""Comprobación independiente de los dos diseños nacionales de julio de 2026."""
from pathlib import Path
from zipfile import ZipFile
from datetime import datetime
from openpyxl import load_workbook
import argparse,re

def verificar(original,desarrollo,limpio):
    part="xl/worksheets/sheet1.xml"
    with ZipFile(original) as z,ZipFile(desarrollo) as d,ZipFile(limpio) as out:
        assert z.namelist()==d.namelist()
        for name in z.namelist():
            if name!=part: assert z.read(name)==d.read(name)
        src=z.read(part)
        synthetic=d.read(part)
        restored=re.sub(rb'(<c r="[JK]\d+"[^<>]*?) t="inlineStr"><is><t>[^<>]*</t></is></c>',rb'\1/>',synthetic)
        assert src==restored
        spans=sorted((int(a),int(b)) for a,b in re.findall(rb'<mergeCell ref="F(\d+):H(\d+)"',src) if int(a)>=8)
        merge_count=src.count(b'<mergeCell ')
        del src,synthetic,restored
        for name in out.namelist():
            if re.fullmatch(r"xl/worksheets/sheet\d+.xml",name):
                xml=out.read(name)
                assert b"<mergeCell" not in xml and not re.search(rb"<f[ >]",xml)
    a=load_workbook(desarrollo,read_only=True)
    b=load_workbook(limpio,read_only=True)
    try:
        assert b.sheetnames==["Clientes","Modalidades","Control de calidad"]
        rows=iter(a.active.iter_rows(min_row=8,values_only=True))
        clients=iter(b.worksheets[0].iter_rows(min_row=2,values_only=True))
        rel=iter(b.worksheets[1].iter_rows(min_row=2,values_only=True))
        young="Peso para Edad" in next(a.active.iter_rows(min_row=7,max_row=7,values_only=True))
        m=16 if young else 15
        total=raw=0
        ids=set()
        prev=7
        for start,end in spans:
            assert start==prev+1
            prev=end
            block=[next(rows) for _ in range(end-start+1)]
            v=block[0]
            c=next(clients)
            key=("MEN" if young else "MAY")+"-"+str(start)
            assert c[0]==key and c[1:7]==tuple(" ".join(str(v[i]).split()) for i in (4,5,8,9,10,11))
            assert c[5] not in ids
            ids.add(c[5])
            assert c[8]==v[12] and isinstance(c[8],datetime)
            age=re.findall(r"\d+",v[11])
            assert c[7]==int(age[0])*12+int(age[1])
            expected=(v[13],v[14],v[15],"Fuera del formato") if young else ("Fuera del formato","Fuera del formato",v[14],v[13])
            assert tuple(" ".join(x.split()) if x else None for x in expected)==c[10:14]
            modes=[" ".join(x[m].split()) for x in block if x[m] and x[m].strip()]
            raw+=len(modes)
            modes=list(dict.fromkeys(modes))
            assert (c[15] if len(c)>15 else None)==(", ".join(modes) or None)
            for mode in modes: assert next(rel)==(key,mode)
            total+=len(modes)
        assert next(clients,None) is None and next(rel,None) is None
        print(len(spans),merge_count,raw,total,"OK")
    finally:
        a.close()
        b.close()

if __name__=="__main__":
    cli=argparse.ArgumentParser()
    for k in ("original","desarrollo","limpio"): cli.add_argument(k,type=Path)
    verificar(**vars(cli.parse_args()))
