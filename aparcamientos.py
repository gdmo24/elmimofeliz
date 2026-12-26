# ============================================
#  APARCAMIENTOS: plazas libres en los aparcamientos públicos de Málaga
#  (código de la clase de prácticas, adaptado para usar config.py)
# ============================================

import requests                    # librería para hacer peticiones a páginas web
import pandas as pd                # librería para trabajar con tablas; "pd" es su nombre corto
import time                        # para hacer pausas (esperar X segundos)
import os                          # para dar órdenes al sistema operativo (limpiar la consola)

from datetime import datetime      # para saber la fecha y la hora de ahora
from io import BytesIO             # para leer lo descargado como si fuera un archivo

import config                      # nuestro archivo config.py, con las direcciones y valores

# Preguntamos cada cuántos segundos actualizar; max(1, ...) evita que sea menos de 1
segundos = max(1, int(input("Actualizar cada cuántos segundos: ")))

# Descargar el catálogo una sola vez (relaciona cada id con el nombre del aparcamiento)
respuesta = requests.get(config.URL_CATALOGO, timeout=config.TIEMPO_ESPERA)   # pedimos el CSV
respuesta.raise_for_status()                                                  # si hay error, paramos

catalogo = pd.read_csv(            # convertimos el CSV descargado en una tabla
    BytesIO(respuesta.content),    # el contenido descargado, leído como un archivo
    sep=None,                      # que pandas adivine el separador (coma, punto y coma...)
    engine="python",               # el lector de pandas que sabe adivinar el separador
    dtype=str                      # que lea todas las columnas como texto
)                                  # cerramos read_csv

# Limpiamos los nombres de las columnas: sin espacios y en minúsculas
catalogo.columns = catalogo.columns.str.strip().str.lower()

try:                               # este try es para poder salir con Ctrl+C sin errores feos

    while True:                    # bucle infinito: se repite hasta que pulsemos Ctrl+C

        try:                       # este try es para que un fallo de conexión no pare el programa

            # Descargar la ocupación actual de los aparcamientos
            respuesta = requests.get(config.URL_APARCAMIENTOS, timeout=config.TIEMPO_ESPERA)
            respuesta.raise_for_status()   # si hay error, salta al except de abajo

            df = pd.read_csv(              # convertimos el CSV de ocupación en una tabla
                BytesIO(respuesta.content),    # el contenido descargado, leído como un archivo
                sep=None,                      # que pandas adivine el separador
                engine="python",               # el lector que sabe adivinar el separador
                dtype={"id": str}              # la columna id como texto, igual que en el catálogo
            )                                  # cerramos read_csv

            # Combinar los dos CSV: a cada aparcamiento le añadimos su nombre usando el id
            df = df.merge(catalogo, on="id", how="left")

            # Convertir plazas libres a números; lo que no sea número se queda vacío (NaN)
            df["libres"] = pd.to_numeric(
                df["libres"], errors="coerce"
            )

            # Quitamos las filas en las que "libres" ha quedado vacío
            df = df.dropna(subset=["libres"])

            # Ordenar aparcamientos de más a menos plazas libres
            ranking = df.sort_values(
                "libres", ascending=False      # ascending=False = de mayor a menor
            )

            # Limpiar consola: "cls" en Windows (nt) y "clear" en Linux
            os.system("cls" if os.name == "nt" else "clear")

            print("=====================================")    # línea decorativa
            print("     APARCAMIENTOS DE MÁLAGA")              # título
            print("=====================================")    # línea decorativa

            print("Última consulta:",                          # texto fijo
                datetime.now().strftime("%H:%M:%S"))           # hora actual como hh:mm:ss

            print()                                            # línea en blanco

            print(ranking[                                     # mostramos de la tabla...
                ["nombre", "libres"]                           # ...solo estas dos columnas
            ].to_string(index=False))                          # sin el número de fila

            print("\nTotal de plazas libres:",                 # \n = salto de línea antes
                ranking["libres"].sum())                       # suma de todas las plazas libres

        except requests.exceptions.RequestException as error:  # si falló la conexión...
            print("Error de conexión:", error)                 # ...lo avisamos y seguimos

        print(f"\nPróxima actualización en {segundos} segundos")   # f"..." mete la variable en el texto
        print("Pulsa Ctrl+C para salir")                           # instrucción para el usuario

        time.sleep(segundos)                                       # esperamos antes de repetir

except KeyboardInterrupt:              # se ejecuta al pulsar Ctrl+C
    print("\nPrograma finalizado")     # mensaje de despedida
