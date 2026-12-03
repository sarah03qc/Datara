"""Inicio de la aplicación gráfica: python -m gui."""
import sys
from PySide6.QtWidgets import QApplication
from . import VERSION
from .tema import fuente, icono
from .ventana import Ventana


def main():
    app=QApplication(sys.argv)
    app.setApplicationName("Datara")
    app.setApplicationVersion(VERSION)
    app.setWindowIcon(icono("logo"))
    app.setFont(fuente())
    ventana=Ventana()
    ventana.centrar()
    ventana.show()
    return app.exec()


if __name__=="__main__":
    raise SystemExit(main())
