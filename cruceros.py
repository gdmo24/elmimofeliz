# ============================================
#  CRUCEROS: descarga las escalas del Puerto de Málaga
# ============================================

import requests                    # librería para hacer peticiones a páginas web
import pandas as pd                # librería para trabajar con tablas; "pd" es su nombre corto
from datetime import date          # herramienta de Python para saber la fecha de hoy

import config                      # nuestro archivo config.py, con las direcciones y valores

# Mes actual en el formato que pide el Puerto: MM/AAAA (por ejemplo, 12/2026)
mes = date.today().strftime("%m/%Y")   # coge la fecha de hoy y la escribe como mes/año

# Datos que le enviamos al Puerto: qué queremos y de qué mes
datos = {                                  # abrimos un diccionario: pares nombre y valor
    "action": config.ACCION_PUERTO,        # qué le pedimos: la previsión de cruceros
    "date": mes                            # de qué mes la queremos
}                                          # cerramos el diccionario

# Enviamos la petición POST con los datos; si tarda más de TIEMPO_ESPERA segundos, da error
respuesta = requests.post(config.URL_PUERTO, data=datos, timeout=config.TIEMPO_ESPERA)

# Si el servidor responde con un error (por ejemplo 404 o 500), el programa se para aquí
respuesta.raise_for_status()

# Convertimos la respuesta JSON en datos de Python: una lista de listas
escalas = respuesta.json()

# Quitamos la primera fila (la 0), que son los títulos de las columnas
filas = escalas[1:]                        # [1:] = desde el elemento 1 hasta el final

# Convertimos la lista de barcos en una tabla de pandas
tabla = pd.DataFrame(filas, columns=[      # cada fila de "filas" será una fila de la tabla
    "barco", "tamano", "pasajeros", "consignatario", "horario", "ruta", "vacia"   # nombre de cada columna
])                                         # cerramos la lista de nombres y la tabla

# Quitamos las columnas que no nos sirven: la empresa del puerto y la vacía
tabla = tabla.drop(columns=["consignatario", "vacia"])

# Separamos el horario en dos columnas: entrada y salida
tabla[["entrada", "salida"]] = tabla["horario"].str.split("<br>", expand=True)

# Separamos el barco en tres columnas: buque, bandera y naviera
tabla[["buque", "bandera", "naviera"]] = tabla["barco"].str.split("<br>", expand=True)

# Separamos el tamaño en gt y eslora (solo nos interesa el gt, para saber si es de lujo)
tabla[["gt", "eslora"]] = tabla["tamano"].str.split("</br>", expand=True)

# Nos quedamos solo con las columnas que nos importan (la eslora, la bandera y la ruta se van)
tabla = tabla[["buque", "naviera", "pasajeros", "gt", "entrada", "salida"]]

# Mostramos la tabla en pantalla
print(tabla)
