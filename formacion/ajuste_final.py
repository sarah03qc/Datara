"""Evalúa las tres versiones sobre las mismas particiones y genera un candidato separado."""
import argparse
from collections import Counter, defaultdict
import csv
import hashlib
import json
from pathlib import Path
from time import perf_counter

from nombres import MODELO, probabilidad, umbral_efectivo, clasificador
from .preparar import maestro, Registro
from .entrenar import ajustar, particion
from .fuentes import FUENTES

BASE = Path(__file__).parent/"artefactos"/"sprint-2-1"
SALIDA = BASE.parent/"sprint-2-1-ajustado"
LATAM = {"MX","UY","AR","PR"}
METRICAS = ("cobertura","abstencion","exactitud","Brier","ECE")


def cargar():
    with (BASE/"maestro-ampliado.csv").open(encoding="utf-8-sig") as f:
        return [Registro(r["nombre"],r["fuente"],int(r["periodo"]),int(r["M"]),
                         int(r["F"]),int(r["cota M"]),int(r["cota F"])) for r in csv.DictReader(f)]


def escenarios(filas):
    yield "canónico", lambda r: particion(r.nombre)<8, lambda r: particion(r.nombre)>=8
    yield "temporal", lambda r: r.periodo<2023, lambda r: r.periodo>=2023
    for s in sorted({r.fuente for r in filas}):
        yield "geográfico "+s, lambda r,s=s:r.fuente!=s, lambda r,s=s:r.fuente==s


class Metrica:
    def __init__(self):
        self.total = self.aceptados = self.correctos = self.scored = self.brier = 0.
        self.bins = defaultdict(lambda:[0.,0.,0.])

    def sumar(self,m,f,p,aceptado):
        total=m+f
        self.total+=total
        if p is None:
            return
        self.scored+=total
        self.brier+=m*p*p+f*(1-p)**2
        b=self.bins[min(9,int(p*10))]
        b[0]+=total
        b[1]+=total*p
        b[2]+=f
        if aceptado:
            self.aceptados+=total
            self.correctos+=f if p>.5 else m

    def resultado(self):
        return {"total":self.total,"aceptados":self.aceptados,"puntuadas":self.scored,
                "cobertura":self.aceptados/self.total,"abstencion":1-self.aceptados/self.total,
                "exactitud":self.correctos/self.aceptados if self.aceptados else None,
                "Brier":self.brier/self.scored if self.scored else None,
                "ECE":sum(abs(b[1]-b[2]) for b in self.bins.values())/self.scored if self.scored else None}


def medir(modelo, prueba, writer, ensayo, version, conocidos_comunes, politica="seleccionada"):
    total = defaultdict(lambda:[0,0])
    por_fuente = defaultdict(lambda:[0,0])
    por_pais = defaultdict(lambda:[0,0])
    for r in prueba:
        for c in (total[r.nombre],por_fuente[r.nombre,r.fuente],
                  por_pais[r.nombre,FUENTES[r.fuente].pais]):
            c[0]+=r.m
            c[1]+=r.f
    scores = {n:probabilidad(modelo,n,"hibrido") for n in total}
    metricas = defaultdict(Metrica)
    def add(n,m,f,grupo,escala=1):
        p=scores[n]
        t=.8 if politica=="80 uniforme" else umbral_efectivo(modelo,n,.8)
        aceptado=p is not None and p!=.5 and max(p,1-p)>=t
        metricas[grupo].sumar(m*escala,f*escala,p,aceptado)
    for n,(m,f) in total.items():
        conocidos=n in conocidos_comunes
        add(n,m,f,"Total frecuencia")
        add(n,m,f,"Total nombres",1/(m+f))
        if min(m,f)/(m+f)>=.15:
            grupo="Ambiguos conocidos" if conocidos else "Ambiguos inéditos"
            add(n,m,f,grupo+" frecuencia")
            add(n,m,f,grupo+" nombres",1/(m+f))
        if m+f<100:
            add(n,m,f,"Menor frecuencia nombres",1/(m+f))
        for nombre,a,b in (("Masculino",m,0),("Femenino",0,f)):
            if a+b:
                add(n,a,b,nombre+" frecuencia")
                add(n,a,b,nombre+" nombres",1/(m+f))
    for (n,s),(m,f) in por_fuente.items():
        add(n,m,f,s+" frecuencia")
        add(n,m,f,s+" nombres",1/(m+f))
        if s in LATAM:
            add(n,m,f,"LATAM frecuencia")
        for nombre,a,b in (("Masculino",m,0),("Femenino",0,f)):
            if a+b:
                add(n,a,b,s+" "+nombre+" frecuencia")
    for (n,pais),(m,f) in por_pais.items():
        add(n,m,f,pais+" país nombres",1/(m+f))
    resultados={k:v.resultado() for k,v in metricas.items()}
    zonas=sorted({s for n,s in por_fuente})
    for etiqueta,fuentes in (("Macro zonas",zonas),("Macro LATAM",[s for s in zonas if s in LATAM])):
        if fuentes:
            items=[resultados[s+" nombres"] for s in fuentes]
            resultados[etiqueta]={k:sum(v)/len(v) if (v:=[r[k] for r in items if r[k] is not None]) else None
                                  for k in METRICAS}
    items=[resultados[p+" país nombres"] for p in sorted({p for n,p in por_pais})]
    resultados["Macro países"]={k:sum(v)/len(v) if (v:=[r[k] for r in items if r[k] is not None]) else None
                                 for k in METRICAS}
    for grupo,r in sorted(resultados.items()):
        writer.writerow({"escenario":ensayo,"version":version,"politica":politica,"grupo":grupo,**r})
    return resultados


