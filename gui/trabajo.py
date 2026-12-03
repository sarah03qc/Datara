"""Adaptación de los contratos del motor a señales Qt."""
from pathlib import Path
from zipfile import BadZipFile
from xml.etree.ElementTree import ParseError
from lxml.etree import XMLSyntaxError
from openpyxl.utils.exceptions import InvalidFileException
from PySide6.QtCore import QObject, Signal, Slot
from lectura import Reporte, Incompatible
from datara import ejecutar
from nombres import MODELO


class ModeloNoDisponible(Exception):
    pass


def mensaje_error(exc, etapa):
    if isinstance(exc, ModeloNoDisponible):
        return "El modelo de estimación no está disponible o es inválido. Puedes procesar sin sexo estimado."
    if isinstance(exc, (BadZipFile, ParseError, XMLSyntaxError, InvalidFileException)):
        return "El archivo Excel está dañado o no se puede interpretar. Selecciona una copia válida."
    if isinstance(exc, FileExistsError):
        return "El archivo de salida ya existe. Elige otro nombre o ubicación."
    if isinstance(exc, PermissionError):
        return ("No se puede acceder al archivo de entrada." if etapa=="validar" else
                "No se pudo leer la entrada o escribir la salida. Revisa los permisos y cierra el archivo en Excel.")
    if isinstance(exc, FileNotFoundError):
        return "No se encontró el archivo o la carpeta. Revisa la ubicación seleccionada."
    if isinstance(exc, Incompatible):
        if str(exc)=="El destino ya existe.":
            return "El destino ya existe o coincide con el archivo de entrada. Selecciona otro nombre."
        return ("No se reconoció un reporte ENU compatible. Verifica el formato del archivo." if etapa=="validar"
                else "El reporte contiene una estructura o datos incompatibles. No se generó el archivo de salida.")
    if isinstance(exc, OSError):
        return "No se pudo acceder al archivo o a la carpeta de salida. Revisa la ubicación y el espacio disponible."
    return "Ocurrió un error inesperado. Intenta nuevamente con una copia válida del reporte."


class Trabajo(QObject):
    correcto = Signal(object)
    error = Signal(str)
    terminado = Signal()

    def __init__(self, etapa, entrada, salida=None, sexo=False):
        super().__init__()
        self.etapa, self.entrada, self.salida, self.sexo = etapa, Path(entrada), salida, sexo

    @Slot()
    def ejecutar(self):
        try:
            if self.etapa=="validar":
                reporte=Reporte(self.entrada)
                try:
                    registros=reporte.registros()
                    try:
                        if next(registros,None) is None:
                            raise Incompatible("Sin registros.")
                    finally:
                        registros.close()
                    resultado={"archivo": self.entrada, "grupo": reporte.group,
                               "bytes": self.entrada.stat().st_size}
                finally:
                    reporte.wb.close()
            else:
                if self.sexo:
                    try:
                        if not MODELO.is_file():
                            raise ModeloNoDisponible()
                        # Comprueba el artefacto sin introducir un clasificador alternativo.
                        from nombres import clasificador
                        clasificador()
                    except (OSError, ValueError, KeyError, TypeError):
                        raise ModeloNoDisponible() from None
                resultado=ejecutar("procesar",self.entrada,self.salida,sexo_estimado=self.sexo)
                resultado={"archivo": Path(self.salida), "registros": resultado.get("Clientes de salida",0)}
            self.correcto.emit(resultado)
        except Exception as exc:
            self.error.emit(mensaje_error(exc,self.etapa))
        finally:
            self.terminado.emit()
