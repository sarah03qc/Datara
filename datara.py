import argparse,os,tempfile,time
from pathlib import Path
from lectura import Reporte,Incompatible
from transformar import cargar
from exportar import exportar

def ejecutar(accion,entrada,salida,semilla=13,reglas=Path(__file__).with_name("reglas.json"), sexo_estimado=False, umbral=0.80, modelo=None):
    entrada,salida=Path(entrada),Path(salida)
    if any(p.suffix.lower()!=".xlsx" for p in (entrada,salida)): raise Incompatible("Se requiere extensión XLSX.")
    if salida.exists() or entrada.resolve()==salida.resolve(): raise Incompatible("El destino ya existe.")
    if accion not in ("procesar","sintetizar"): raise Incompatible("Acción desconocida.")
    estimar = None
    if sexo_estimado:
        if accion != "procesar" or not 0.5 < umbral <= 1:
            raise Incompatible("Revise la acción y el umbral de clasificación.")
        from nombres import clasificador
        estimar = clasificador(umbral, modelo) if modelo is not None else clasificador(umbral)
    rep=Reporte(entrada)
    try:
        with tempfile.NamedTemporaryFile(dir=salida.parent,suffix=".tmp",delete=False) as f: temp=Path(f.name)
        try:
            if accion=="sintetizar":
                from sinteticos import generar
                result=generar(rep,temp,semilla)
            else:
                result=exportar(rep,temp,cargar(reglas),estimar)
            if os.name=="nt": os.rename(temp,salida)
            else: os.link(temp,salida)
            return result
        finally: temp.unlink(missing_ok=True)
    finally: rep.wb.close()

if __name__=="__main__":
    parser=argparse.ArgumentParser(description="Motor local ENU")
    parser.add_argument("accion",choices=["procesar","sintetizar"])
    parser.add_argument("entrada",type=Path)
    parser.add_argument("salida",type=Path)
    parser.add_argument("--semilla",type=int,default=13)
    parser.add_argument("--reglas",type=Path,default=Path(__file__).with_name("reglas.json"))
    parser.add_argument("--sexo-estimado", action="store_true", help="Añadir la asociación convencional estimada del nombre")
    parser.add_argument("--umbral", type=float, default=0.80)
    parser.add_argument("--modelo", type=Path, help="Ruta opcional del modelo de nombres para evaluación")
    args=parser.parse_args()
    try:
        t=time.perf_counter()
        result=ejecutar(**vars(args))
        print(result,round(time.perf_counter()-t,2),"s")
    except Incompatible as e: parser.exit(2,str(e)+"\n")
    except Exception as e: parser.exit(2,"No se pudo leer o escribir el archivo ("+type(e).__name__+").\n")
