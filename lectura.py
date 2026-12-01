from collections import Counter
from pathlib import Path
from zipfile import ZipFile
from io import BytesIO
from lxml import etree as ET
from openpyxl import load_workbook
from openpyxl.utils import get_column_letter
import re
import unicodedata

class Incompatible(ValueError):
    pass

def clean(v):
    return " ".join(unicodedata.normalize("NFC", v).split()) if isinstance(v,str) else v

BASE = ["Dirección Regional","Oficina Local","Establecimiento","Nombre del cliente","Número de identificación del cliente","Edad al momento de la evaluación","Fecha de la evaluación"]
IND = ["Peso para Edad","Peso para Talla","Talla para Edad","IMC para Peso"]
MOD = "Modalidad"

def detectar(ws):
    first = {}
    for n,row in enumerate(ws.iter_rows(max_row=32,values_only=True),1):
        fields = {clean(v).casefold(): i for i,v in enumerate(row) if isinstance(v,str) and clean(v)}
        if all(k.casefold() in fields for k in BASE+[MOD]):
            first = fields
            continue
        if first:
            applicable = [k for k in IND if k.casefold() in fields]
            if applicable not in (IND[:3],IND[2:]):
                break
            mapping = {k:first[k.casefold()] for k in BASE+[MOD]}
            mapping.update({k:fields[k.casefold()] for k in applicable})
            if len(set(mapping.values())) != len(mapping):
                break
            return n+1,mapping,applicable
    raise Incompatible("Encabezados incompatibles o incompletos.")

class Reporte:
    def __init__(self,path):
        self.path = Path(path)
        with ZipFile(path) as z:
            sizes = z.infolist()
            if len(sizes)>500 or sum(i.file_size for i in sizes)>500_000_000 or len(set(z.namelist()))!=len(sizes):
                raise Incompatible("Contenedor fuera de límites.")
            if any('vbaproject' in n.lower() for n in z.namelist()):
                raise Incompatible("Archivo con macros.")
        self.wb=load_workbook(path,read_only=True,keep_links=False)
        try:
            if len(self.wb.worksheets)!=1:
                raise Incompatible("Se requiere una única hoja institucional.")
            self.ws=self.wb.active
            self.start,self.cols,self.ind=detectar(self.ws)
            self.group="Menores" if IND[0] in self.ind else "Mayores"
            self.part=self.ws._worksheet_path
            with ZipFile(path) as z:
                self.xml=z.read(self.part)
            self.blocks={}
            self.merges=0
            office=get_column_letter(self.cols[BASE[1]]+1)
            check={}
            logical={get_column_letter(i+1) for k,i in self.cols.items() if k not in (MOD,BASE[1])}
            for _,node in ET.iterparse(BytesIO(self.xml),events=("end",),tag=("{*}mergeCell","{*}row"),resolve_entities=False,no_network=True):
                if node.tag.endswith('}row'):
                    node.clear()
                    if node.getprevious() is not None: del node.getparent()[0]
                    continue
                a,r,b,s=re.fullmatch(r"([A-Z]+)(\d+):([A-Z]+)(\d+)",node.get("ref")).groups()
                r,s=int(r),int(s)
                self.merges+=1
                if r>=self.start:
                    if a==office:
                        if r in self.blocks: raise Incompatible("Bloques duplicados.")
                        self.blocks[r]=s
                    if a in logical and s>r:
                        if r in check and check[r]!=s: raise Incompatible("Límites de cliente contradictorios.")
                        check[r]=s
                node.clear()
                parent=node.getparent()
                if node.getprevious() is not None: del parent[0]
                # sheetData precedes mergeCells and is no longer needed.
                if parent.getprevious() is not None: del parent.getparent()[0]
            if any(self.blocks.get(r)!=s for r,s in check.items()):
                raise Incompatible("Combinaciones de edad y oficina incompatibles.")
            end=0
            for r,s in sorted(self.blocks.items()):
                if r<=end or s<r: raise Incompatible("Bloques superpuestos.")
                end=s
        except BaseException:
            self.wb.close()
            raise

    def registros(self):
        last=0
        active=None
        r=self.start-1
        for r,row in enumerate(self.ws.iter_rows(min_row=self.start),self.start):
            values={}
            for k,i in self.cols.items():
                c=row[i] if i<len(row) else None
                v=clean(c.value) if c else None
                if v is not None and v!="":
                    if c.data_type in ("f","e"): raise Incompatible("Fórmula o error en los datos.")
                    if k==BASE[4] and isinstance(v,int) and re.fullmatch("0+",c.number_format):
                        v=str(v).zfill(len(c.number_format))
                    values[k]=v
            mode=values.pop(MOD,None)
            if r>last:
                if r not in self.blocks and not values and not mode: continue
                if r not in self.blocks and not any(k in values for k in BASE[2:]):
                    raise Incompatible("Fila sin bloque reconocible.")
                last=self.blocks.get(r,r)
                active=(r,values,[])
            elif values: raise Incompatible("Datos en una continuación de modalidad.")
            if mode: active[2].append(str(mode))
            if r==last: yield active
        if last>r: raise Incompatible("Bloque truncado.")
