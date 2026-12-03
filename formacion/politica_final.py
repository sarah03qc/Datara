"""Ponderación, veto de ambigüedad y selección del umbral de respaldo."""
from collections import defaultdict
import math
from nombres import respaldo

# Presupuestos relativos fijados antes de la evaluación. AR es un ranking.
PESOS = {"MX": 3., "UY": 2., "PR": 3., "AR": .5, "US": 1.}
UMBRALES = (.80, .90, .95, .98, .99, 1.01)


def evidencia_final(filas, particion):
    grupos = defaultdict(lambda: [0., 0., 0., 0., 0, 0])
    ultimo = {}
    globales = defaultdict(lambda: [0, 0])
    for r in filas:
        ultimo[r.fuente] = max(ultimo.get(r.fuente, r.periodo), r.periodo)
    reciente = max(ultimo.values(), default=2025)
    for r in filas:
        g = grupos[r.nombre, r.fuente]
        peso = 2 ** ((r.periodo - ultimo[r.fuente]) / 9)
        g[0] += peso * r.m
        g[1] += peso * r.f
        g[2] += peso * r.limite_m if not r.m else 0
        g[3] += peso * r.limite_f if not r.f else 0
        g[4] += r.m
        g[5] += r.f
        globales[r.nombre][0] += r.m
        globales[r.nombre][1] += r.f
    # Atenuación entre fuentes con piso para las series históricas.
    nominal = {s: PESOS[s] * max(.35, 2 ** ((y-reciente)/18)) for s,y in ultimo.items()}
    normalizadores = defaultdict(float)
    nombres = defaultdict(list)
    for (n,s),(m,f,om,of,rm,rf) in grupos.items():
        soporte = min(1., (m+f)/100)
        p = (f+2)/(m+f+4)
        limite = ((f+2)/(m+f+om+4) if p>.5 else (f+of+2)/(m+f+of+4))
        limite = max(.5,limite) if p>.5 else min(.5,limite)
        # Tanto la proporción histórica como la reciente pueden exigir abstención.
        ambigua = min(rm,rf)/(rm+rf)>=.15 or (.15 <= p <= .85 and m+f>=20)
        nombres[n].append((s,p,limite,soporte,ambigua))
        if particion(n) not in (0,1,2,3):
            normalizadores[s] += soporte
    dic, objetivos = {}, {}
    masas = defaultdict(float)
    vetos = set()
    for n, zonas in nombres.items():
        pesos = [nominal[s]*c for s,p,l,c,a in zonas]
        total = sum(pesos)
        prob = sum(w*z[1] for w,z in zip(pesos,zonas))/total
        dic[n] = sum(w*z[2] for w,z in zip(pesos,zonas))/total
        m,f = globales[n]
        if (min(m,f)/(m+f)>=.15 or any(z[4] for z in zonas)
                or (min(z[1] for z in zonas)<.35 and max(z[1] for z in zonas)>.65)):
            dic[n] = .5
            vetos.add(n)
        aportes = [nominal[s]*c/max(normalizadores[s],1.) for s,p,l,c,a in zonas]
        # Los presupuestos se distribuyen aditivamente entre nombres de cada fuente.
        # Factor común conserva un orden de magnitud adecuado para la regresión.
        peso = 10000 * sum(aportes)
        objetivo = sum(a*z[1] for a,z in zip(aportes,zonas))/sum(aportes)
        objetivos[n] = (objetivo, peso)
        if particion(n) not in (0,1,2,3):
            for a,z in zip(aportes,zonas):
                masas[z[0]] += 10000*a
    return dic, objetivos, {"nominal": PESOS, "ajustado_recencia": nominal,
                            "masa_ajuste": dict(masas), "vetos": len(vetos)}


def seleccionar(modelo, filas, particion):
    """Hashes 2/3 reservados exclusivamente para seleccionar el umbral."""
    grupos = defaultdict(lambda: [0,0])
    for r in filas:
        if particion(r.nombre) in (2,3):
            grupos[r.nombre,r.fuente][0] += r.m
            grupos[r.nombre,r.fuente][1] += r.f
    scores = {n:respaldo(modelo,n) for n,s in grupos}
    resultados = []
    for t in UMBRALES:
        fuentes = defaultdict(lambda:[0,0,0.,0,0])
        for (n,s),(m,f) in grupos.items():
            p = scores[n]
            a = fuentes[s]
            amb = min(m,f)/(m+f)>=.15
            a[0] += 1
            a[3] += amb
            if p is not None and max(p,1-p)>=t:
                a[1] += 1
                a[2] += (f if p>.5 else m)/(m+f)
                a[4] += amb
        cobertura = sum(a[1]/a[0] for a in fuentes.values())/len(fuentes)
        exactitud = [a[2]/a[1] for a in fuentes.values() if a[1]]
        amb = [a[4]/a[3] for a in fuentes.values() if a[3]]
        resultados.append({"umbral":t,"cobertura_macro":cobertura,
                            "exactitud_macro":sum(exactitud)/len(exactitud) if exactitud else None,
                            "cobertura_ambigua_macro":sum(amb)/len(amb) if amb else 0.,
                            "fuentes_con_aceptados":len(exactitud)})
    validos = [r for r in resultados if r["umbral"]>=.90 and r["exactitud_macro"] is not None
               and r["exactitud_macro"]>=.95 and r["cobertura_ambigua_macro"]<=.10]
    elegido = max(validos,key=lambda r:r["cobertura_macro"])["umbral"] if validos else 1.01
    return elegido,resultados
