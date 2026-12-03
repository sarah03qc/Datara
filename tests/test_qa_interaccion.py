"""Pruebas adicionales de ciclo de vida de la GUI."""
import json
from unittest.mock import patch
import unittest
import test_gui as base
from lectura import IND
if base.QT_DISPONIBLE:
    from PySide6.QtCore import QTimer,Qt
    from PySide6.QtGui import QDesktopServices
    from PySide6.QtTest import QTest

@unittest.skipUnless(base.QT_DISPONIBLE,"PySide6 no está instalado")
class InteraccionQA(unittest.TestCase):
    setUpClass=classmethod(base.InterfazQt.setUpClass.__func__)
    setUp=base.InterfazQt.setUp
    tearDown=base.InterfazQt.tearDown
    esperar=base.InterfazQt.esperar
    elegir=base.InterfazQt.elegir
    def test_eliminado_reintento_y_ciclo(self):
        a=self.raiz/"mayores ficticio.xlsx";b=self.raiz/"menores ficticio.xlsx"
        base.crear_enu(a,IND[2:]);base.crear_enu(b,IND[:3])
        self.elegir(a);a.unlink()
        self.v.procesar_en(self.raiz/"fallo.xlsx");self.esperar()
        self.assertTrue(self.v.aviso.isVisible())
        self.assertFalse((self.raiz/"fallo.xlsx").exists())
        base.crear_enu(a,IND[2:])
        for i,(p,sexo) in enumerate(((a,True),(b,False),(a,False))):
            self.elegir(p);self.v.sexo.setChecked(sexo)
            salida=self.raiz/f"salida-{i}.xlsx"
            self.v.procesar_en(salida);self.esperar()
            self.assertEqual(self.v.destino,salida)
            self.assertIsNone(self.v.trabajo)
            with patch.object(QDesktopServices,"openUrl",return_value=True) as abrir:
                self.v.abrir_archivo();self.v.abrir_carpeta()
                self.assertEqual(abrir.call_count,2)
            self.v.retirar()
        self.assertFalse(list(self.raiz.glob("*.tmp")))
    def test_modelo_corrupto_y_permiso_lectura(self):
        entrada=self.raiz/"ficticio.xlsx";base.crear_enu(entrada,IND[:3])
        with patch("gui.trabajo.Reporte",side_effect=PermissionError()):
            self.elegir(entrada)
        self.assertFalse(self.v.procesar.isEnabled())
        self.assertTrue(self.v.aviso.isVisible())
        self.elegir(entrada);self.v.sexo.setChecked(True)
        with patch("nombres.clasificador",side_effect=json.JSONDecodeError("inválido","",0)):
            self.v.procesar_en(self.raiz/"fallo.xlsx");self.esperar()
        self.assertIn("modelo",self.v.aviso.text().lower())
    def test_cierre_y_simultaneo(self):
        from threading import Event
        entrada=self.raiz/"ficticio.xlsx";base.crear_enu(entrada,IND[2:])
        self.elegir(entrada)
        liberar=Event()
        def lento(*a,**k):
            liberar.wait(4)
            raise PermissionError()
        with patch("gui.trabajo.ejecutar",side_effect=lento):
            self.v.procesar_en(self.raiz/"primero.xlsx")
            hilo=self.v.hilo
            self.v.procesar_en(self.raiz/"segundo.xlsx")
            self.assertIs(hilo,self.v.hilo)
            self.assertFalse(self.v.close())
            QTimer.singleShot(100,liberar.set)
            self.esperar()
        self.assertIsNone(self.v.hilo)
        self.assertFalse((self.raiz/"segundo.xlsx").exists())
    def test_teclado_y_foco(self):
        self.v.zona.elegir.setFocus()
        self.assertTrue(self.v.zona.elegir.hasFocus())
        QTest.keyClick(self.v.zona.elegir,Qt.Key.Key_Tab)
        self.app.processEvents()
        self.assertIsNotNone(self.app.focusWidget())
        self.v.sexo.setFocus()
        QTest.keyClick(self.v.sexo,Qt.Key.Key_Space)
        self.assertTrue(self.v.sexo.isChecked())
