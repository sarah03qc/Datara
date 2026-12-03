"""Ventana principal de Datara."""
from pathlib import Path
from PySide6.QtCore import Qt, QThread, QUrl, Slot
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import (QMainWindow, QWidget, QFrame, QVBoxLayout, QHBoxLayout,
                               QScrollArea, QFileDialog, QMessageBox, QSizePolicy)
from . import VERSION
from .tema import ANCHO_CONTENIDO, MARGEN, ESPACIO, COLOR, icono, estilo
from .componentes import etiqueta, imagen, boton, herramienta, Interruptor, ZonaCarga
from .trabajo import Trabajo

EXPLICACION = ("Esta función realiza una estimación estadística basada en nombres de pila. "
               "No determina el sexo o género real de la persona. Los nombres desconocidos, ambiguos "
               "o con confianza insuficiente pueden clasificarse como Indefinido. El modelo no ha sido "
               "validado específicamente sobre población costarricense. Su uso es exploratorio.")


def linea(vertical=False):
    f=QFrame()
    f.setObjectName("verticalLine" if vertical else "line")
    if vertical:
        f.setFixedSize(1,40)
    else:
        f.setFixedHeight(1)
    return f


def barra():
    w=QWidget()
    l=QHBoxLayout(w)
    l.setContentsMargins(MARGEN,0,MARGEN,0)
    l.setSpacing(14)
    return w,l


