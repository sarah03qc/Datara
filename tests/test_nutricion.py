"""Regresión de las equivalencias explícitamente autorizadas."""
import itertools
import unittest
from pathlib import Path
from lectura import IND
from transformar import cargar,condicion_nutricional

POSITIVOS=(('Bajo Peso','Bajo Peso Severo','Peso Alto'),('Desnutrición','Desnutrición Severa','Sobrepeso','Obesidad'),('Baja Talla','Baja Talla Severa','Alto','Muy Alto'),('Desnutrición','Desnutrición Severa','Sobrepeso','Obesidad'))
COMUN=('Normal',None,'','  ','No Aplica','Desconocido','Fuera del formato')

class Nutricion(unittest.TestCase):
    reglas=cargar(Path(__file__).resolve().parents[1]/'reglas.json')

    def test_matriz_exhaustiva(self):
        for indices in ((0,1,2),(2,3)):
            indicadores=[IND[i] for i in indices]
            for combinacion in itertools.product(*(COMUN+POSITIVOS[i] for i in indices)):
                esperado=('Sí' if any(v in POSITIVOS[i] for i,v in zip(indices,combinacion)) else 'No' if 'Normal' in combinacion and all(v in ('Normal','No Aplica',None,'','  ') for v in combinacion) else 'No determinable')
                with self.subTest(formato=indices,combinacion=combinacion):
                    valores=dict(zip(indicadores,combinacion))
                    for orden in itertools.permutations(indicadores):
                        self.assertEqual(condicion_nutricional(orden,valores,self.reglas),esperado)

    def test_matriz_cuatro_estados(self):
        for indices in ((0,1,2),(2,3)):
            indicadores=[IND[i] for i in indices]
            for estados in itertools.product(range(4),repeat=len(indices)):
                esperado='Sí' if 3 in estados else 'No' if 0 in estados else 'No determinable'
                valores={IND[i]:('Normal','No Aplica',None,POSITIVOS[i][0])[estado]
                         for i,estado in zip(indices,estados)}
                for orden in itertools.permutations(indicadores):
                    self.assertEqual(condicion_nutricional(orden,valores,self.reglas),esperado)

    def test_anomalias_y_no_aplica(self):
        from collections import Counter
        indicadores=IND[2:]
        for valor in ('No Aplica',' no APLICA ','NO   APLICA','No\tAplica'):
            self.assertEqual(condicion_nutricional(indicadores,dict(zip(indicadores,['Normal',valor])),self.reglas),'No')
        for valor,tipo in ((None,'Vacío'),('','Vacío'),('  ','Vacío'),('Desconocido','No reconocido'),('Fuera del formato','No reconocido'),(123,'No reconocido')):
            for segundo,esperado in (('Normal','No determinable'),('No Aplica','No determinable'),('Obesidad','Sí')):
                stats=Counter()
                if tipo=='Vacío' and segundo=='Normal':
                    esperado='No'
                self.assertEqual(condicion_nutricional(indicadores,dict(zip(indicadores,[valor,segundo])),self.reglas,stats),esperado)
                self.assertEqual(stats,Counter({"Anomalía nutricional · "+indicadores[0]+" · "+tipo:1}))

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
