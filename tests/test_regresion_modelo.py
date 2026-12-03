"""Prueba el modelo aprobado mediante los puntos de entrada de producción."""
import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from openpyxl import Workbook, load_workbook
from datara import ejecutar
from lectura import BASE, IND, MOD
from nombres import MODELO, clasificador
from transformar import HEAD


class RegresionModelo(unittest.TestCase):
    def test_artefacto_aprobado(self):
        self.assertEqual(hashlib.sha256(MODELO.read_bytes()).hexdigest(),
                         "8c5f2dee26e6b836562e1295853a8216e5aefd3304f64430e0cb9fb4bd75fbbc")
        modelo = json.loads(MODELO.read_text(encoding="utf8"))
        self.assertEqual(len(modelo["diccionario"]), 126364)
        self.assertEqual(modelo["umbral_respaldo"], .95)
        self.assertEqual(modelo["auditoria"]["vetos"], 6728)
        resolver = clasificador()
        self.assertEqual(resolver("Ana Mora Solano"), "Femenino")
        self.assertEqual(resolver("Juan Mora Solano"), "Masculino")
        with patch("nombres.respaldo", side_effect=AssertionError("Veto sobreescrito")):
            self.assertEqual(resolver("Ángel Mora Solano"), "Indefinido")
        desconocido = "Qzxqzxqzx"
        self.assertNotIn(desconocido.lower(), modelo["diccionario"])
        with patch("nombres.respaldo", return_value=.90):
            self.assertEqual(clasificador()(desconocido), "Indefinido")
        with patch("nombres.respaldo", return_value=.96):
            self.assertEqual(clasificador()(desconocido), "Femenino")

    def test_formatos_enu(self):
        nombres = ["Ana Mora Solano", "Juan Mora Solano", "Ángel Mora Solano", ""]
        for indicadores in (IND[:3], IND[2:]):
            with self.subTest(indicadores=indicadores), tempfile.TemporaryDirectory() as d:
                raiz = Path(d)
                origen, base, enriquecido = (raiz/f"{n}.xlsx" for n in ("entrada","base","enriquecido"))
                libro = Workbook()
                hoja = libro.active
                hoja.append(BASE+["Indicadores"]+[None]*(len(indicadores)-1)+[MOD])
                hoja.append([None]*len(BASE)+indicadores)
                for i,nombre in enumerate(nombres,1):
                    hoja.append(["Región","Oficina","Centro",nombre,str(i),"5 años",
                                 "2026-01-01"]+["Normal"]*len(indicadores)+["Modalidad A"])
                libro.save(origen)
                ejecutar("procesar",origen,base)
                ejecutar("procesar",origen,enriquecido,sexo_estimado=True)
                a,b = (load_workbook(p,read_only=True) for p in (base,enriquecido))
                try:
                    self.assertEqual(a.sheetnames,b.sheetnames)
                    filas_a = list(a["Clientes"].values)
                    filas_b = list(b["Clientes"].values)
                    self.assertEqual(tuple(HEAD),filas_a[0])
                    self.assertEqual(tuple(HEAD)+("Sexo estimado",),filas_b[0])
                    self.assertEqual(filas_a,[r[:-1] for r in filas_b])
                    self.assertEqual([r[-1] for r in filas_b[1:]],
                                     ["Femenino","Masculino","Indefinido","Indefinido"])
                    for nombre in ("Modalidades","Control de calidad"):
                        self.assertEqual(list(a[nombre].values),list(b[nombre].values))
                finally:
                    a.close()
                    b.close()


if __name__ == "__main__":
    unittest.main()
