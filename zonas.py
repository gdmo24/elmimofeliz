# ============================================
#  ZONAS: dónde colocar al mimo
# ============================================

import requests                    # librería para hacer peticiones a páginas web
import pandas as pd                # librería para trabajar con tablas
from io import BytesIO             # para leer lo descargado como si fuera un archivo

import config                      # nuestro archivo config.py, con las direcciones

# Descargamos el CSV de los museos
respuesta = requests.get(config.URL_MUSEOS, timeout=config.TIEMPO_ESPERA)
respuesta.raise_for_status()       # si hay error, el programa se para aquí

# Convertimos el CSV en una tabla, igual que en aparcamientos.py
museos = pd.read_csv(
    BytesIO(respuesta.content),    # el contenido descargado, leído como un archivo
    sep=None,                      # que pandas adivine el separador
    engine="python"                # el lector que sabe adivinar el separador
)

# Quitamos "POINT (" y ")" del texto: así queda solo "-4.4174 36.7201"
museos["SDOGEOMETRIA"] = museos["SDOGEOMETRIA"].str.replace("POINT (", "", regex=False)
museos["SDOGEOMETRIA"] = museos["SDOGEOMETRIA"].str.replace(")", "", regex=False)

# Cortamos por el espacio: el primer número es la longitud y el segundo la latitud
museos[["lon", "lat"]] = museos["SDOGEOMETRIA"].str.split(" ", expand=True)

# Nos quedamos solo con las columnas que nos sirven
museos = museos[["NOMBRE", "DIRECCION", "lon", "lat"]]

# Mostramos los 5 primeros museos
print(museos.head())