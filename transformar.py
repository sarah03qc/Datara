from datetime import date,datetime
from functools import lru_cache
from openpyxl.utils.datetime import from_excel
from lectura import BASE, IND, Incompatible
import re,json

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

def convertir(report,record,rules,stats):
    r,v,raw=record
    modes=list(dict.fromkeys(raw))
    age=meses(v.get(BASE[5]))
    day=fecha(v.get(BASE[6]),report.wb.epoch)
    states=[rules[k].get(v.get(k)) for k in report.ind]
    condition="Sí" if "Sí" in states else "No" if all(s=="No" for s in states) else "No determinable"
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
