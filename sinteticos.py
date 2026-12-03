import random,re
from collections import Counter
from xml.sax.saxutils import escape
from zipfile import ZipFile, ZIP_DEFLATED
from openpyxl.utils import get_column_letter
from lectura import BASE,Incompatible

# Componentes redactados manualmente, independientes de cualquier corpus de entrenamiento.
NOMBRES = {
    "habitual": ("Ana María Lucía Sofía Valentina Camila Daniela Gabriela Elena Isabel Natalia Andrea "
                 "Carolina Paola Laura Alejandra Beatriz Fernanda Patricia Cristina Claudia Marcela "
                 "Julia Rosa Teresa Adriana Alicia Mónica Sandra Verónica Diana Estela Emma Aurora "
                 "Juan José Carlos Luis Miguel Pablo Diego Andrés Daniel David Javier Pedro Rafael "
                 "Gabriel Manuel Jorge Mario Sergio Ricardo Alejandro Alberto Roberto Antonio Felipe "
                 "Eduardo Esteban Sebastián Nicolás Emilio Mateo Santiago Samuel Daniel Martín Tomás "
                 "Francisco Fernando Gonzalo Oscar Raúl Víctor Mauricio Leonardo Rodrigo Adrián").split(),
    "ambiguo": "Alex Ariel Sasha Noel Sol René Andrea Morgan Robin Taylor Jordan Alexis Dana Charlie Cruz Paz".split(),
    "internacional": "Amira Amina Leila Yasmin Zainab Priya Anika Mei Lin Noura Aisha Hana Greta Ingrid Freya Astrid Yuki Akira Omar Samir Karim Farid Malik Hassan Amir Ravi Arjun Kenji Hiro Kai Liam Ethan Noah Dylan Oliver Luca Enzo Thiago".split(),
    "poco frecuente": "Yerlin Itzel Yadira Isaías Alonso Fiorella Dámaris Mikael Noelia Aitana Ainhoa Zaira Yaretzi Ixchel Nerea Elodia Celestina Eulalia Melina Iria Amancay Arlet Amaya Briseida Ciro Lázaro Elías Eliseo Nahuel Nereo Elian Efraín Uriel Iker Eneas Tadeo Anselmo Lisandro Ovidio".split(),
}
APELLIDOS = ("Vargas Mora Araya Solano Quesada Salas Chaves Alvarado Brenes Cordero Castro Venegas Porras Amador "
             "Zúñiga Chinchilla Rojas Jiménez Rodríguez Fernández Ramírez Méndez Herrera Aguilar León "
             "Vega Campos Navarro Montero Núñez Alfaro González Soto Valverde Acuña Arias Calderón "
             "Barquero Ureña Cerdas Madrigal Villalobos Fallas Miranda Pacheco Zamora Obando "
             "Murillo Morales Gómez Molina Romero Serrano García López Pérez Ruiz Delgado Fuentes "
             "Medina Torres Silva Santos Pereira Rossi Bianchi Dubois Nguyen Chen Singh Khan Haddad "
             "Salazar Valdés Rivas Escobar Carrillo Espinoza Montoya Ibarra Palma").split()
APELLIDOS_COMPUESTOS = ("De la Cruz", "De los Ángeles", "Del Valle", "De León", "San Martín",
                        "De la O", "De la Torre", "De Silva", "García-López", "Ruiz-Mora")
INICIO = "Al An Ar Bel Ca Cel Da Del El Em En Fa Fi Ga Il In Ja Ka La Le Li Lu Ma Mar Na Ne No Ra Re Ri Sa Se Ta Te Vi Ya Za".split()
MEDIO = "ba be bi ca ce ci da de di el en fa fe ga ge ia ie il la le li lo lu ma me mi na ne ni no ra re ri ro sa se si ta te ti va ve ya ze".split()
FINAL = "a an ar as ea el en er es ia iel ina io is it na ne nia no on ora os ra ria ro sa se siel ta ya".split()
SIN_TILDES = str.maketrans("ÁÉÍÓÚÜáéíóúü","AEIOUUaeiouu")


