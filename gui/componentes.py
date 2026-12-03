"""Controles de presentación reutilizables."""
from pathlib import Path
from PySide6.QtCore import Qt, QSize, Signal, QRectF
from PySide6.QtGui import QColor, QPainter
from PySide6.QtWidgets import (QCheckBox, QFrame, QLabel, QPushButton, QToolButton,
                              QVBoxLayout, QHBoxLayout, QStackedWidget, QWidget, QProgressBar)
from .tema import COLOR, ALTO_CARGA, icono, pixmap


def etiqueta(texto, nombre="", centrada=False):
    l=QLabel(texto)
    l.setTextFormat(Qt.TextFormat.PlainText)
    l.setObjectName(nombre)
    if centrada:
        l.setAlignment(Qt.AlignmentFlag.AlignCenter)
    return l


def imagen(nombre, size):
    l=QLabel()
    l.setAlignment(Qt.AlignmentFlag.AlignCenter)
    l.setPixmap(pixmap(nombre,size,l.devicePixelRatioF()))
    l.setFixedSize(size,size)
    return l


def boton(texto, nombre="secondary", recurso=None):
    b=QPushButton(texto)
    b.setObjectName(nombre)
    b.setCursor(Qt.CursorShape.PointingHandCursor)
    if recurso:
        b.setIcon(icono(recurso))
        b.setIconSize(QSize(20,20))
    return b


def herramienta(recurso, texto, size=24):
    b=QToolButton()
    b.setIcon(icono(recurso))
    b.setIconSize(QSize(size,size))
    b.setFixedSize(size+8,size+8)
    b.setToolTip(texto)
    b.setAccessibleName(texto)
    b.setCursor(Qt.CursorShape.PointingHandCursor)
    return b


class Interruptor(QCheckBox):
    def __init__(self):
        super().__init__()
        self.setAccessibleName("Incluir sexo estimado")
        self.setFixedSize(48,28)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.toggled.connect(lambda _: self.update())

    def hitButton(self, pos):
        return self.rect().contains(pos)

    def paintEvent(self, event):
        p=QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        p.setPen(Qt.PenStyle.NoPen)
        color=COLOR["teal"] if self.isChecked() else "#CDD5DF"
        if not self.isEnabled():
            color=COLOR["disabled"] if self.isChecked() else "#E1E6EB"
        p.setBrush(QColor(color))
        p.drawRoundedRect(QRectF(2,2,44,24),12,12)
        p.setBrush(QColor("white"))
        p.drawEllipse(QRectF(24 if self.isChecked() else 4,4,20,20))
        if self.hasFocus():
            p.setBrush(Qt.BrushStyle.NoBrush)
            p.setPen(QColor(COLOR["teal"]))
            p.drawRoundedRect(QRectF(.5,.5,47,27),13,13)


