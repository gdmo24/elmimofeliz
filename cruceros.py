# ============================================
#  CRUCEROS: descarga las escalas del Puerto de Málaga
#  Pide el mes actual y el siguiente, y se queda solo con los barcos que están por venir
# ============================================

import requests                    # librería para hacer peticiones a páginas web
import pandas as pd                # librería para trabajar con tablas
from datetime import date          # herramienta de Python para saber la fecha de hoy

import config                      # nuestro archivo config.py, con las direcciones y valores

# --- 1. Calculamos qué meses hay que pedir ---
hoy = date.today()                 # la fecha de hoy, por ejemplo 30/12/2026

mes_actual = hoy.month             # el número del mes de hoy, por ejemplo 12
anio_actual = hoy.year             # el año de hoy, por ejemplo 2026

if mes_actual == 12:               # si estamos en diciembre...
    mes_siguiente = 1              # ...el mes siguiente es enero
    anio_siguiente = anio_actual + 1   # ...del año que viene
else:                              # en cualquier otro mes...
    mes_siguiente = mes_actual + 1     # ...el siguiente es el número de mes + 1
    anio_siguiente = anio_actual       # ...del mismo año

meses = [(mes_actual, anio_actual), (mes_siguiente, anio_siguiente)]   # lista con los dos meses que vamos a pedir

# --- 2. Pedimos cada mes al Puerto y guardamos las tablas ---
tablas = []                        # aquí iremos guardando la tabla de cada mes

for mes, anio in meses:            # repetimos lo de dentro para cada mes de la lista
    datos = {                                  # lo que le enviamos al Puerto
        "action": config.ACCION_PUERTO,        # qué le pedimos: la previsión de cruceros
        "date": f"{mes:02d}/{anio}"            # el mes como MM/AAAA; :02d pone un 0 delante si hace falta (1 -> 01)
    }
    respuesta = requests.post(config.URL_PUERTO, data=datos, timeout=config.TIEMPO_ESPERA)   # enviamos la petición
    respuesta.raise_for_status()               # si hay error, el programa se para aquí

    escalas = respuesta.json()                 # convertimos el JSON en una lista de listas
    filas = escalas[1:]                        # quitamos la fila de títulos

    if len(filas) == 0:                        # si el Puerto no ha devuelto ningún barco...
        print(f"El Puerto todavía no ha publicado {mes:02d}/{anio}")   # ...lo avisamos
        continue                               # ...y pasamos al siguiente mes sin hacer nada más

    tabla_mes = pd.DataFrame(filas, columns=[  # convertimos los barcos de este mes en una tabla
        "barco", "tamano", "pasajeros", "consignatario", "horario", "ruta", "vacia"
    ])
    tabla_mes["anio"] = anio                   # apuntamos de qué año es cada barco (el Puerto no lo dice)
    tablas.append(tabla_mes)                   # añadimos la tabla de este mes a la lista

# --- 3. Juntamos los dos meses en una sola tabla ---
tabla = pd.concat(tablas, ignore_index=True)   # pega las tablas una debajo de otra

# --- 4. Separamos los datos que vienen pegados ---
tabla[["entrada", "salida"]] = tabla["horario"].str.split("<br>", expand=True)               # horario -> entrada y salida
tabla[["buque", "bandera", "naviera"]] = tabla["barco"].str.split("<br>", expand=True)      # barco -> buque, bandera y naviera
tabla[["gt", "eslora"]] = tabla["tamano"].str.split("</br>", expand=True)                    # tamaño -> gt y eslora

# --- 5. Convertimos la entrada en una fecha de verdad ---
# El Puerto escribe "30/12 08:00": le metemos el año en medio para que quede "30/12/2026 08:00"
tabla["fecha_entrada"] = pd.to_datetime(
    tabla["entrada"].str[:5] + "/" + tabla["anio"].astype(str) + tabla["entrada"].str[5:],   # montamos el texto completo
    format="%d/%m/%Y %H:%M"                                                                  # le decimos cómo está escrito
)

# --- 6. Nos quedamos solo con los barcos de hoy en adelante ---
tabla = tabla[tabla["fecha_entrada"].dt.date >= hoy]   # .dt.date coge solo el día, sin la hora

# --- 7. Pasajeros a número y columnas útiles ---
tabla["pasajeros"] = pd.to_numeric(tabla["pasajeros"], errors="coerce")   # de texto a número
tabla = tabla[["buque", "naviera", "pasajeros", "gt", "entrada", "salida"]]   # solo lo que nos importa

# Mostramos los barcos que están por venir
print(tabla)