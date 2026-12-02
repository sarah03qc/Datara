"""Normaliza únicamente los originales públicos declarados en fuentes.py."""
import csv
from collections import defaultdict
from io import TextIOWrapper
from pathlib import PurePosixPath
import re
import unicodedata
from zipfile import ZipFile
from openpyxl import load_workbook
from nombres import canon, valido
from .fuentes import FUENTES, ORIGINALES
from .preparar import Registro, maestro

def clave(valor):
    return re.sub("[^a-z0-9]+", "", "".join(
        c for c in unicodedata.normalize("NFKD", str(valor).lower())
        if not unicodedata.combining(c)
    ))

def sexo(valor):
    k = clave(valor)
    if k in {"m", "m1", "masculino", "hombre", "varon", "varones", "hombres"}:
        return 0
    if k in {"f", "femenino", "mujer", "mujeres", "femenina"}:
        return 1
    if k in {"na", "x", "noespecificado", "nobinario", "indeterminado"}:
        return None
    raise ValueError("Etiqueta de sexo sin equivalencia explícita.")

def ssa(path, zona):
    with ZipFile(path) as z:
        if sum(i.file_size for i in z.infolist()) > 250_000_000:
            raise ValueError("ZIP SSA fuera de límites.")
        for member in sorted(z.namelist()):
            leaf = PurePosixPath(member).name.lower()
            year = re.fullmatch(r"yob(\d{4})\.txt", leaf)
            if not (zona == "US" and year or zona == "PR" and leaf == "pr.txt"):
                continue
            with z.open(member) as file:
                for row in csv.reader(TextIOWrapper(file, encoding="utf-8-sig")):
                    if zona == "US":
                        name, label, count = row
                        y = year[1]
                    else:
                        territory, label, y, name, count = row
                        if territory != "PR":
                            raise ValueError("Fila ajena a Puerto Rico.")
                    yield name, int(y), sexo(label), int(count), (), 4

ALIAS = {
    "nombre": {"nombre", "nombres", "nombrepropio", "nombredepila", "nombrebebe"},
    "sexo": {"sexo", "sex", "genero"},
    "anio": {"anio", "ano", "year", "anionacimiento", "anoderegistro", "anionac"},
    "cantidad": {"cantidad", "frecuencia", "total", "conteo", "registros", "nacimientos",
                 "cantidadnacimientos", "cantidadnombres", "frecuenciaabsoluta", "personas"},
}

def indices(head):
    return {field: next((i for i, k in enumerate(head) if k in names), None)
            for field, names in ALIAS.items()}

def csv_publico(path, zona):
    # Inspección del encabezado antes de consumir filas.
    with path.open("rb") as f:
        muestra = f.read(65536)
    encoding = "utf-8-sig"
    try:
        import codecs
        codecs.getincrementaldecoder(encoding)().decode(muestra, final=False)
    except UnicodeDecodeError:
        encoding = "cp1252"
    with path.open(encoding=encoding, newline="") as f:
        reader = csv.reader(f, dialect=csv.Sniffer().sniff(f.readline(), delimiters=",;\t"))
        f.seek(0)
        head = [clave(v) for v in next(reader)]
        cols = indices(head)
        if any(i is None for i in cols.values()):
            raise ValueError(f"{zona}: encabezado no reconocido: {head}")
        geo = [i for i,k in enumerate(head) if k.startswith(("provinc", "provinic", "alcaldia", "mes"))]
        if zona == "AR" and not geo:
            raise ValueError(f"{zona}: faltan estratos de publicación.")
        for row in reader:
            if not row:
                continue
            if zona == "AR" and "provinciaid" in head and row[head.index("provinciaid")] == "99":
                continue  # Total nacional ya contenido en provincias.
            def valor(campo):
                return row[cols[campo]]
            yield (valor("nombre"), int(valor("anio")), sexo(valor("sexo")),
                   int(valor("cantidad")), tuple(row[i] for i in geo),
                   0 if zona in {"MX", "UY"} else None)

def residentes_ine(path):
    libro = load_workbook(path, read_only=True, data_only=True)
    try:
        encontrados = set()
        for hoja in libro:
            label = next((i for regex,i in (("mujer|femenin",1),("hombre|masculin|varon",0))
                          if re.search(regex, clave(hoja.title))), None)
            if label is None:
                continue
            rows = iter(hoja.values)
            for row in rows:
                cols = indices([clave(v) for v in row])
                if cols["nombre"] is not None and cols["cantidad"] is not None:
                    break
            else:
                continue
            encontrados.add(label)
            for row in rows:
                nombre, count = (row[cols[k]] for k in ("nombre","cantidad"))
                if isinstance(nombre,str) and isinstance(count,(int,float)) and int(count)==count:
                    # 2025 identifica el corte transversal, no un año de nacimiento.
                    yield nombre, 2025, label, int(count), (), 19
        if encontrados != {0,1}:
            raise ValueError("INE: se requieren tablas identificables de ambos sexos.")
    finally:
        libro.close()

def importar(path, zona):
    if zona in {"US","PR"}:
        rows = ssa(path,zona)
    elif zona == "ES":
        rows = residentes_ine(path)
    else:
        rows = csv_publico(path,zona)
    datos = defaultdict(lambda:[0,0])
    cortes = {}
    for nombre, year, etiqueta, count, estrato, corte in rows:
        n = canon(nombre)
        if etiqueta is None or not valido(n) or not 1880 <= year <= 2100 or count <= 0:
            continue
        datos[n,year][etiqueta] += count
        key = year, etiqueta, estrato
        cortes[key] = corte if corte is not None else min(cortes.get(key,count),count)
    if not datos or {s for y,s,g in cortes} != {0,1}:
        raise ValueError(f"{zona}: no se recuperaron frecuencias de ambos sexos.")
    cotas = defaultdict(int)
    for (year, etiqueta, _), corte in cortes.items():
        cotas[year,etiqueta] += corte

    return [Registro(n,zona,y,m,f,cotas[y,0],cotas[y,1])
            for (n,y),(m,f) in sorted(datos.items())]

def corpus(carpeta=ORIGINALES, excluir=()):
    masivos = {}
    for zona, fuente in FUENTES.items():
        if zona in excluir:
            continue
        path = carpeta / fuente.archivo
        if path.is_file():
            masivos[zona] = importar(path,zona)
    filas = [r for r in maestro() if r.fuente not in masivos]
    for registros in masivos.values():
        filas.extend(registros)
    return filas, tuple(masivos)