class ZonaCarga(QFrame):
    seleccionar = Signal()
    retirar = Signal()
    soltar = Signal(object)
    rechazo = Signal(str)
    abrir = Signal()
    carpeta = Signal()
    otro = Signal()

    def __init__(self):
        super().__init__()
        self.setObjectName("dropZone")
        self.setProperty("drag","none")
        self.setAcceptDrops(True)
        self.setMinimumHeight(ALTO_CARGA)
        self.disponible=True
        outer=QVBoxLayout(self)
        outer.setContentsMargins(14,12,14,12)
        self.paginas=QStackedWidget()
        outer.addWidget(self.paginas)

        page,lay=self.pagina()
        lay.addStretch()
        lay.addWidget(imagen("excel",74),alignment=Qt.AlignmentFlag.AlignHCenter)
        lay.addSpacing(4)
        lay.addWidget(etiqueta("Arrastra tu archivo Excel aquí","dropTitle",True))
        lay.addWidget(etiqueta("o selecciona un archivo de tu equipo","dropSubtitle",True))
        lay.addSpacing(6)
        self.elegir=boton("Seleccionar archivo",recurso="upload")
        self.elegir.setMinimumHeight(41)
        self.elegir.clicked.connect(self.seleccionar)
        lay.addWidget(self.elegir,alignment=Qt.AlignmentFlag.AlignHCenter)
        lay.addWidget(etiqueta(".xlsx","badge",True),alignment=Qt.AlignmentFlag.AlignHCenter)
        lay.addStretch()
        self.vacia=page

        page,lay=self.pagina()
        lay.addStretch()
        lay.addWidget(imagen("excel",58),alignment=Qt.AlignmentFlag.AlignHCenter)
        self.nombre=etiqueta("","fileName",True)
        self.nombre.setWordWrap(True)
        lay.addWidget(self.nombre)
        self.detalle=etiqueta("","dropSubtitle",True)
        lay.addWidget(self.detalle)
        fila=QHBoxLayout()
        fila.addStretch()
        cambiar=boton("Sustituir archivo",recurso="upload")
        cambiar.clicked.connect(self.seleccionar)
        quitar=boton("Retirar",recurso="close")
        quitar.clicked.connect(self.retirar)
        fila.addWidget(cambiar)
        fila.addWidget(quitar)
        fila.addStretch()
        lay.addLayout(fila)
        lay.addStretch()
        self.archivo=page

        page,lay=self.pagina()
        lay.addStretch()
        lay.addWidget(imagen("excel",58),alignment=Qt.AlignmentFlag.AlignHCenter)
        self.etapa=etiqueta("","dropTitle",True)
        self.etapa.setWordWrap(True)
        lay.addWidget(self.etapa)
        self.progreso=QProgressBar()
        self.progreso.setRange(0,0)
        self.progreso.setTextVisible(False)
        self.progreso.setMinimumWidth(220)
        self.progreso.setMaximumWidth(420)
        lay.addWidget(self.progreso,alignment=Qt.AlignmentFlag.AlignHCenter)
        lay.addWidget(etiqueta("Puedes mantener esta ventana abierta.","dropSubtitle",True))
        lay.addStretch()
        self.espera=page

        page,lay=self.pagina()
        lay.addStretch()
        lay.addWidget(imagen("check",56),alignment=Qt.AlignmentFlag.AlignHCenter)
        lay.addWidget(etiqueta("Reporte procesado","dropTitle",True))
        self.resultado=etiqueta("","dropSubtitle",True)
        self.resultado.setWordWrap(True)
        lay.addWidget(self.resultado)
        fila=QHBoxLayout()
        fila.addStretch()
        for texto,signal in (("Abrir archivo",self.abrir),("Abrir carpeta",self.carpeta)):
            b=boton(texto)
            b.clicked.connect(signal)
            fila.addWidget(b)
        fila.addStretch()
        lay.addLayout(fila)
        nuevo=boton("Procesar otro archivo")
        nuevo.clicked.connect(self.otro)
        lay.addWidget(nuevo,alignment=Qt.AlignmentFlag.AlignHCenter)
        lay.addStretch()
        self.exito=page
        self.paginas.setCurrentWidget(self.vacia)

    def pagina(self):
        p=QWidget()
        l=QVBoxLayout(p)
        l.setContentsMargins(0,0,0,0)
        l.setSpacing(6)
        self.paginas.addWidget(p)
        return p,l

    def estado(self, valor):
        if self.property("drag")!=valor:
            self.setProperty("drag",valor)
            self.style().unpolish(self)
            self.style().polish(self)
            self.update()

    @staticmethod
    def rutas(event):
        mime=event.mimeData()
        return [Path(u.toLocalFile()) if u.isLocalFile() else None for u in mime.urls()]

    @staticmethod
    def valida(rutas):
        return len(rutas)==1 and rutas[0] is not None and rutas[0].suffix.lower()==".xlsx" and rutas[0].is_file()

    def enterEvent(self,event):
        if self.disponible:
            self.estado("hover")
        super().enterEvent(event)

    def leaveEvent(self,event):
        self.estado("none")
        super().leaveEvent(event)

    def dragEnterEvent(self,event):
        if not self.disponible:
            event.ignore()
            return
        self.estado("valid" if self.valida(self.rutas(event)) else "invalid")
        event.acceptProposedAction()

    def dragMoveEvent(self,event):
        if self.disponible:
            event.acceptProposedAction()
        else:
            event.ignore()

    def dragLeaveEvent(self,event):
        self.estado("none")
        event.accept()

    def dropEvent(self,event):
        rutas=self.rutas(event)
        self.estado("none")
        if not self.disponible:
            event.ignore()
        elif self.valida(rutas):
            event.acceptProposedAction()
            self.soltar.emit(rutas[0])
        else:
            event.ignore()
            self.rechazo.emit("Selecciona un único archivo Excel (.xlsx) de tu equipo.")
