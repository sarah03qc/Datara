"""Inferencia local. El artefacto JSON contiene solo estadísticas agregadas."""
import json
import math
import unicodedata
from functools import lru_cache
from pathlib import Path

MODELO = Path(__file__).with_name("asociaciones.json")
INDEFINIDO = "Indefinido"

def canon(texto):
    if not isinstance(texto, str):
        return ""
    texto = unicodedata.normalize("NFC", texto).casefold().strip()
    # La ñ es una letra distinta. Se aceptan variantes con tilde o diéresis.
    texto = texto.translate(str.maketrans("áéíóúü’‐‑", "aeiouu'--"))
    return " ".join(texto.split())

def valido(texto):
    return bool(texto) and all(t.isalpha() and t.isascii() or t in "ñ'- " for t in texto)

def gramas(nombre):
    delimitado = "^" + nombre + "$"
    return {delimitado[i:i+n] for n in (2,3,4) for i in range(len(delimitado)-n+1)}

def sigmoid(x):
    return 1 / (1 + math.exp(-max(-50, min(50, x))))

def respaldo(modelo, nombre):
    if not 3 <= len(nombre) <= 18 or " " in nombre or not valido(nombre):
        return None
    grams = gramas(nombre)
    weights = modelo["pesos"]
    presentes = grams.intersection(weights)
    if len(presentes) < 6 or len(presentes) < 0.70 * len(grams):
        return None
    score = modelo["sesgo"] + sum(weights[g] for g in presentes)
    a,b = modelo["calibracion"]
    return sigmoid(a * score + b)

def probabilidad(modelo, nombre, metodo):
    entrada = modelo["diccionario"].get(nombre)
    if metodo != "gramas" and entrada is not None:
        return entrada  # Incluye 0,5 para conflicto o soporte insuficiente.
    if metodo != "diccionario":
        return respaldo(modelo, nombre)

def umbral_efectivo(modelo, nombre, umbral, metodo="hibrido"):
    if metodo == "gramas" or (metodo == "hibrido" and nombre not in modelo["diccionario"]):
        return max(umbral, modelo.get("umbral_respaldo", umbral))
    return umbral

def clasificador(umbral=0.80, ruta=MODELO):
    if not 0.5 < umbral <= 1:
        raise ValueError("Umbral fuera del intervalo (0,5; 1].")
    modelo = json.loads(Path(ruta).read_text(encoding="utf-8"))
    dic = modelo["diccionario"]

    @lru_cache(maxsize=8192)
    def resolver(nombre):
        p = probabilidad(modelo,nombre,"hibrido")
        if p is None or p == .5 or max(p,1-p) < umbral_efectivo(modelo,nombre,umbral):
            return INDEFINIDO
        return "Femenino" if p > 0.5 else "Masculino"

    def estimar(completo):
        texto = canon(completo)
        if not valido(texto) or len(texto)>160:
            return INDEFINIDO
        partes = texto.split()
        primero = partes[0]
        if len(primero)<2 or primero in {"de","del","la","sin","no","desconocido","desconocida","cliente","pendiente"}:
            return INDEFINIDO
        # Solo un compuesto atestiguado y dos componentes posteriores.
        for n in range(min(4,len(partes)-2),1,-1):
            prefijo = " ".join(partes[:n])
            if prefijo in dic:
                return resolver(prefijo)
        return resolver(primero)
    return estimar
