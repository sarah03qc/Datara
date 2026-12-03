"""QA complementario local; no ejecuta la campaña nacional ni estrés completo."""
import argparse
import contextlib
import gc
import io
import json
import os
import tempfile
import threading
from datetime import datetime
from pathlib import Path
from time import monotonic, sleep
from unittest.mock import patch

import psutil
from .worker import INTENTOS


def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--nacionales',action='store_true',help='Tres procesos en una misma ventana: mayores, menores, mayores')
    args=cli.parse_args()
    raiz=Path(__file__).resolve().parents[1]
    carpeta=raiz/'Resultados QA'/('cierre-'+datetime.now().strftime('%Y%m%d-%H%M%S-%f'))
    carpeta.mkdir(parents=True)
    temporal=carpeta/'temporales';temporal.mkdir()
    tempfile.tempdir=str(temporal)
    os.environ.setdefault('QT_QPA_PLATFORM','windows' if os.name=='nt' else 'offscreen')
    from PySide6.QtCore import QCoreApplication,QEvent,QThread,qInstallMessageHandler
    from PySide6.QtWidgets import QApplication,QFileDialog
    from gui.ventana import Ventana
    from gui.tema import fuente
    from openpyxl import Workbook,load_workbook
    from lectura import BASE,IND,MOD
    import exportar
    from .integridad import sha
    marca='QAIDENTIDADFICTICIA982731'
    nombre='QA NOMBRE PRIVADO FICTICIO'
    log=io.StringIO();mensajes=[];observaciones=[];red_error=[];muestras=[0]
    detener=threading.Event();proc=psutil.Process()
    def vigilar():
        while not detener.is_set():
            try:
                consultar=getattr(proc,'net_connections',None) or proc.connections
                conexiones=consultar(kind='inet')
                muestras[0]+=1
                observaciones.extend((c.type,c.status) for c in conexiones if c.raddr)
            except (psutil.Error,OSError,AttributeError,RuntimeError) as exc:
                red_error.append(type(exc).__name__)
            detener.wait(.15)
    vigilante=threading.Thread(target=vigilar,daemon=True);vigilante.start()
    anterior=qInstallMessageHandler(lambda tipo,ctx,msg: mensajes.append(msg))
    resultado={'estado':'fallido','casos':{},'ciclos':[]}
    try:
        with contextlib.redirect_stdout(log),contextlib.redirect_stderr(log):
            app=QApplication([]);app.setQuitOnLastWindowClosed(False);app.setFont(fuente())
            v=Ventana();v.show();app.processEvents()
            def esperar():
                limite=monotonic()+600
                while v.hilo is not None:
                    app.processEvents();sleep(.015)
                    if monotonic()>limite:raise TimeoutError()
                QCoreApplication.sendPostedEvents(None,QEvent.Type.DeferredDelete);app.processEvents()
                assert v.trabajo is None and not v.findChildren(QThread)
            def elegir(p):
                v.retirar()
                with patch.object(QFileDialog,'getOpenFileName',return_value=(str(p),'')):
                    v.elegir()
                esperar();assert v.archivo_validado is not None
            def limpio():
                return not any(temporal.iterdir()) and not list(carpeta.glob('*.tmp'))
            def crear(p,inds):
                wb=Workbook();ws=wb.active
                ws.append(BASE+['Indicadores']+[None]*(len(inds)-1)+[MOD]);ws.append([None]*len(BASE)+inds)
                for i in range(1,4):ws.append(['Region','Oficina','Centro',nombre,marca+str(i),'5 años','2026-01-01']+['Normal']*len(inds)+['Modalidad A'])
                wb.save(p);wb.close()
            a=carpeta/'mayores-ficticio.xlsx';b=carpeta/'menores-ficticio.xlsx'
            crear(a,IND[2:]);crear(b,IND[:3])
            elegir(a);original=exportar.convertir;llamadas=[0]
            def fallo(*a,**k):
                llamadas[0]+=1
                if llamadas[0]==2:raise RuntimeError(nombre+' '+marca)
                return original(*a,**k)
            destino=carpeta/'fallo.xlsx'
            with patch.object(exportar,'convertir',side_effect=fallo):
                v.procesar_en(destino);esperar()
            mensajes.append(v.aviso.text())
            assert llamadas[0]==2 and v.aviso.isVisible() and not destino.exists()
            assert limpio()
            resultado['casos']['QA-CIERRE-ERROR']='aprobado'
            if args.nacionales:
                origen=raiz/'excels_modificados'
                a,=origen.glob('*mayores*sint*.xlsx');b,=origen.glob('*menores*sint*.xlsx')
            secuencia=((a,True,42237 if args.nacionales else 3),(b,False,79702 if args.nacionales else 3),(a,True,42237 if args.nacionales else 3))
            for i,(p,sexo,n) in enumerate(secuencia):
                antes=sha(p);elegir(p);v.sexo.setChecked(sexo)
                salida=carpeta/f'ciclo-{i+1}.xlsx';t=monotonic();v.procesar_en(salida)
                assert v.hilo is not None and not v.close()
                esperar();assert v.destino==salida and salida.exists() and sha(p)==antes
                assert str(n) in v.zona.resultado.text().replace('.','') and limpio()
                wb=load_workbook(salida,read_only=True);assert len(next(wb['Clientes'].values))==16+sexo;wb.close()
                v.retirar();gc.collect();app.processEvents();sleep(.3)
                mem=proc.memory_info()
                resultado['ciclos'].append({'registros':n,'sexo':sexo,'segundos':monotonic()-t,'rss_MiB':mem.rss/2**20,'privada_MiB':getattr(mem,'private',mem.rss)/2**20,'handles':proc.num_handles() if os.name=='nt' else proc.num_fds()})
            assert v.close();app.processEvents()
            incremento=resultado['ciclos'][-1]['privada_MiB']-resultado['ciclos'][0]['privada_MiB']
            resultado['incremento_privado_MiB']=incremento
            resultado['casos']['QA-CIERRE-CICLOS']='aprobado'
            resultado['casos']['QA-CIERRE-MEMORIA']='aprobado' if incremento<=64 else 'requiere revisión'
            assert not any(s in log.getvalue()+'\n'.join(mensajes) for s in (marca,nombre))
            resultado['casos']['QA-CIERRE-PRIVACIDAD']='aprobado'
    except Exception as exc:
        resultado['tipo_error']=type(exc).__name__
    finally:
        detener.set();vigilante.join();qInstallMessageHandler(anterior)
        resultado.update(muestras_red=muestras[0],conexiones_remotas_observadas=len(observaciones),errores_monitor=len(red_error),intentos_python=len(INTENTOS))
        resultado['casos']['QA-CIERRE-RED']=('requiere revisión' if observaciones or INTENTOS else 'bloqueado' if red_error or not muestras[0] else 'aprobado (muestreo)')
        if len(resultado['casos'])==5 and all(s.startswith('aprobado') for s in resultado['casos'].values()):resultado['estado']='aprobado'
        elif len(resultado['casos'])==5 and resultado['casos']['QA-CIERRE-RED']=='bloqueado' and all(s.startswith('aprobado') for k,s in resultado['casos'].items() if k!='QA-CIERRE-RED'):resultado['estado']='bloqueado'
        (carpeta/'cierre.json').write_text(json.dumps(resultado,ensure_ascii=False,indent=2),encoding='utf8')
        print(resultado['estado'],carpeta/'cierre.json')
    return 0 if resultado['estado']=='aprobado' else 1


if __name__=='__main__':raise SystemExit(main())
