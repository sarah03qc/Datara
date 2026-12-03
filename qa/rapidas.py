"""Registra los casos de unittest sin imprimir contenido de reportes."""
import json,sys,unittest
from pathlib import Path
from time import perf_counter
from .worker import INTENTOS

class Registro(unittest.TestResult):
    def __init__(self):
        super().__init__();self.casos=[]
    def addSuccess(self,test):
        super().addSuccess(test);self.casos.append({"id":test.id(),"estado":"aprobado"})
    def addFailure(self,test,err):
        super().addFailure(test,err);self.casos.append({"id":test.id(),"estado":"fallido","tipo":err[0].__name__})
    def addError(self,test,err):
        super().addError(test,err);self.casos.append({"id":test.id(),"estado":"fallido","tipo":err[0].__name__})
    def addSkip(self,test,reason):
        super().addSkip(test,reason);self.casos.append({"id":test.id(),"estado":"no ejecutado","motivo":reason})

def main():
    suite=unittest.defaultTestLoader.discover("tests")
    t=perf_counter()
    r=Registro();suite.run(r)
    status="fallido" if not r.wasSuccessful() or INTENTOS else "bloqueado" if r.skipped else "aprobado"
    Path(sys.argv[1]).write_text(json.dumps({"estado":status,"casos":r.casos,
                                            "segundos":perf_counter()-t,"intentos_externos_bloqueados":INTENTOS},ensure_ascii=False,indent=2),encoding="utf8")
    return 0 if status=="aprobado" else 1

if __name__=="__main__":raise SystemExit(main())
