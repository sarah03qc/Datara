"""Lanzador local: python -m qa [--categoria ...]."""
import argparse
import json
import os
import platform
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from time import perf_counter,sleep
import psutil

RAIZ=Path(__file__).resolve().parents[1]
CASOS=(("QA-ENU-01","Mayores",42237,False),("QA-ENU-02","Mayores",42237,True),
       ("QA-ENU-03","Menores",79702,False),("QA-ENU-04","Menores",79702,True))

def ejecutar(args,destino,limite,timeout=1800,env=None):
    t=perf_counter()
    pico=0
    bloqueado=None
    with subprocess.Popen([sys.executable,*args],cwd=RAIZ,stdout=subprocess.DEVNULL,
                          stderr=subprocess.DEVNULL,env=env) as child:
        p=psutil.Process(child.pid)
        while child.poll() is None:
            try:pico=max(pico,p.memory_info().rss)
            except psutil.NoSuchProcess:break
            if pico>limite*2**20 or perf_counter()-t>timeout:
                bloqueado="Límite de memoria o tiempo de QA"
                child.terminate()
                try:child.wait(timeout=10)
                except subprocess.TimeoutExpired:child.kill()
                break
            sleep(.1)
        code=child.wait()
    if destino.exists():
        result=json.loads(destino.read_text(encoding="utf8"))
    else:
        result={"estado":"bloqueado" if bloqueado else "fallido","motivo":bloqueado or "Proceso sin resultado","codigo":code}
    if bloqueado:
        result.update(estado="bloqueado",motivo=bloqueado)
    result.update({"pico_RSS_muestreado_MiB":pico/2**20,"pared_total_s":perf_counter()-t})
    if "cpu_s" in result:
        result["CPU_media_equivalente_nucleos"]=result["cpu_s"]/max(result["pared_total_s"],.001)
    destino.write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding="utf8")
    return result

def worker(modo,entrada,salida,metricas,n,grupo,sexo,limite,replay=False):
    args=["-m","qa.worker",modo,str(entrada),str(salida),str(metricas),"--registros",str(n),"--grupo",grupo]
    if sexo:args.append("--sexo")
    if replay:args.append("--replay")
    return ejecutar(args,metricas,limite)

def caso(folder,ident,entrada,grupo,n,sexo,limite,replay,cli=True):
    d=folder/ident;d.mkdir(exist_ok=False)
    resultado={}
    for modo in ("gui","cli") if cli else ("gui",):
        resultado[modo]=worker(modo,entrada,d/f"{modo}.xlsx",d/f"{modo}.json",n,grupo,sexo,limite)
        if resultado[modo]["estado"]!="aprobado":return resultado
    resultado["integridad"]=worker("verificar",entrada,d/"gui.xlsx",d/"integridad.json",n,grupo,sexo,limite,replay)
    if cli:
        resultado["GUI-CLI"]=worker("comparar",d/"gui.xlsx",d/"cli.xlsx",d/"gui-cli.json",n,grupo,False,limite)
    return resultado

def estado(resultados):
    estados=[v["estado"] for v in resultados.values()]
    return "fallido" if "fallido" in estados else "bloqueado" if "bloqueado" in estados else "aprobado"

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--categoria",choices=("todo","rapidas","nacionales","estres","dpi"),default="todo")
    parser.add_argument("--caso",choices=[c[0] for c in CASOS])
    parser.add_argument("--ram-mib",type=int,default=2048)
    parser.add_argument("--max-estres",type=int,choices=(10000,50000,100000,250000,500000),default=500000)
    args=parser.parse_args()
    folder=RAIZ/"Resultados QA"/datetime.now().strftime("%Y%m%d-%H%M%S-%f")
    folder.mkdir(parents=True)
    limite=min(args.ram_mib,int(psutil.virtual_memory().available*.75/2**20))
    results={"equipo":{"sistema":platform.platform(),"procesador":platform.processor(),"python":platform.python_version(),
                      "nucleos_logicos":psutil.cpu_count(),"RAM_MiB":psutil.virtual_memory().total/2**20,
                      "limite_QA_MiB":limite},"casos":{}}
    def registrar(ident,evidencia):
        results["casos"][ident]=evidencia
        (folder/"resumen.json").write_text(json.dumps(results,ensure_ascii=False,indent=2),encoding="utf8")
        print(ident,evidencia.get("estado",""),flush=True)
    if args.categoria in ("todo","rapidas","dpi"):
        escalas=(1,1.25,1.5) if args.categoria in ("todo","dpi") else (1,)
        for escala in escalas:
            d=folder/f"rapidas-{escala}";d.mkdir()
            env=os.environ.copy();env["QT_SCALE_FACTOR"]=str(escala);env["DATARA_CAPTURAS"]=str(d/"capturas")
            result=ejecutar(["-m","qa.rapidas",str(d/"pruebas.json")],d/"pruebas.json",limite,180,env)
            registrar(f"QA-RAPIDAS-{escala}",result)
    if args.categoria in ("todo","nacionales"):
        origen=RAIZ/"excels_modificados"
        for ident,grupo,n,sexo in CASOS:
            if args.caso and ident!=args.caso:continue
            entradas=list(origen.glob(f"*{grupo.lower()}*sint*.xlsx"))
            if len(entradas)!=1:
                registrar(ident,{"estado":"bloqueado","motivo":"Entrada sintética ausente o duplicada"})
                continue
            r=caso(folder,ident,entradas[0],grupo,n,sexo,limite,True)
            registrar(ident,{"estado":estado(r),"resultados":r})
        for a,b in (("QA-ENU-01","QA-ENU-02"),("QA-ENU-03","QA-ENU-04")):
            if (folder/a/"gui.xlsx").is_file() and (folder/b/"gui.xlsx").is_file():
                r=worker("comparar",folder/a/"gui.xlsx",folder/b/"gui.xlsx",folder/f"{a}-{b}.json",1,"",True,limite)
                registrar(f"{a}-{b}",r)
    if args.categoria in ("todo","estres"):
        detener=False
        for n in (10000,50000,100000,250000,500000):
            if n>args.max_estres:break
            ident=f"QA-ESTRES-{n}"
            if detener:
                registrar(ident,{"estado":"no ejecutado","motivo":"Escalada detenida"})
                continue
            p=folder/f"estress-{n}.xlsx"
            g=worker("estres",p,p,folder/f"generacion-{n}.json",n,"Menores",False,limite)
            if g["estado"]!="aprobado":
                registrar(ident,g);detener=True;continue
            r=caso(folder,ident,p,"Menores",n,True,limite,False,cli=False)
            registrar(ident,{"estado":estado(r),"resultados":r,"generacion":g})
            detener=estado(r)!="aprobado"
    print("Resultados locales:",folder,flush=True)
    return 1 if any(item["estado"] in ("fallido","bloqueado") for item in results["casos"].values()) else 0

if __name__=="__main__":raise SystemExit(main())
