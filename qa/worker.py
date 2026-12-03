"""Proceso aislado de prueba de GUI o CLI. Los datos no salen del equipo."""
import argparse
import sys
from pathlib import Path
from time import perf_counter, sleep
import json
from unittest.mock import patch
import os

INICIO=perf_counter()
INTENTOS=[]
def sin_red(evento,args):
    if evento.startswith("socket.") or evento in {"subprocess.Popen","os.system","os.spawn","os.exec","os.startfile"}:
        INTENTOS.append(evento)
        raise PermissionError("Operación externa bloqueada por QA")
sys.addaudithook(sin_red)

def ejecutar_gui(entrada,salida,sexo,grupo,esperados):
    os.environ.setdefault("QT_QPA_PLATFORM","windows" if os.name=="nt" else "offscreen")
    from PySide6.QtWidgets import QApplication,QFileDialog
    from PySide6.QtCore import QTimer,Qt
    from PySide6.QtTest import QTest
    from gui.ventana import Ventana
    from gui.tema import fuente
    from nombres import clasificador
    import nombres
    from gui import trabajo
    app=QApplication([])
    app.setQuitOnLastWindowClosed(False)
    app.setFont(fuente())
    v=Ventana()
    v.show();app.processEvents()
    inicio=perf_counter()-INICIO
    intervalos=[];ultimo=perf_counter()
    def tick():
        nonlocal ultimo
        ahora=perf_counter();intervalos.append(ahora-ultimo);ultimo=ahora
    timer=QTimer()
    timer.setInterval(50);timer.timeout.connect(tick);timer.start()
    def esperar():
        limite=perf_counter()+1800
        while v.hilo is not None:
            app.processEvents()
            sleep(.01)
            if perf_counter()>limite:raise TimeoutError("Hilo sin finalizar")
    cargas=[]
    def medir(*a,**kw):
        t=perf_counter();r=clasificador(*a,**kw);cargas.append(perf_counter()-t);return r
    t=perf_counter()
    with patch.object(QFileDialog,"getOpenFileName",return_value=(str(entrada),"")):
        QTest.mouseClick(v.zona.elegir,Qt.MouseButton.LeftButton)
    esperar()
    validacion=perf_counter()-t
    assert v.archivo_validado is not None and v.archivo_validado["grupo"]==grupo and v.procesar.isEnabled()
    if sexo:QTest.mouseClick(v.sexo,Qt.MouseButton.LeftButton)
    assert v.sexo.isChecked()==sexo
    t=perf_counter()
    with patch.object(QFileDialog,"getSaveFileName",return_value=(str(salida),"")),patch.object(nombres,"clasificador",side_effect=medir):
        QTest.mouseClick(v.procesar,Qt.MouseButton.LeftButton)
        assert v.hilo is not None and not v.procesar.isEnabled()
        # El procesamiento en curso debe rechazar un segundo inicio y el cierre.
        hilo=v.hilo
        v.procesar_en(salida.with_name("simultaneo.xlsx"))
        assert v.hilo is hilo
        assert not v.close()
        esperar()
    procesamiento=perf_counter()-t
    assert v.destino==salida and v.zona.paginas.currentWidget() is v.zona.exito
    assert str(esperados) in v.zona.resultado.text().replace(".","")
    assert v.hilo is None and v.trabajo is None
    assert not salida.with_name("simultaneo.xlsx").exists()
    assert not list(salida.parent.glob("*.tmp"))
    timer.stop();v.close();app.processEvents()
    return {"inicio_s":inicio,"validacion_s":validacion,"procesamiento_s":procesamiento,
            "modelo_s":sum(cargas),"cargas_modelo":len(cargas),"segundo_inicio_rechazado":True,
            "cierre_en_trabajo_rechazado":True,"hilo_liberado":True,"ticks":len(intervalos),
            "max_intervalo_eventos_s":max(intervalos,default=0),
            "intervalos_mayores_1s":sum(x>1 for x in intervalos)}

