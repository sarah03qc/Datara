"""Generación y cotejo de ENU sintéticos, sin consultar el modelo de nombres."""
import argparse
import hashlib
import json
import os
import re
import tempfile
from pathlib import Path
from time import perf_counter
from zipfile import ZipFile

from lectura import BASE, Reporte, Incompatible
from sinteticos import generar
from openpyxl.utils import get_column_letter

RAIZ = Path(__file__).resolve().parent


def sha(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def comprobar(original, copia, parte, cols, start, cantidad):
    with ZipFile(original) as src, ZipFile(copia) as dst:
        if src.namelist()!=dst.namelist():
            raise Incompatible("El paquete cambió de estructura.")
        for name in src.namelist():
            if name!=parte and src.read(name)!=dst.read(name):
                raise Incompatible("Una parte ajena a las identidades cambió.")
        inicial=src.read(parte)
        final=dst.read(parte)
    c=b"|".join(x.encode() for x in cols)
    patron=rb'(<c r="('+c+rb')(\d+)"[^<>]*?) t="inlineStr"><is><t>([^<>]*)</t></is></c>'
    identidades=set()
    nombres=set()
    def restaurar(m):
        if int(m[3])<start:
            return m[0]
        if m[2].decode()==cols[1]:
            identidades.add(m[4])
        else:
            nombres.add(int(m[3]))
        return m[1]+b'/>'
    restaurado=re.sub(patron,restaurar,final)
    if restaurado!=inicial or len(identidades)!=cantidad or len(nombres)!=cantidad:
        raise Incompatible("El cotejo exacto de identidades y estructura falló.")
    filas=len(re.findall(rb'<row\b',inicial))
    combinaciones=len(re.findall(rb'<mergeCell\b',inicial))
    del inicial,final,restaurado,identidades,nombres
    rep=Reporte(copia)
    try:
        leidos=0
        for r,v,_ in rep.registros():
            if not v.get(BASE[3]) or v.get(BASE[4])!=f"DEV-{rep.group[:3].upper()}-{r:07}":
                raise Incompatible("Identidad sintética ausente o incompatible.")
            leidos+=1
        if leidos!=cantidad:
            raise Incompatible("Cambió la cardinalidad lógica.")
        return {"filas_fisicas_xml":filas,"rangos_combinados":combinaciones,
                "registros_releidos_motor":leidos,"grupo":rep.group,
                "cotejo_xml_exactitud":True,"identificaciones_unicas":True}
    finally:
        rep.wb.close()


def generar_archivo(original,directorio,semilla):
    destino=directorio/(original.stem+" - sintético.xlsx")
    reporte=destino.with_suffix(".json")
    if destino.exists() or reporte.exists():
        raise FileExistsError("El resultado ya existe.")
    huella=sha(original)
    stats={"archivo":original.name,"semilla":semilla,"bytes_original":original.stat().st_size,
           "sha256_original_antes":huella}
    with tempfile.NamedTemporaryFile(dir=directorio,suffix=".xlsx",delete=False) as f:
        temporal=Path(f.name)
    try:
        inicio=perf_counter()
        rep=Reporte(original)
        try:
            parte=rep.part
            start=rep.start
            cols=[get_column_letter(rep.cols[k]+1) for k in BASE[3:5]]
            cantidad=generar(rep,temporal,semilla,stats)
        finally:
            rep.wb.close()
        del rep
        stats["segundos_generacion"]=round(perf_counter()-inicio,2)
        print(original.name, "generados", cantidad, "inicia cotejo",flush=True)
        inicio=perf_counter()
        stats.update(comprobar(original,temporal,parte,cols,start,cantidad))
        stats["segundos_verificacion"]=round(perf_counter()-inicio,2)
        stats["sha256_original_despues"]=sha(original)
        if stats["sha256_original_despues"]!=huella:
            raise Incompatible("El original cambió durante la operación.")
        stats["bytes_modificado"]=temporal.stat().st_size
        stats["sha256_modificado"]=sha(temporal)
        try:
            import psutil
            info=psutil.Process().memory_info()
            stats["pico_proceso_MiB"]=round(getattr(info,"peak_wset",info.rss)/2**20,2)
        except ImportError:
            pass
        if os.name=="nt":
            temporal.rename(destino)
        else:
            os.link(temporal,destino)
        with reporte.open("x",encoding="utf8") as f:
            json.dump(stats,f,ensure_ascii=False,indent=2)
        print(json.dumps(stats,ensure_ascii=False),flush=True)
        return stats
    finally:
        temporal.unlink(missing_ok=True)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--semilla",type=int,default=13)
    parser.add_argument("--archivo",type=Path,help="Nombre de un original concreto")
    args=parser.parse_args()
    entrada=RAIZ/"excels_originales"
    salida=RAIZ/"excels_modificados"
    archivos=sorted(entrada.glob("*.xlsx"))
    if args.archivo:
        archivos=[p for p in archivos if p.name==args.archivo.name]
    if not archivos:
        parser.error("No se encontraron originales.")
    salida.mkdir(exist_ok=True)
    grupos=[]
    for p in archivos:
        stats=generar_archivo(p,salida,args.semilla)
        grupos.append(stats["grupo"])
    if len(grupos)!=len(set(grupos)):
        raise Incompatible("Se repite grupo etario; revisar unicidad entre archivos.")


if __name__=="__main__":
    main()
