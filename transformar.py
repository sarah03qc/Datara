from datetime import date,datetime
from functools import lru_cache
from openpyxl.utils.datetime import from_excel
from lectura import BASE, IND, Incompatible
import re,json,unicodedata

HEAD=["ID de registro",*BASE[:5],"Edad original","Edad en meses","Fecha de evaluación","Grupo etario",*IND,"Condición de malnutrición","Modalidades"]

@lru_cache(maxsize=4096)
def meses(v):
    t=str(v).casefold().replace("(s)","").replace("(es)","")
    m=re.fullmatch(r"(?:(\d+) años?\s*)?(?:\s*(\d+) mes(?:es)?)?",t)
    if not m or not any(m.groups()): return None
    return 12*int(m[1] or 0)+int(m[2] or 0)

def fecha(v,epoch):
    if isinstance(v,datetime): return v.date()
    if isinstance(v,date): return v
    if isinstance(v,(int,float)):
        try:
            d=from_excel(v,epoch)
            if isinstance(d,datetime): return d.date()
        except (OverflowError,ValueError): pass
    for fmt in ("%d/%m/%Y","%Y-%m-%d"):
        try: return datetime.strptime(str(v),fmt).date()
        except ValueError: pass

def cargar(path):
    rules=json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(rules,dict) or set(rules)!=set(IND) or any(not isinstance(v,dict) or any(s not in ("Sí","No") for s in v.values()) for v in rules.values()):
        raise Incompatible("Configuración nutricional inválida.")
    return rules

@lru_cache(maxsize=1024)
def normalizar_etiqueta(valor):
    if not isinstance(valor,str): return None
    # Solo equivalencia ortográfica: mayúsculas, acentos y espacios.
    texto=unicodedata.normalize("NFD",valor.casefold())
    return " ".join("".join(c for c in texto if not unicodedata.combining(c)).split())

@lru_cache(maxsize=4096)
def equivalencia(etiqueta, reglas):
    if not etiqueta: return None
    return next((estado for valor,estado in reglas if normalizar_etiqueta(valor)==etiqueta),None)

def estado_nutricional(valor, reglas):
    etiqueta=normalizar_etiqueta(valor)
    if valor is None or (isinstance(valor,str) and not etiqueta):
        return "Vacío"
    if etiqueta=="no aplica":
        return "No aplica"
    return equivalencia(etiqueta,tuple(reglas.items())) or "No reconocido"


def condicion_nutricional(indicadores, valores, reglas, stats=None):
    estados=[]
    for k in indicadores:
        estado=estado_nutricional(valores.get(k),reglas[k])
        estados.append(estado)
        if stats is not None and estado in ("Vacío","No reconocido"):
            stats["Anomalía nutricional · "+k+" · "+estado]+=1
    if "Sí" in estados:
        return "Sí"
    if "No" in estados and all(s in ("No","No aplica","Vacío") for s in estados):
        return "No"
    return "No determinable"

def convertir(report,record,rules,stats):
    r,v,raw=record
    modes=list(dict.fromkeys(raw))
    age=meses(v.get(BASE[5]))
    day=fecha(v.get(BASE[6]),report.wb.epoch)
    condition=condicion_nutricional(report.ind,v,rules,stats)
    for k in BASE+report.ind:
        if k not in v: stats["Faltante · "+k]+=1
    stats["Edad sin interpretar"]+=age is None
    stats["Fecha sin interpretar"]+=day is None
    if day is None and BASE[6] in v: raise Incompatible("Fecha presente e inválida.")
    stats["Sin modalidad"]+=not modes
    stats["Modalidades de entrada"]+=len(raw)
    stats["Modalidades repetidas"]+=len(raw)-len(modes)
    stats["Condición · "+condition]+=1
    tech=report.group[0:3].upper()+"-"+str(r)
    fields=[v.get(k) for k in BASE[:5]]
    if fields[-1] is not None: fields[-1]=str(fields[-1])
    vals=[v.get(k) if k in report.ind else "Fuera del formato" for k in IND]
    return [tech,*fields,v.get(BASE[5]),age,day,report.group,*vals,condition,", ".join(modes)],modes
