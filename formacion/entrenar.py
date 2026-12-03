"""Ejecutar desde el repositorio con python -m formacion.entrenar."""
from collections import defaultdict
import csv
import hashlib
import json
import math
from functools import lru_cache
from pathlib import Path
from time import perf_counter
import sklearn
from sklearn.feature_extraction import DictVectorizer
from sklearn.linear_model import LogisticRegression
from nombres import gramas, probabilidad, sigmoid
from .preparar import maestro

DIR=Path(__file__).parent
METODOS=("diccionario","gramas","hibrido")
UMBRALES=(.70,.75,.80,.85,.90,.95)

@lru_cache(maxsize=200000)
def particion(n):
    return int.from_bytes(hashlib.sha256(n.encode()).digest()[:4],"big")%10

def evidencia(filas, politica=None):
    grupos=defaultdict(list)
    for r in filas:
        grupos[r.nombre,r.fuente].append(r)
    nombres=defaultdict(list)
    semivida = 15 if politica is None else 9
    ultima_cohorte = max((r.periodo for r in filas), default=2025)
    for (nombre,fuente),grupo in grupos.items():
        # Promedio con mayor peso para años recientes dentro de la misma zona.
        m=f=oculto_m=oculto_f=0.
        for r in grupo:
            peso=2**((r.periodo-(2025 if politica is None else ultima_cohorte))/semivida)
            m+=peso*r.m
            f+=peso*r.f
            oculto_m+=peso*r.limite_m if not r.m else 0
            oculto_f+=peso*r.limite_f if not r.f else 0
        p=(f+2)/(m+f+4)
        limite=((f+2)/(m+f+oculto_m+4) if p>.5 else (f+oculto_f+2)/(m+f+oculto_f+4))
        limite=max(.5,limite) if p>.5 else min(.5,limite)
        nombres[nombre].append((fuente,p,limite,m+f))
    dic={}
    objetivos={}
    amplitud = defaultdict(int)
    for _, fuente in grupos:
        amplitud[fuente] += 1
    for n,zonas in nombres.items():
        pesos=[((3 if s=="PR" else 1) if politica is None else politica[s])
               *min(1,c/100) for s,p,l,c in zonas]
        media=lambda i:sum(peso*z[i] for peso,z in zip(pesos,zonas))/sum(pesos)
        dic[n]=media(2)
        if min(z[1] for z in zonas)<.35 and max(z[1] for z in zonas)>.65:
            dic[n]=.5
        soporte = min(5, math.log1p(sum(z[3] for z in zonas)))
        if politica is not None:
            if any(.15 <= p <= .85 and c >= 20 for _,p,_,c in zonas):
                dic[n] = .5
            # Balancea masa por fuente aun cuando una de ellas tiene más nombres.
            soporte *= max(1000 * peso / amplitud[z[0]] for peso,z in zip(pesos,zonas))
        objetivos[n] = (media(1), soporte)
    return dic,objetivos

def calibrar_diccionario(filas, dic, politica=None, final=False):
    """Limita la confianza con aciertos prospectivos por nombre, dando un voto por nombre."""
    ultimo = {}
    for r in filas:
        ultimo[r.fuente] = max(ultimo.get(r.fuente,0), r.periodo)
    previas = [r for r in filas if r.periodo<ultimo[r.fuente]]
    if final:
        from .politica_final import evidencia_final
        historico,_,_ = evidencia_final(previas, particion)
    else:
        historico,_=evidencia(previas, politica)
    posteriores=defaultdict(lambda:[0,0])
    for r in filas:
        if r.periodo==ultimo[r.fuente] and r.nombre in historico:
            posteriores[r.nombre][0]+=r.m
            posteriores[r.nombre][1]+=r.f
    bins=defaultdict(list)
    for n,(m,f) in posteriores.items():
        p=historico[n]
        bin_id=min(4,int((max(p,1-p)-.5)*10))
        bins[bin_id].append((f if p>.5 else m)/(m+f))
    for n,p in dic.items():
        confianza=max(p,1-p)
        vecinos=bins[min(4,int((confianza-.5)*10))]
        # Previa Beta(2,2) sobre acierto por nombre en el período reservado.
        techo=(2+sum(vecinos))/(4+len(vecinos))
        confianza=max(.5,min(confianza,techo))
        dic[n]=confianza if p>.5 else 1-confianza

