"""Regresión de las equivalencias explícitamente autorizadas."""
import itertools
import unittest
from pathlib import Path
from lectura import IND
from transformar import cargar,condicion_nutricional

POSITIVOS=(('Bajo Peso','Bajo Peso Severo'),('Desnutrición','Desnutrición Severa','Sobrepeso','Obesidad'),('Baja Talla','Baja Talla Severa'),('Desnutrición','Desnutrición Severa','Sobrepeso','Obesidad'))
PENDIENTES=(('Peso Alto',),(),('Alto','Muy Alto'),())
COMUN=('Normal',None,'No Aplica','Desconocido','Fuera del formato')

class Nutricion(unittest.TestCase):
    reglas=cargar(Path(__file__).resolve().parents[1]/'reglas.json')

    def test_matriz_exhaustiva(self):
        for indices in ((0,1,2),(2,3)):
            indicadores=[IND[i] for i in indices]
            for combinacion in itertools.product(*(COMUN+POSITIVOS[i]+PENDIENTES[i] for i in indices)):
                esperado=('Sí' if any(v in POSITIVOS[i] for i,v in zip(indices,combinacion)) else 'No' if all(v=='Normal' for v in combinacion) else 'No determinable')
                with self.subTest(formato=indices,combinacion=combinacion):
                    self.assertEqual(condicion_nutricional(indicadores,dict(zip(indicadores,combinacion)),self.reglas),esperado)

    def test_variantes_y_no_aplicables(self):
        for i,positivos in enumerate(POSITIVOS):
            for positivo in positivos:
                for variante in (positivo.upper(),positivo.lower(), '  '+positivo.replace(' ',' \t ')+ '  ',positivo.replace('ó','o').replace('Ó','O')):
                    with self.subTest(indicador=i,variante=variante):
                        self.assertEqual(condicion_nutricional([IND[i]],{IND[i]:variante},self.reglas),'Sí')
        for indices in ((0,1,2),(2,3)):
            indicadores=[IND[i] for i in indices]
            valores=dict.fromkeys(IND,'Obesidad');valores.update(dict.fromkeys(indicadores,' NORMAL '))
            self.assertEqual(condicion_nutricional(indicadores,valores,self.reglas),'No')
        self.assertEqual(condicion_nutricional(IND[:3],dict(zip(IND,['Bajo Peso Severo','Desnutrición Severa','Normal'])),self.reglas),'Sí')
        self.assertEqual(condicion_nutricional([],{},self.reglas),'No determinable')

if __name__=='__main__':unittest.main()
