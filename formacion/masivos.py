"""Adquisición de archivos agregados. El entrenamiento no necesita red."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import tempfile
from urllib.parse import urlparse
from urllib.request import Request, urlopen
from zipfile import is_zipfile
from .fuentes import FUENTES, ORIGINALES

def abrir(url):
    return urlopen(Request(url, headers={"User-Agent": "Datara corpus training"}), timeout=20)

def adquirir(codigo, carpeta):
    fuente = FUENTES[codigo]
    final = carpeta / fuente.archivo
    if final.exists():
        return "existente"
    url = fuente.url
    if codigo == "MX":
        with abrir(url) as r:
            url = json.load(r)["result"]["url"]
        host = urlparse(url).hostname or ""
        if urlparse(url).scheme != "https" or not (host == "cdmx.gob.mx" or host.endswith(".cdmx.gob.mx")):
            raise ValueError("El catálogo no devolvió una URL HTTPS institucional de CDMX.")
    digest = hashlib.sha256()
    with tempfile.NamedTemporaryFile(dir=carpeta, suffix=".tmp", delete=False) as f:
        tmp = Path(f.name)
    try:
        with abrir(url) as r, tmp.open("wb") as f:
            for bloque in iter(lambda: r.read(1 << 20), b""):
                digest.update(bloque)
                f.write(bloque)
                if f.tell() > 250_000_000:
                    raise ValueError("Archivo demasiado grande.")
        if final.suffix in {".xlsx", ".zip"} and not is_zipfile(tmp):
            raise ValueError("La respuesta no es un archivo ZIP válido.")
        if final.suffix == ".csv":
            with tmp.open("rb") as f:
                inicio = f.read(4096).lstrip()
            if not inicio or inicio.startswith((b"<", b"{")):
                raise ValueError("Respuesta incompatible con CSV.")
        if os.name == "nt":
            tmp.rename(final)
        else:
            os.link(tmp, final)
        return "SHA-256 " + digest.hexdigest()
    finally:
        tmp.unlink(missing_ok=True)

def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("fuentes", nargs="*", choices=tuple(FUENTES), metavar="FUENTE")
    cli.add_argument("--carpeta", type=Path, default=ORIGINALES)
    args = cli.parse_args()
    args.carpeta.mkdir(parents=True, exist_ok=True)
    fallos = 0
    for codigo in args.fuentes or FUENTES:
        try:
            print(codigo, adquirir(codigo, args.carpeta), flush=True)
        except (OSError, ValueError, KeyError) as exc:
            fallos += 1
            print(codigo, FUENTES[codigo].archivo, str(exc), flush=True)
    return bool(fallos)

if __name__ == "__main__":
    raise SystemExit(main())
