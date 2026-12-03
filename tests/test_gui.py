"""Pruebas funcionales Qt con archivos enteramente ficticios."""
import os
import tempfile
import unittest
from pathlib import Path
from time import monotonic, sleep
from unittest.mock import patch
from openpyxl import Workbook, load_workbook
from lectura import BASE, IND, MOD

# En Windows, el plugin nativo utiliza las fuentes del sistema.
os.environ.setdefault("QT_QPA_PLATFORM", "windows" if os.name == "nt" else "offscreen")
try:
    from PySide6.QtCore import QMimeData, QPoint, QPointF, Qt, QUrl
    from PySide6.QtGui import QDragEnterEvent, QDropEvent
    from PySide6.QtWidgets import QApplication, QFileDialog
    from PySide6.QtTest import QTest
    from gui.ventana import Ventana
    from gui.tema import fuente
    QT_DISPONIBLE=True
except ModuleNotFoundError as exc:
    if not (exc.name or "").startswith("PySide6"):
        raise
    QT_DISPONIBLE=False


def crear_enu(ruta, indicadores):
    libro=Workbook()
    hoja=libro.active
    hoja.append(BASE+["Indicadores"]+[None]*(len(indicadores)-1)+[MOD])
    hoja.append([None]*len(BASE)+indicadores)
    for i,nombre in enumerate(("Ana Prueba Solano","Juan Prueba Mora","Ángel Prueba Castro"),1):
        hoja.append(["Región ficticia","Oficina ficticia","Centro ficticio",nombre,
                     f"TEST-{i}","5 años","2026-01-01"]+["Normal"]*len(indicadores)+["Modalidad A"])
    libro.save(ruta)