def integrar(modelo, salida):
    """Ejecuta los dos libros de desarrollo con el candidato explícito."""
    from datara import ejecutar
    from .comprobar import comparar
    import psutil
    from threading import Event, Thread
    resultado={}
    for grupo,total in (("mayores",42237),("menores",79702)):
        origen=Path("privado")/(grupo+"-desarrollo.xlsx")
        destino=salida/(grupo+"-evaluado.xlsx")
        proceso=psutil.Process()
        inicial=proceso.memory_info().rss
        pico=[inicial]
        terminar=Event()
        def muestrear():
            while not terminar.wait(.1):
                pico[0]=max(pico[0],proceso.memory_info().rss)
        monitor=Thread(target=muestrear)
        monitor.start()
        inicio=perf_counter()
        try:
            ejecutar("procesar",origen,destino,sexo_estimado=True,modelo=modelo)
            tiempo=perf_counter()-inicio
        finally:
            terminar.set()
            monitor.join()
        comparar(Path("privado")/(grupo+"-limpio.xlsx"),destino,total)
        resultado[grupo]={"registros":total,"segundos":tiempo,
                          "RSS_inicial_MiB":inicial/2**20,
                          "RSS_pico_muestreado_MiB":pico[0]/2**20}
    return resultado


def ejecutar(salida):
    filas=cargar()
    anteriores=maestro()
    pesos={s:FUENTES[s].peso for s in FUENTES}
    hashes={}
    for p in (MODELO,BASE/"asociaciones-candidato.json"):
        with p.open("rb") as f:
            hashes[p.name]=hashlib.file_digest(f,"sha256").hexdigest()
    salida.mkdir(parents=True,exist_ok=False)
    auditoria={}
    with (salida/"comparacion-final.csv").open("w",encoding="utf-8-sig",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=["escenario","version","politica","grupo","total","aceptados","puntuadas",*METRICAS])
        writer.writeheader()
        for ensayo,train,test in escenarios(filas):
            prueba=[r for r in filas if test(r)]
            conocidos={r.nombre for r in filas if train(r)}
            for version,origen,config,final in (("2",anteriores,None,False),
                    ("2.1",filas,pesos,False),("ajustado",filas,pesos,True)):
                print(ensayo,version,flush=True)
                modelo=ajustar([r for r in origen if train(r)],config,final)
                medir(modelo,prueba,writer,ensayo,version,conocidos)
                if final:
                    medir(modelo,prueba,writer,ensayo,version,conocidos,"80 uniforme")
                    auditoria[ensayo]={"umbral_respaldo":modelo["umbral_respaldo"],
                                       "seleccion":modelo["seleccion"],"pesos":modelo["auditoria"]}
                f.flush()
    print("Ajuste final",flush=True)
    final=ajustar(filas,pesos,True)
    ruta=salida/"asociaciones-ajustado.json"
    ruta.write_text(json.dumps(final,separators=(",",":"),ensure_ascii=False),encoding="utf8")
    # Diagnóstico del diccionario completo. Jamás se usa como métrica de prueba.
    cuentas=defaultdict(lambda:[0,0])
    for r in filas:
        cuentas[r.nombre][0]+=r.m
        cuentas[r.nombre][1]+=r.f
    ambiguos={n for n,(m,f) in cuentas.items() if min(m,f)/(m+f)>=.15}
    assert all(final["diccionario"][n]==.5 for n in ambiguos)
    anterior=json.loads((BASE/"asociaciones-candidato.json").read_text(encoding="utf8"))
    corregidos=sum(max(anterior["diccionario"][n],1-anterior["diccionario"][n])>=.8 for n in ambiguos)
    resumen={"nombres":len(final["diccionario"]),"bytes":ruta.stat().st_size,
             "ambiguos_globales":len(ambiguos),"ambiguos_corregidos":corregidos,
             "ambiguos_aceptados":0,"umbral_diccionario":.8,"umbral_respaldo":final["umbral_respaldo"],
             "seleccion":final["seleccion"],"pesos":final["auditoria"],"ensayos":auditoria}
    (salida/"resumen.json").write_text(json.dumps(resumen,ensure_ascii=False,indent=2),encoding="utf8")
    for p in (MODELO,BASE/"asociaciones-candidato.json"):
        with p.open("rb") as f: assert hashlib.file_digest(f,"sha256").hexdigest()==hashes[p.name]
    # Libera el corpus antes de medir la integración.
    del filas, cuentas, anterior
    import gc
    gc.collect()
    # La integración usa el mismo intérprete y mantiene el bloqueo de red.
    resumen["integracion"]=integrar(ruta,salida)
    (salida/"resumen.json").write_text(json.dumps(resumen,ensure_ascii=False,indent=2),encoding="utf8")
    print(json.dumps(resumen,ensure_ascii=False),flush=True)


def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--salida",type=Path,default=SALIDA)
    ejecutar(cli.parse_args().salida)


if __name__=="__main__":
    main()
