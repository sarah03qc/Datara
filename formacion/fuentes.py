"""Archivos públicos agregados para el corpus ampliado."""
from dataclasses import dataclass
from pathlib import Path

ORIGINALES = Path(__file__).with_name("originales")
CDMX_ID = "7f31d33b-45b2-46c4-8801-22aa0261a6dd"

@dataclass(frozen=True)
class Fuente:
    archivo: str
    url: str
    pais: str
    organismo: str
    peso: float
    corte: str

FUENTES = {
    "MX": Fuente("cdmx-completo.csv",
                 f"https://datos.cdmx.gob.mx/api/3/action/resource_show?id={CDMX_ID}",
                 "México", "Registro Civil CDMX", 3, "archivo anual observado; contiene frecuencias de 1; supresión no verificada"),
    "UY": Fuente("nombre_nacim_x_anio_sexo.csv",
                 "https://ckan-data.montevideo.gub.uy/dataset/05609f8f-3141-4000-8d4c-ae3f698e0d9c/resource/6c40038a-4f49-4e9d-8bc6-f8ffa3f95363/download/nombre_nacim_x_anio_sexo.csv",
                 "Uruguay", "Intendencia de Montevideo", 3, "archivo anual observado; contiene frecuencias de 1; supresión no verificada"),
    "AR": Fuente("nombres_propios_frecuentes_anio_sexo_provincia_2012_2024.csv",
                 "https://datosabiertos.renaper.gob.ar/nombres_propios_frecuentes_anio_sexo_provincia_2012_2024.csv",
                 "Argentina", "RENAPER", 2.5, "20 por sexo, provincia y año"),
    "PR": Fuente("namesbyterritory.zip",
                 "https://www.ssa.gov/oact/babynames/territory/namesbyterritory.zip",
                 "Estados Unidos", "SSA Puerto Rico", 3, "menos de 5 por sexo y año"),
    "US": Fuente("names.zip", "https://www.ssa.gov/oact/babynames/names.zip",
                 "Estados Unidos", "SSA nacional", 0.65, "menos de 5 por sexo y año"),
    "ES": Fuente("nombres_por_edad_media.xlsx",
                 "https://www.ine.es/daco/daco42/nombyapel/nombres_por_edad_media.xlsx",
                 "España", "INE", 1, "residentes con frecuencia de al menos 20"),
}