def ejecutar_cli(entrada,salida,sexo):
    import runpy
    import nombres
    import lectura
    original=nombres.clasificador;cargas=[]
    original_reporte=lectura.Reporte;validaciones=[]
    def medir_reporte(*a,**kw):
        t=perf_counter();r=original_reporte(*a,**kw);validaciones.append(perf_counter()-t);return r
    def medir(*a,**kw):
        t=perf_counter();r=original(*a,**kw);cargas.append(perf_counter()-t);return r
    sys.argv=["datara.py","procesar",str(entrada),str(salida)]+(["--sexo-estimado"] if sexo else [])
    t=perf_counter()
    with patch.object(nombres,"clasificador",side_effect=medir),patch.object(lectura,"Reporte",side_effect=medir_reporte):
        runpy.run_module("datara",run_name="__main__")
    return {"inicio_s":t-INICIO,"validacion_s":sum(validaciones),"procesamiento_s":perf_counter()-t,
            "modelo_s":sum(cargas),"cargas_modelo":len(cargas)}

def main():
    cli=argparse.ArgumentParser()
    cli.add_argument("modo",choices=("gui","cli","verificar","comparar","estres"))
    cli.add_argument("entrada",type=Path);cli.add_argument("salida",type=Path)
    cli.add_argument("metricas",type=Path)
    cli.add_argument("--sexo",action="store_true")
    cli.add_argument("--replay",action="store_true")
    cli.add_argument("--grupo",default="Menores")
    cli.add_argument("--registros",type=int,required=True)
    args=cli.parse_args()
    import psutil
    proceso=psutil.Process()
    rss=proceso.memory_info().rss
    c0=proceso.cpu_times()
    result={"estado":"fallido"}
    try:
        from .integridad import sha
        if args.modo=="estres":
            from .estres import crear
            crear(args.entrada,args.registros,args.grupo)
            result={"estado":"aprobado","bytes":args.entrada.stat().st_size}
        elif args.modo=="comparar":
            from .integridad import iguales
            result={"estado":"aprobado",**iguales(args.entrada,args.salida,args.sexo)}
        elif args.modo=="verificar":
            from .integridad import cotejar
            result={"estado":"aprobado",**cotejar(args.entrada,args.salida,args.registros,args.sexo,args.replay)}
        else:
            antes=sha(args.entrada)
            result=ejecutar_gui(args.entrada,args.salida,args.sexo,args.grupo,args.registros) if args.modo=="gui" else ejecutar_cli(args.entrada,args.salida,args.sexo)
            despues=sha(args.entrada)
            assert antes==despues
            result.update({"estado":"aprobado","sha_entrada_antes":antes,"sha_entrada_despues":despues,
                           "bytes_salida":args.salida.stat().st_size,"sha_salida":sha(args.salida),
                           "registros_s":args.registros/result["procesamiento_s"]})
            if args.modo=="gui" and (result["ticks"]==0 or result["max_intervalo_eventos_s"]>1):
                result["estado"]="fallido"
                result["motivo"]="Bucle Qt sin pulsos o intervalo superior a 1 s"
    except (Exception,SystemExit) as exc:
        result={"estado":"fallido","tipo_error":type(exc).__name__}
    finally:
        c1=proceso.cpu_times();info=proceso.memory_info()
        result.update({"total_s":perf_counter()-INICIO,"ram_inicial_MiB":rss/2**20,
                       "ram_final_MiB":info.rss/2**20,"pico_proceso_MiB":getattr(info,"peak_wset",info.rss)/2**20,
                       "cpu_s":c1.user+c1.system-c0.user-c0.system,
                       "intentos_externos_bloqueados":INTENTOS})
        if INTENTOS:result["estado"]="fallido"
        args.metricas.write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding="utf8")
    return 0 if result["estado"]=="aprobado" else 1

if __name__=="__main__":raise SystemExit(main())
