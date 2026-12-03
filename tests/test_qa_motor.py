"""Casos límite del contrato ENU, sin datos institucionales."""
import tempfile
from pathlib import Path
import unittest
from openpyxl import load_workbook
from lectura import Incompatible, BASE, IND, MOD
from datara import ejecutar
from qa.estres import crear
from qa.integridad import cotejar, iguales, sha
from nombres import clasificador

class MotorQA(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.p=Path(self.tmp.name)
        self.entrada=self.p/"reporte ficticio á.xlsx"
        self.salida=self.p/"salida ficticia á.xlsx"
        crear(self.entrada,8)
    def tearDown(self):
        self.tmp.cleanup()
    def modificar(self,func):
        w=load_workbook(self.entrada)
        try:
            func(w.active)
            w.save(self.entrada)
        finally:w.close()
    def rechazar(self):
        antes=sha(self.entrada)
        with self.assertRaises(Incompatible):
            ejecutar("procesar",self.entrada,self.salida)
        self.assertEqual(antes,sha(self.entrada))
        self.assertFalse(self.salida.exists())
        self.assertFalse(list(self.p.glob("*.tmp")))
    def test_encabezado_alterado(self):
        self.modificar(lambda s:setattr(s["J1"],"value","Nombre cambiado"))
        self.rechazar()
    def test_columna_obligatoria_faltante(self):
        self.modificar(lambda s:setattr(s["K1"],"value",None))
        self.rechazar()
    def test_fecha_invalida(self):
        self.modificar(lambda s:setattr(s["M3"],"value","Fecha inválida"))
        self.rechazar()
    def test_combinacion_incompatible(self):
        self.modificar(lambda s:s.merge_cells("J3:J4"))
        self.rechazar()
    def test_formula_entrada(self):
        self.modificar(lambda s:setattr(s["J3"],"value","=1+1"))
        self.rechazar()
    def test_texto_formula_literal_y_faltantes(self):
        def mod(s):
            s["J3"]="=1+1";s["J3"].data_type="s"
            s["J4"]=None;s["K4"]=None
        self.modificar(mod)
        ejecutar("procesar",self.entrada,self.salida,sexo_estimado=True)
        w=load_workbook(self.salida,read_only=True)
        try:
            rows=list(w["Clientes"].iter_rows())
            self.assertEqual(rows[1][4].value,"=1+1")
            self.assertEqual(rows[1][4].data_type,"s")
            self.assertEqual(rows[2][-1].value,"Indefinido")
        finally:w.close()
        self.assertEqual(cotejar(self.entrada,self.salida,8,True)["registros"],8)
    def test_modalidad_duplicada(self):
        # Cuarto registro tiene segunda modalidad en la continuación física.
        self.modificar(lambda s:setattr(s["Q7"],"value","Modalidad A"))
        ejecutar("procesar",self.entrada,self.salida)
        r=cotejar(self.entrada,self.salida,8,False)
        self.assertEqual(r["duplicadas"],1)
    def test_destino_existente(self):
        self.salida.write_bytes(b"archivo previo")
        antes=sha(self.salida)
        with self.assertRaises(Incompatible):
            ejecutar("procesar",self.entrada,self.salida)
        self.assertEqual(antes,sha(self.salida))
    def test_variaciones_clasificador(self):
        f=clasificador()
        for name in ("Ana Prueba Mora","Juan Prueba Mora","Ángel Prueba Mora"):
            self.assertEqual(f(name),f(" "+name.upper().replace(" ","  ")+" "))
        for name in ("","A","Qzxqzxqzx","Ángel Prueba Mora",None):
            self.assertEqual(f(name),"Indefinido")
