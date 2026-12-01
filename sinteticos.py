import random,re
from zipfile import ZipFile, ZIP_DEFLATED
from openpyxl.utils import get_column_letter
from lectura import BASE,Incompatible

NOMBRES="María José|José Pablo|Ana Lucía|Juan Diego|Alex|Ariel|Sasha|Noel|Yerlin|Itzel|Yadira|Isaías|Alonso|Fiorella|Samir|Dámaris|Ian|Sol|Mikael|Noelia".split("|")
APELLIDOS="Vargas Mora Araya Solano Quesada Salas Chaves Alvarado Brenes Cordero Castro Venegas Porras Amador Zúñiga Chinchilla".split()

def generar(rep,out,seed):
    rng=random.Random(seed)
    anchors=set()
    for r,v,_ in rep.registros():
        if any(k in v for k in BASE[3:5]): raise Incompatible("Se requiere una fuente con identidades vacías.")
        anchors.add(r)
    cols=[get_column_letter(rep.cols[k]+1).encode() for k in BASE[3:5]]
    pattern=rb'<c r="('+b'|'.join(cols)+rb')(\d+)"([^<>]*)/>'
    changed=[0,0]
    def fill(m):
        r=int(m[2])
        if r not in anchors: return m[0]
        i=cols.index(m[1])
        value=(rng.choice(NOMBRES)+" "+rng.choice(APELLIDOS)+" "+rng.choice(APELLIDOS)) if i==0 else f"DEV-{rep.group[:3].upper()}-{r:07}"
        changed[i]+=1
        return m[0][:-2]+b' t="inlineStr"><is><t>'+value.encode()+b'</t></is></c>'
    data=re.sub(pattern,fill,rep.xml)
    if changed!=[len(anchors)]*2: raise Incompatible("Celdas de identidad incompatibles con la plantilla.")
    with ZipFile(rep.path) as src,ZipFile(out,"w",ZIP_DEFLATED) as dst:
        for entry in src.infolist():
            dst.writestr(entry,data if entry.filename==rep.part else src.read(entry))
    return len(anchors)