def ajustar(filas, politica=None, final=False):
    if final:
        from .politica_final import evidencia_final, seleccionar
        dic,targets,auditoria=evidencia_final(filas, particion)
    else:
        dic,targets=evidencia(filas, politica)
    calibrar_diccionario(filas,dic, politica, final)
    excluidos = (0,1,2,3) if final else (0,1)
    train=[n for n in targets if particion(n) not in excluidos]
    cal=[n for n in targets if particion(n) in (0,1)]
    vector=DictVectorizer()
    x=vector.fit_transform([{g:1 for g in gramas(n)} for n in train])
    def fit(x,names,c):
        from scipy.sparse import vstack
        weights=[targets[n][1]*(targets[n][0] if label else 1-targets[n][0]) for label in (0,1) for n in names]
        return LogisticRegression(C=c,max_iter=600,random_state=13).fit(vstack((x,x)),[0]*len(names)+[1]*len(names),sample_weight=weights)
    clf=fit(x,train,.35)
    xc=vector.transform([{g:1 for g in gramas(n)} for n in cal])
    from scipy.sparse import csr_matrix
    calibration=fit(csr_matrix(clf.decision_function(xc).reshape(-1,1)),cal,1)
    modelo = {"diccionario":dic,"pesos":dict(zip(vector.get_feature_names_out(),clf.coef_[0])),
            "sesgo":float(clf.intercept_[0]),"calibracion":[float(calibration.coef_[0,0]),float(calibration.intercept_[0])]}
    if final:
        umbral, resultados = seleccionar(modelo, filas, particion)
        modelo["umbral_respaldo"] = umbral
        modelo["auditoria"] = auditoria
        modelo["seleccion"] = resultados
    return modelo

def evaluar(train,test,escenario,writer,politica=None):
    model=ajustar(train, politica)
    absolutos=defaultdict(lambda:[0,0])
    for r in test:
        c=absolutos[r.nombre]
        c[0]+=r.m
        c[1]+=r.f
    estratos = defaultdict(lambda:[0,0])
    for r in test:
        m,f=absolutos[r.nombre]
        tramo="ambigua" if min(m,f)/(m+f)>=.15 else "menor frecuencia" if r.m+r.f<100 else "frecuente"
        c=estratos[r.nombre,r.fuente,tramo]
        c[0]+=r.m
        c[1]+=r.f
    for metodo in METODOS:
        # El puntaje se calcula una sola vez por nombre en cada ensayo.
        scores={n:probabilidad(model,n,metodo) for n in absolutos}
        for t in UMBRALES:
            grupos=defaultdict(lambda:[0,0,0,0.,0,defaultdict(lambda:[0,0.,0.])])
            for (nombre,fuente,tramo), conteos in estratos.items():
                p=scores[nombre]
                for y,cuenta in enumerate(conteos):
                    if not cuenta: continue
                    for grupo in ("Total",fuente,("Femenino" if y else "Masculino"),tramo):
                        a=grupos[grupo]
                        a[0]+=cuenta
                        if p is None: continue
                        a[3]+=cuenta*(p-y)**2
                        a[4]+=cuenta
                        b=a[5][min(9,int(10*p))]
                        b[0]+=cuenta
                        b[1]+=cuenta*p
                        b[2]+=cuenta*y
                        if max(p,1-p)>=t:
                            a[1]+=cuenta
                            a[2]+=cuenta*((p>.5)==bool(y))
            for grupo,(total,aceptados,bien,sq,scored,bins) in sorted(grupos.items()):
                acc=bien/aceptados if aceptados else None
                writer.writerow([escenario,metodo,t,grupo,total,aceptados,aceptados/total,1-aceptados/total,acc,1-acc if aceptados else None,sq/scored if scored else None,sum(abs(b[1]-b[2]) for b in bins.values())/scored if scored else None,scored])

def main():
    rows=maestro()
    salida = DIR/"artefactos"/"reproduccion-sprint-2"
    salida.mkdir(parents=True, exist_ok=False)
    with (salida/"evaluacion.csv").open("w",newline="",encoding="utf-8") as stream:
        writer=csv.writer(stream)
        writer.writerow("escenario método umbral grupo observaciones aceptadas cobertura abstención exactitud riesgo Brier ECE puntuadas".split())
        escenarios={
            "canónico":([r for r in rows if particion(r.nombre)<8],[r for r in rows if particion(r.nombre)>=8]),
            "temporal":([r for r in rows if r.periodo<2023],[r for r in rows if r.periodo>=2023]),
            "geográfico PR":([r for r in rows if r.fuente=="US"],[r for r in rows if r.fuente=="PR"]),
            "geográfico US":([r for r in rows if r.fuente=="PR"],[r for r in rows if r.fuente=="US"])}
        conteos=defaultdict(lambda:[0,0])
        for r in rows:
            conteos[r.nombre][0]+=r.m
            conteos[r.nombre][1]+=r.f
        ambiguos={n for n,c in conteos.items() if min(c)/sum(c)>=.15}
        escenarios["ambiguos excluidos"]=([r for r in rows if r.nombre not in ambiguos],[r for r in rows if r.nombre in ambiguos])
        for nombre,(train,test) in escenarios.items():
            evaluar(train,test,nombre,writer)
    model=ajustar(rows)
    ruta = salida/"asociaciones.json"
    ruta.write_text(json.dumps(model,separators=(",",":"),ensure_ascii=False),encoding="utf-8")
    t=perf_counter()
    for _ in range(20):
        for n in model["diccionario"]: probabilidad(model,n,"hibrido")
    print(len(rows),"filas maestras",len(model["diccionario"]),"nombres",ruta.stat().st_size,"bytes",sklearn.__version__,(perf_counter()-t)*1e6/(20*len(model["diccionario"])),"us/consulta del diccionario")

if __name__=="__main__":
    main()