class Ventana(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Datara")
        self.setWindowIcon(icono("logo"))
        self.resize(960,720)
        self.setMinimumSize(620,560)
        self.entrada=None
        self.destino=None
        self.hilo=None
        self.trabajo=None
        self.etapa=None
        self.archivo_validado=None
        self.setStyleSheet(estilo())

        root=QWidget()
        root.setObjectName("root")
        self.setCentralWidget(root)
        layout=QVBoxLayout(root)
        layout.setContentsMargins(0,0,0,0)
        layout.setSpacing(0)

        cabecera,fila=barra()
        cabecera.setFixedHeight(76)
        fila.addWidget(imagen("logo",44))
        fila.addWidget(linea(True))
        bloque=QVBoxLayout()
        bloque.setSpacing(0)
        bloque.addWidget(etiqueta("Datara","brand"))
        bloque.addWidget(etiqueta("Procesamiento inteligente de datos","brandSubtitle"))
        fila.addLayout(bloque)
        fila.addStretch()
        info=herramienta("info","Acerca de Datara",26)
        info.clicked.connect(self.acerca)
        fila.addWidget(info)
        layout.addWidget(cabecera)
        layout.addWidget(linea())

        scroll=QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        contenedor=QWidget()
        contenedor.setObjectName("root")
        centro=QVBoxLayout(contenedor)
        centro.setContentsMargins(28,24,28,18)
        centro.setSpacing(0)
        centro.addStretch(1)
        contenido=QWidget()
        contenido.setMaximumWidth(ANCHO_CONTENIDO)
        contenido.setSizePolicy(QSizePolicy.Policy.Expanding,QSizePolicy.Policy.Preferred)
        principal=QVBoxLayout(contenido)
        principal.setContentsMargins(0,0,0,0)
        principal.setSpacing(0)
        principal.addWidget(etiqueta("Procesar reporte ENU","title",True))
        principal.addSpacing(7)
        subtitulo=etiqueta("Transforma tus reportes en datos estructurados y listos para analizar.","subtitle",True)
        subtitulo.setWordWrap(True)
        principal.addWidget(subtitulo)
        principal.addSpacing(27)
        self.zona=ZonaCarga()
        principal.addWidget(self.zona)
        principal.addSpacing(ESPACIO)

        opciones=QFrame()
        opciones.setObjectName("options")
        tarjeta=QHBoxLayout(opciones)
        tarjeta.setContentsMargins(22,9,22,9)
        tarjeta.setSpacing(18)
        self.sexo=Interruptor()
        self.sexo.setChecked(False)
        tarjeta.addWidget(self.sexo)
        textos=QVBoxLayout()
        textos.setSpacing(0)
        linea_titulo=QHBoxLayout()
        linea_titulo.setSpacing(6)
        linea_titulo.addWidget(etiqueta("Incluir sexo estimado","cardTitle"))
        info_sexo=herramienta("info","Información sobre sexo estimado",18)
        info_sexo.clicked.connect(self.explicar_sexo)
        linea_titulo.addWidget(info_sexo)
        linea_titulo.addStretch()
        textos.addLayout(linea_titulo)
        textos.addWidget(etiqueta("Estimación estadística basada en nombres.","cardSubtitle"))
        tarjeta.addLayout(textos,1)
        principal.addWidget(opciones)
        principal.addSpacing(27)

        self.procesar=boton("Procesar reporte","primary")
        self.procesar.setMinimumHeight(45)
        self.procesar.setEnabled(False)
        fila_accion=QHBoxLayout()
        fila_accion.setContentsMargins(48,0,48,0)
        fila_accion.addWidget(self.procesar)
        principal.addLayout(fila_accion)
        principal.addSpacing(9)

        privacidad=QHBoxLayout()
        privacidad.setSpacing(8)
        privacidad.addStretch()
        privacidad.addWidget(imagen("shield",22))
        privacidad.addWidget(etiqueta("Procesamiento local y privado","muted"))
        privacidad.addStretch()
        principal.addLayout(privacidad)
        self.aviso=etiqueta("","muted",True)
        self.aviso.setWordWrap(True)
        self.aviso.setStyleSheet(f"color:{COLOR['error']}; padding-top:6px;")
        self.aviso.hide()
        principal.addWidget(self.aviso)
        fila_centro=QHBoxLayout()
        fila_centro.setSpacing(0)
        fila_centro.addStretch(1)
        fila_centro.addWidget(contenido,1000)
        fila_centro.addStretch(1)
        centro.addLayout(fila_centro)
        centro.addStretch(1)
        scroll.setWidget(contenedor)
        layout.addWidget(scroll,1)
        layout.addWidget(linea())

        pie,l=barra()
        pie.setFixedHeight(38)
        l.addWidget(etiqueta(f"Datara · v{VERSION}","muted"))
        l.addStretch()
        l.addWidget(imagen("offline",19))
        l.addWidget(etiqueta("No requiere Internet","muted"))
        layout.addWidget(pie)

        self.zona.seleccionar.connect(self.elegir)
        self.zona.retirar.connect(self.retirar)
        self.zona.otro.connect(self.retirar)
        self.zona.soltar.connect(self.cargar_archivo)
        self.zona.rechazo.connect(self.mostrar_error)
        self.zona.abrir.connect(self.abrir_archivo)
        self.zona.carpeta.connect(self.abrir_carpeta)
        self.procesar.clicked.connect(self.elegir_destino)

    def centrar(self):
        pantalla=self.screen()
        if pantalla:
            area=pantalla.availableGeometry()
            self.move(area.center()-self.rect().center())

    @Slot()
    def acerca(self):
        QMessageBox.information(self,"Acerca de Datara",
            f"Datara · v{VERSION}\n\nProcesamiento inteligente de datos.\n"
            "Transforma reportes ENU institucionales en archivos Excel estructurados. "
            "La aplicación funciona localmente y no requiere Internet.")

    @Slot()
    def explicar_sexo(self):
        QMessageBox.information(self,"Incluir sexo estimado",EXPLICACION)

    @Slot(str)
    def mostrar_error(self,mensaje):
        self.aviso.setText(mensaje)
        self.aviso.show()

    def limpiar_aviso(self):
        self.aviso.hide()
        self.aviso.clear()

    @Slot()
    def elegir(self):
        if self.hilo is not None:
            return
        archivo,_=QFileDialog.getOpenFileName(self,"Seleccionar reporte ENU",
            str(self.entrada.parent) if self.entrada else "", "Archivos Excel (*.xlsx)")
        if archivo:
            self.cargar_archivo(Path(archivo))

    @Slot(object)
    def cargar_archivo(self,archivo):
        if self.hilo is not None:
            return
        archivo=Path(archivo)
        if archivo.suffix.lower()!=".xlsx" or not archivo.is_file():
            self.mostrar_error("Selecciona un archivo Excel (.xlsx) accesible.")
            return
        self.limpiar_aviso()
        self.entrada=None
        self.destino=None
        self.archivo_validado=None
        self.iniciar("validar",archivo)

    @Slot()
    def retirar(self):
        if self.hilo is not None:
            return
        self.entrada=self.destino=self.archivo_validado=None
        self.limpiar_aviso()
        self.zona.paginas.setCurrentWidget(self.zona.vacia)
        self.procesar.setEnabled(False)

    @Slot()
    def elegir_destino(self):
        if self.hilo is not None or not self.entrada:
            return
        sugerencia=self.entrada.with_name(self.entrada.stem+" - procesado.xlsx")
        archivo,_=QFileDialog.getSaveFileName(self,"Guardar reporte procesado",str(sugerencia),
            "Archivos Excel (*.xlsx)",options=QFileDialog.Option.DontConfirmOverwrite)
        if archivo:
            self.procesar_en(Path(archivo))

    def procesar_en(self,destino):
        if self.hilo is not None or not self.entrada:
            return
        destino=Path(destino)
        if not destino.suffix:
            destino=destino.with_suffix(".xlsx")
        if destino.suffix.lower()!=".xlsx" or not destino.parent.is_dir():
            self.mostrar_error("Elige una carpeta existente y un nombre con extensión .xlsx.")
            return
        if destino.exists() or destino.resolve()==self.entrada.resolve():
            self.mostrar_error("El archivo de salida ya existe o coincide con la entrada. Elige otro nombre.")
            return
        self.limpiar_aviso()
        self.iniciar("procesar",self.entrada,destino)

    def iniciar(self,etapa,entrada,salida=None):
        self.etapa=etapa
        self.zona.disponible=False
        self.zona.estado("none")
        self.sexo.setEnabled(False)
        self.procesar.setEnabled(False)
        self.zona.etapa.setText("Validando formato ENU…" if etapa=="validar" else "Procesando reporte ENU…")
        self.zona.paginas.setCurrentWidget(self.zona.espera)
        self.hilo=QThread(self)
        self.trabajo=Trabajo(etapa,entrada,salida,self.sexo.isChecked())
        self.trabajo.moveToThread(self.hilo)
        self.hilo.started.connect(self.trabajo.ejecutar)
        self.trabajo.correcto.connect(self.completado)
        self.trabajo.error.connect(self.fallo)
        self.trabajo.terminado.connect(self.hilo.quit)
        self.trabajo.terminado.connect(self.trabajo.deleteLater)
        self.hilo.finished.connect(self.fin_hilo)
        self.hilo.finished.connect(self.hilo.deleteLater)
        self.hilo.start()

    @Slot(object)
    def completado(self,datos):
        if self.etapa=="validar":
            self.entrada=datos["archivo"]
            self.archivo_validado=datos
            self.mostrar_archivo()
        else:
            self.destino=datos["archivo"]
            self.zona.resultado.setText(f"{datos['registros']:,}".replace(",",".")+" registros procesados correctamente.")
            self.zona.paginas.setCurrentWidget(self.zona.exito)

    def mostrar_archivo(self):
        datos=self.archivo_validado
        self.zona.nombre.setText(datos["archivo"].name)
        size=datos["bytes"]
        texto=(f"{size/1024**2:.2f} MB" if size>=1024**2 else f"{size/1024:.1f} KB").replace(".",",")
        self.zona.detalle.setText(f"{texto} · ENU {datos['grupo'].lower()} de cinco años")
        self.zona.paginas.setCurrentWidget(self.zona.archivo)

    @Slot(str)
    def fallo(self,mensaje):
        self.mostrar_error(mensaje)
        if self.etapa=="validar":
            self.zona.paginas.setCurrentWidget(self.zona.vacia)
        elif self.archivo_validado:
            self.mostrar_archivo()

    @Slot()
    def fin_hilo(self):
        self.hilo=None
        self.trabajo=None
        self.etapa=None
        self.zona.disponible=True
        self.sexo.setEnabled(True)
        self.procesar.setEnabled(self.entrada is not None and self.destino is None)

    @Slot()
    def abrir_archivo(self):
        if self.destino and not QDesktopServices.openUrl(QUrl.fromLocalFile(str(self.destino))):
            self.mostrar_error("No se pudo abrir el archivo. Puedes buscarlo en la carpeta de destino.")

    @Slot()
    def abrir_carpeta(self):
        if self.destino and not QDesktopServices.openUrl(QUrl.fromLocalFile(str(self.destino.parent))):
            self.mostrar_error("No se pudo abrir la carpeta de destino.")

    def closeEvent(self,event):
        if self.hilo is not None:
            self.mostrar_error("Espera a que termine el procesamiento antes de cerrar Datara.")
            event.ignore()
        else:
            super().closeEvent(event)