def ficticio(rng):
    estrategia=rng.choices(("habitual","ambiguo","internacional","poco frecuente","inventado"),
                           weights=(43,9,14,14,20))[0]
    if estrategia=="inventado":
        pila=rng.choice(INICIO)+rng.choice(MEDIO)+rng.choice(FINAL)
    else:
        pila=rng.choice(NOMBRES[estrategia])
    compuesto=rng.random()<.30
    if compuesto:
        pila+=" "+rng.choice(NOMBRES["habitual"] if rng.random()<.75 else NOMBRES["poco frecuente"])
    apellidos=[rng.choice(APELLIDOS_COMPUESTOS if rng.random()<.12 else APELLIDOS)
               for _ in range(1 if rng.random()<.08 else 2)]
    nombre=" ".join([pila,*apellidos])
    variantes=[]
    if rng.random()<.16:
        cambiado=nombre.translate(SIN_TILDES)
        if cambiado!=nombre:
            variantes.append("sin tildes")
            nombre=cambiado
    caja=rng.random()
    if caja<.12:
        nombre=nombre.upper()
        variantes.append("mayúsculas")
    elif caja<.16:
        nombre=nombre.lower()
        variantes.append("minúsculas")
    if rng.random()<.08:
        nombre=nombre.replace(" ","  ",1)
        variantes.append("espacios dobles")
    return nombre,pila,estrategia,compuesto,variantes,any(" " in a or "-" in a for a in apellidos)

def generar(rep,out,seed,estadisticas=None):
    rng=random.Random(f"{seed}:{rep.group}")
    anchors=set()
    for r,v,_ in rep.registros():
        if any(k in v for k in BASE[3:5]): raise Incompatible("Se requiere una fuente con identidades vacías.")
        anchors.add(r)
    cols=[get_column_letter(rep.cols[k]+1).encode() for k in BASE[3:5]]
    # Las columnas de identidad deben estar vacías también en continuaciones.
    abiertas=rb'<c r="('+b'|'.join(cols)+rb')(\d+)"[^<>]*?(?:/>|>(.*?)</c>)'
    if any(int(m[2])>=rep.start and m[3] is not None for m in re.finditer(abiertas,rep.xml,re.S)):
        raise Incompatible("Hay una celda de identidad no vacía o no compatible.")
    pattern=rb'<c r="('+b'|'.join(cols)+rb')(\d+)"([^<>]*)/>'
    changed=[0,0]
    estrategias, tipos, variaciones=Counter(),Counter(),Counter()
    pilas, completos, completos_exactos=set(),set(),set()
    apellidos_compuestos=0
    def fill(m):
        nonlocal apellidos_compuestos
        r=int(m[2])
        if r not in anchors: return m[0]
        i=cols.index(m[1])
        if i==0:
            value,pila,estrategia,compuesto,variantes,ap_compuesto=ficticio(rng)
            estrategias[estrategia]+=1
            tipos["compuesto" if compuesto else "simple"]+=1
            variaciones.update(variantes)
            apellidos_compuestos+=ap_compuesto
            pilas.add(pila.casefold())
            completos_exactos.add(value)
            completos.add(" ".join(value.casefold().translate(SIN_TILDES).split()))
        else:
            value=f"DEV-{rep.group[:3].upper()}-{r:07}"
        changed[i]+=1
        return m[0][:-2]+b' t="inlineStr"><is><t>'+escape(value).encode("utf8")+b'</t></is></c>'
    data=re.sub(pattern,fill,rep.xml)
    if changed!=[len(anchors)]*2: raise Incompatible("Celdas de identidad incompatibles con la plantilla.")
    with ZipFile(rep.path) as src,ZipFile(out,"w",ZIP_DEFLATED) as dst:
        for entry in src.infolist():
            dst.writestr(entry,data if entry.filename==rep.part else src.read(entry))
    if estadisticas is not None:
        estadisticas.update({"registros":len(anchors),"nombres_generados":changed[0],
                             "identificaciones_generadas":changed[1],
                             "pilas_distintas":len(pilas),"completos_distintos":len(completos_exactos),
                             "completos_distintos_normalizados":len(completos),
                             "estrategias":dict(estrategias),"tipos":dict(tipos),
                             "variaciones":dict(variaciones),"apellidos_compuestos":apellidos_compuestos})
    return len(anchors)
