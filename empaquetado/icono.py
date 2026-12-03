"""Regenera el ICO desde el SVG aprobado, sin descargas ni antialias manual."""
from pathlib import Path
from PySide6.QtGui import QImage, QPainter
from PySide6.QtSvg import QSvgRenderer
from PySide6.QtCore import Qt, QRectF, QBuffer, QIODevice
import struct

ROOT=Path(__file__).resolve().parents[1]/'gui'/'recursos'
sizes=(16,24,32,48,64,128,256)
renderer=QSvgRenderer(str(ROOT/'logo.svg'))
assert renderer.isValid()
frames=[]
for size in sizes:
    img=QImage(size,size,QImage.Format.Format_ARGB32)
    img.fill(Qt.GlobalColor.transparent)
    painter=QPainter(img)
    renderer.render(painter,QRectF(0,0,size,size))
    painter.end()
    buf=QBuffer();buf.open(QIODevice.OpenModeFlag.WriteOnly)
    assert img.save(buf,'PNG')
    frames.append(bytes(buf.data()))
offset=6+16*len(sizes)
directory=[]
for size,frame in zip(sizes,frames):
    directory.append(struct.pack('<BBBBHHII',size%256,size%256,0,0,1,32,len(frame),offset))
    offset+=len(frame)
(ROOT/'datara.ico').write_bytes(struct.pack('<HHH',0,1,len(sizes))+b''.join(directory)+b''.join(frames))
