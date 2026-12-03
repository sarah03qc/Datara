"""Tokens visuales y recursos locales para la ventana."""
from pathlib import Path
from PySide6.QtGui import QIcon, QFont, QFontDatabase
from PySide6.QtSvg import QSvgRenderer
from PySide6.QtCore import Qt, QRectF
from PySide6.QtGui import QPixmap, QPainter

RECURSOS = Path(__file__).with_name("recursos")
COLOR = {
    "text":"#111827", "teal":"#0D9488", "accent":"#14B8A6",
    "white":"#FFFFFF", "drop":"#F0F9FA", "surface":"#F8FAFC",
    "muted":"#64748B", "border":"#E2E8F0", "dash":"#B8C5CC",
    "disabled":"#A2CFC5", "error":"#B45353", "hover":"#E2F5F3",
}
MARGEN = 30
ANCHO_CONTENIDO = 752
ALTO_CARGA = 258
ESPACIO = 20


def icono(nombre):
    return QIcon(str(RECURSOS/f"{nombre}.svg"))


def pixmap(nombre, size, dpr=1.0):
    p=QPixmap(round(size*dpr), round(size*dpr))
    p.setDevicePixelRatio(dpr)
    p.fill(Qt.GlobalColor.transparent)
    painter=QPainter(p)
    QSvgRenderer(str(RECURSOS/f"{nombre}.svg")).render(painter, QRectF(0,0,size,size))
    painter.end()
    return p


def fuente():
    familias=QFontDatabase.families()
    for nombre in ("Inter","Segoe UI Variable","Segoe UI"):
        if nombre in familias:
            return QFont(nombre,11)
    return QFont("sans-serif",11)


def estilo():
    c=COLOR
    return f"""
    QWidget#root {{ background: {c['white']}; color: {c['text']}; }}
    QLabel {{ color: {c['text']}; background: transparent; }}
    QLabel#brand {{ font-size: 28px; font-weight: 700; }}
    QLabel#brandSubtitle {{ font-size: 13px; color: {c['muted']}; }}
    QLabel#title {{ font-size: 33px; font-weight: 700; }}
    QLabel#subtitle {{ font-size: 17px; color: {c['muted']}; }}
    QLabel#dropTitle {{ font-size: 22px; font-weight: 700; }}
    QLabel#dropSubtitle {{ font-size: 16px; color: {c['muted']}; }}
    QLabel#cardTitle {{ font-size: 15px; font-weight: 650; }}
    QLabel#cardSubtitle {{ font-size: 13px; color: {c['muted']}; }}
    QLabel#muted {{ color: {c['muted']}; font-size: 13px; }}
    QLabel#fileName {{ font-size: 18px; font-weight: 650; }}
    QLabel#badge {{ color: #116459; background:#CDEFE8; border-radius:8px;
      font-size: 14px; font-weight: 650; padding: 3px 11px; }}
    QMessageBox {{ background: #1F2937; }}
    QMessageBox QLabel {{ color: #FFFFFF; background: transparent; }}
    QMessageBox QPushButton {{ color: #FFFFFF; background: #374151;
      border: 1px solid #64748B; border-radius: 6px; padding: 6px 18px; }}
    QMessageBox QPushButton:hover {{ background: #475569; }}
    QFrame#line {{ background: {c['border']}; max-height: 1px; }}
    QFrame#verticalLine {{ background: #A5B2BF; max-width: 1px; }}
    QFrame#dropZone {{ background: {c['drop']}; border: 1px dashed {c['dash']}; border-radius: 20px; }}
    QFrame#dropZone[drag="valid"] {{ background: {c['hover']}; border: 2px dashed {c['teal']}; }}
    QFrame#dropZone[drag="invalid"] {{ background: #FFF4F4; border: 2px dashed {c['error']}; }}
    QFrame#dropZone[drag="hover"] {{ background: #EAF7F7; border-color: {c['teal']}; }}
    QFrame#options {{ background: {c['surface']}; border: 1px solid {c['border']}; border-radius: 11px; }}
    QPushButton {{ color: {c['text']}; background: transparent; font-weight: 600; border: none; }}
    QPushButton#secondary {{ font-size: 15px; border:1px solid #A8B6C8; border-radius:9px;
      padding: 8px 23px; background: {c['white']}; }}
    QPushButton#secondary:hover {{ background: {c['hover']}; border-color:{c['teal']}; }}
    QPushButton#secondary:pressed {{ background: #CBECE7; }}
    QPushButton#secondary:disabled {{ color:{c['muted']}; border-color:{c['border']}; }}
    QPushButton#primary {{ background: {c['teal']}; color:white; border-radius:11px;
      font-size:18px; font-weight:650; padding:9px; }}
    QPushButton#primary:hover {{ background:#0F8177; }}
    QPushButton#primary:pressed {{ background:#096C62; }}
    QPushButton#primary:disabled {{ background:{c['disabled']}; color:white; }}
    QToolButton {{ background: transparent; border: 1px solid transparent; border-radius: 5px; padding: 2px; }}
    QToolButton:hover {{ background: #EFF3F6; }}
    QToolButton:focus, QPushButton:focus, QCheckBox:focus {{ border: 2px solid {c['teal']}; }}
    QProgressBar {{ border:0; border-radius:4px; background:#DCECE9; min-height:8px; max-height:8px; }}
    QProgressBar::chunk {{ background:{c['teal']}; border-radius:4px; }}
    QScrollArea {{ background:white; border:0; }}
    """
