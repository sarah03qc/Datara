"""Prepara, evalúa y entrena un candidato sin cambiar el modelo activo."""
import argparse
from collections import Counter, defaultdict
import csv
import hashlib
import json
from pathlib import Path
from statistics import median
from time import perf_counter

from nombres import probabilidad
from .entrenar import ajustar, evaluar, particion
from .fuentes import FUENTES, ORIGINALES
from .preparar import maestro
from .preparar_masivos import corpus

MODELO_ORIGINAL = Path(__file__).resolve().parent.parent/"modelos"/"asociaciones-sprint-2.json"

def cohorte(r):
    return r.fuente != "ES"

def escenarios(test):
    yield "canónico", test, lambda r: particion(r.nombre)<8, lambda r: particion(r.nombre)>=8
    yield "temporal", test, lambda r: cohorte(r) and r.periodo<2023, lambda r: cohorte(r) and r.periodo>=2023
    for fuente in sorted({r.fuente for r in test}):
        yield "geográfico " + fuente, test, lambda r: r.fuente!=fuente, lambda r: r.fuente==fuente
    counts = defaultdict(lambda:[0,0])
    for r in test:
        counts[r.nombre][0]+=r.m
        counts[r.nombre][1]+=r.f
    ambiguos = {n for n,(m,f) in counts.items() if min(m,f)/(m+f)>=.15}
    yield "ambiguos excluidos", test, lambda r: r.nombre not in ambiguos, lambda r: r.nombre in ambiguos

class Comparacion:
    def __init__(self, writer, corpus, version):
        self.writer = writer
        self.labels = corpus,version

    def writerow(self, row):
        self.writer.writerow([*self.labels,*row])

def hash_archivo(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()

def tiempo(modelo,nombres):
    medidas=[]
    for _ in range(5):
        inicio=perf_counter()
        for nombre in nombres:
            probabilidad(modelo,nombre,"hibrido")
        medidas.append((perf_counter()-inicio)*1e6/len(nombres))
    return median(medidas)

def ejecutar(originales,salida, excluir=()):
    anteriores = maestro()
    ampliados, fuentes = corpus(originales, excluir)
    if not fuentes:
        raise ValueError("Sin originales masivos. El modelo del Sprint 2 queda activo.")
    if len({r.nombre for r in ampliados}) <= len({r.nombre for r in anteriores}):
        raise ValueError("Los archivos disponibles no amplían el vocabulario.")
    pesos = {codigo:fuente.peso for codigo,fuente in FUENTES.items()}
    salida.mkdir(parents=True, exist_ok=False)
    with (salida/"maestro-ampliado.csv").open("w", encoding="utf-8-sig", newline="") as f:
        writer=csv.writer(f)
        writer.writerow(["nombre","fuente","país","organismo","periodo","tipo periodo","M","F","cota M","cota F","publicación"])
        for r in ampliados:
            fuente=FUENTES[r.fuente]
            legado=r.fuente not in fuentes
            tipo=("corte transversal" if r.fuente=="ES" else "década"
                  if r.fuente=="US" and legado else "año")
            writer.writerow([r.nombre,r.fuente,fuente.pais,fuente.organismo,r.periodo,tipo,
                             r.m,r.f,r.limite_m,r.limite_f,
                             "ranking Sprint 2" if legado else fuente.corte])

    with (salida/"comparacion.csv").open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["corpus común","versión","escenario","método","umbral","grupo","observaciones",
                         "aceptadas","cobertura","abstención","exactitud","riesgo","Brier","ECE","puntuadas"])
        for nombre_set, conjunto in (("Sprint 2",anteriores),("ampliado",ampliados)):
            for ensayo, datos, puede_entrenar, es_prueba in escenarios(conjunto):
                prueba = [r for r in datos if es_prueba(r)]
                if not prueba:
                    continue
                for version, registros, config in (("2",anteriores,None),("2.1",ampliados,pesos)):
                    train = [r for r in registros if puede_entrenar(r)]
                    # Si un conjunto es demasiado pequeño, se registra que no hay ensayo.
                    grupos = Counter(particion(r.nombre) in (0,1) for r in train)
                    if not grupos[True] or not grupos[False]:
                        print(nombre_set, ensayo, version, "sin datos de entrenamiento y calibración suficientes")
                        continue
                    print(nombre_set, ensayo, version, len(train), len(prueba), flush=True)
                    evaluar(train,prueba,ensayo,Comparacion(writer,nombre_set,version),config)
    candidato = ajustar(ampliados,pesos)
    base = json.loads(MODELO_ORIGINAL.read_text(encoding="utf-8"))
    ruta = salida/"asociaciones-candidato.json"
    ruta.write_text(json.dumps(candidato,separators=(",",":"),ensure_ascii=False),encoding="utf-8")
    previo = salida/"asociaciones-sprint-2.json"
    previo.write_bytes(MODELO_ORIGINAL.read_bytes())
    nombres = sorted({r.nombre for r in anteriores if particion(r.nombre)>=8})
    resumen = {
        "fuentes": {z:{"archivo":FUENTES[z].archivo,
                       "sha256":hash_archivo(originales/FUENTES[z].archivo),
                       "filas":sum(r.fuente==z for r in ampliados)} for z in fuentes},
        "umbral": .8,
        "fuentes_excluidas": list(excluir),
        "benchmark": "mismos nombres canónicos del Sprint 2 con hash 8 o 9, mediana de 5 pasadas sin caché",
        "sprint_2":{"nombres":len(base["diccionario"]),"bytes":previo.stat().st_size,"us_por_nombre":tiempo(base,nombres)},
        "sprint_2_1":{"nombres":len(candidato["diccionario"]),"bytes":ruta.stat().st_size,"us_por_nombre":tiempo(candidato,nombres)},
    }
    (salida/"resumen.json").write_text(json.dumps(resumen,ensure_ascii=False,indent=2),encoding="utf-8")
    return resumen

def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--originales",type=Path,default=ORIGINALES)
    cli.add_argument("--excluir", nargs="*", choices=tuple(FUENTES), default=[])
    cli.add_argument("--salida",type=Path,required=True)
    args=cli.parse_args()
    try:
        print(json.dumps(ejecutar(args.originales,args.salida,args.excluir),ensure_ascii=False,indent=2))
    except (OSError,ValueError) as exc:
        cli.exit(2,f"{exc}\n")

if __name__=="__main__":
    main()