@unittest.skipUnless(QT_DISPONIBLE,"PySide6 no está instalado")
class InterfazQt(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app=QApplication.instance() or QApplication([])
        cls.app.setQuitOnLastWindowClosed(False)
        cls.app.setFont(fuente())

    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.raiz=Path(self.tmp.name)
        self.v=Ventana()
        self.v.show()
        self.app.processEvents()

    def tearDown(self):
        self.esperar()
        self.v.close()
        self.app.processEvents()
        self.tmp.cleanup()

    def esperar(self):
        limite=monotonic()+15
        while self.v.hilo is not None and monotonic()<limite:
            self.app.processEvents()
            sleep(.015)
        self.assertIsNone(self.v.hilo,"El trabajo no terminó")

    def captura(self,nombre):
        carpeta=os.environ.get("DATARA_CAPTURAS")
        if carpeta:
            p=Path(carpeta)
            p.mkdir(parents=True,exist_ok=True)
            self.app.processEvents()
            self.assertTrue(self.v.grab().save(str(p/f"{nombre}.png")))

    def elegir(self,ruta):
        with patch.object(QFileDialog,"getOpenFileName",return_value=(str(ruta),"")):
            self.v.elegir()
        self.esperar()

    def soltar(self,rutas):
        mime=QMimeData()
        mime.setUrls([QUrl.fromLocalFile(str(p)) for p in rutas])
        pos=QPoint(20,20)
        drag=QDragEnterEvent(pos,Qt.DropAction.CopyAction,mime,Qt.MouseButton.LeftButton,Qt.KeyboardModifier.NoModifier)
        self.v.zona.dragEnterEvent(drag)
        estado=self.v.zona.property("drag")
        drop=QDropEvent(QPointF(pos),Qt.DropAction.CopyAction,mime,Qt.MouseButton.LeftButton,Qt.KeyboardModifier.NoModifier)
        self.v.zona.dropEvent(drop)
        self.esperar()
        return estado

    def test_inicio_y_redimension(self):
        self.assertIs(self.v.zona.paginas.currentWidget(),self.v.zona.vacia)
        self.assertFalse(self.v.procesar.isEnabled())
        self.assertFalse(self.v.sexo.isChecked())
        self.captura("01-inicial")
        for w,h in ((620,560),(1280,900),(960,720)):
            self.v.resize(w,h)
            self.app.processEvents()
            self.assertTrue(self.v.zona.isVisible())
            self.assertGreater(self.v.zona.width(),0)
            self.assertLessEqual(self.v.zona.width(),self.v.width())
        self.captura("02-redimensionada")

    def test_seleccion_arrastre_y_retiro(self):
        menores=self.raiz/"menores-ficticio.xlsx"
        mayores=self.raiz/"mayores-ficticio.xlsx"
        crear_enu(menores,IND[:3])
        crear_enu(mayores,IND[2:])
        self.elegir(menores)
        self.assertEqual(self.v.archivo_validado["grupo"],"Menores")
        self.assertTrue(self.v.procesar.isEnabled())
        self.captura("03-archivo-seleccionado")
        self.v.retirar()
        self.assertFalse(self.v.procesar.isEnabled())
        self.assertEqual(self.soltar([mayores]),"valid")
        self.assertEqual(self.v.archivo_validado["grupo"],"Mayores")
        self.assertEqual(self.soltar([mayores,menores]),"invalid")
        self.assertTrue(self.v.aviso.isVisible())
        self.assertEqual(self.v.entrada,mayores)

    def test_archivos_invalidos(self):
        corrupto=self.raiz/"roto.xlsx"
        corrupto.write_text("texto",encoding="utf8")
        incompatible=self.raiz/"incompatible.xlsx"
        Workbook().save(incompatible)
        for archivo in (corrupto,incompatible):
            self.elegir(archivo)
            self.assertFalse(self.v.procesar.isEnabled())
            self.assertTrue(self.v.aviso.isVisible())
            self.assertIs(self.v.zona.paginas.currentWidget(),self.v.zona.vacia)
        self.captura("04-error")

    def test_procesar_con_opcion_y_sin_opcion(self):
        entrada=self.raiz/"reporte-ficticio.xlsx"
        crear_enu(entrada,IND[:3])
        libro_base=self.raiz/"base.xlsx"
        libro_sexo=self.raiz/"sexo.xlsx"
        for activo,salida in ((False,libro_base),(True,libro_sexo)):
            self.elegir(entrada)
            self.v.sexo.setChecked(activo)
            with patch.object(QFileDialog,"getSaveFileName",return_value=(str(salida),"")):
                self.v.elegir_destino()
            self.assertIsNotNone(self.v.hilo)
            self.assertFalse(self.v.procesar.isEnabled())
            self.assertFalse(self.v.sexo.isEnabled())
            self.captura("05-procesando")
            self.esperar()
            self.assertTrue(salida.is_file())
            self.assertIs(self.v.zona.paginas.currentWidget(),self.v.zona.exito)
            self.captura("06-exito")
            self.v.retirar()
        a,b=(load_workbook(p,read_only=True) for p in (libro_base,libro_sexo))
        try:
            fa,fb=list(a["Clientes"].values),list(b["Clientes"].values)
            self.assertEqual(fa,[r[:-1] for r in fb])
            self.assertEqual(fb[0][-1],"Sexo estimado")
            self.assertEqual([r[-1] for r in fb[1:]],["Femenino","Masculino","Indefinido"])
            for nombre in ("Modalidades","Control de calidad"):
                self.assertEqual(list(a[nombre].values),list(b[nombre].values))
        finally:
            a.close()
            b.close()

    def test_destino_existente_y_error_de_motor(self):
        entrada=self.raiz/"reporte-ficticio.xlsx"
        crear_enu(entrada,IND[2:])
        self.elegir(entrada)
        self.v.procesar_en(entrada)
        self.assertTrue(self.v.aviso.isVisible())
        salida=self.raiz/"salida.xlsx"
        with patch("gui.trabajo.ejecutar",side_effect=PermissionError()):
            self.v.procesar_en(salida)
            self.esperar()
        self.assertFalse(salida.exists())
        self.assertTrue(self.v.procesar.isEnabled())
        self.assertTrue(self.v.aviso.isVisible())
        self.v.sexo.setChecked(True)
        with patch("gui.trabajo.MODELO",self.raiz/"modelo-inexistente.json"):
            self.v.procesar_en(salida)
            self.esperar()
        self.assertIn("modelo",self.v.aviso.text().lower())

    def test_trabajo_no_bloquea_eventos(self):
        from threading import Event
        from PySide6.QtCore import QTimer
        entrada=self.raiz/"reporte-ficticio.xlsx"
        crear_enu(entrada,IND[2:])
        self.elegir(entrada)
        iniciado,liberar=Event(),Event()
        ticks=[]

        def lento(*args,**kwargs):
            iniciado.set()
            if not liberar.wait(4):
                raise RuntimeError("La interfaz no procesó eventos")
            raise PermissionError()

        with patch("gui.trabajo.ejecutar",side_effect=lento):
            self.v.procesar_en(self.raiz/"salida.xlsx")
            QTimer.singleShot(50,lambda: (ticks.append(True),liberar.set()))
            self.esperar()
        self.assertTrue(iniciado.is_set())
        self.assertTrue(ticks)
        self.assertTrue(self.v.procesar.isEnabled())
        self.assertTrue(self.v.aviso.isVisible())


if __name__=="__main__":
    unittest.main()
