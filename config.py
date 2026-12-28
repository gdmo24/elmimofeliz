# ============================================
#  CONFIGURACIÓN DE EL MIMO FELIZ
#  Aquí están todos los valores que se pueden cambiar.
#  Los demás archivos los leen con "import config".
#  Los nombres van en MAYÚSCULAS porque son valores fijos.
# ============================================

# --- Puerto de Málaga (cruceros) ---
URL_PUERTO = "https://www.puertomalaga.com/wp-admin/admin-ajax.php"   # dirección a la que pedimos los cruceros
ACCION_PUERTO = "get_prevision_turistas_by_date"                      # qué le pedimos al Puerto: la previsión por fecha

# --- Ayuntamiento de Málaga (aparcamientos) ---
URL_APARCAMIENTOS = (                                         # CSV con las plazas libres de cada aparcamiento
    "https://datosabiertos.malaga.eu/recursos/"               # primera parte de la dirección
    "aparcamientos/ocupappublicosmun/ocupappublicosmun.csv"   # segunda parte; Python une los dos textos
)
URL_CATALOGO = (                                              # CSV que relaciona cada id con el nombre del aparcamiento
    "https://datosabiertos.malaga.eu/recursos/"               # primera parte de la dirección
    "aparcamientos/ocupappublicosmun/catalogo.csv"            # segunda parte; Python une los dos textos
)

# --- Ayuntamiento de Málaga (museos y comercios) ---
URL_MUSEOS = (                                                     # CSV con los museos de Málaga y su ubicación
    "https://datosabiertos.malaga.eu/recursos/urbanismoEInfraestructura/"
    "equipamientos/da_cultura_ocio_museos-4326.csv"
)
URL_COMERCIOS = (                                                  # CSV con los comercios Cruise Shop y su ubicación
    "https://datosabiertos.malaga.eu/recursos/urbanismoEInfraestructura/"
    "equipamientos/da_comerciosCruceristas-4326.csv"
)

# --- Zonas donde puede actuar el mimo ---
# Cada zona tiene su nombre y sus coordenadas (latitud, longitud).
# Las coordenadas son aproximadas: se pueden comprobar en Google Maps.
ZONAS = {                                                      # diccionario: nombre de la zona -> coordenadas
    "Calle Larios": (36.7196, -4.4213),                        # calle comercial principal
    "Plaza de la Constitución": (36.7210, -4.4216),            # final de Calle Larios, mucho paso
    "Calle Alcazabilla": (36.7213, -4.4166),                   # frente al Teatro Romano y la Alcazaba
    "Aledaños de la Catedral": (36.7203, -4.4180),             # calles que rodean la Catedral
    "Plaza del Obispo": (36.7198, -4.4199),                    # frente a la puerta principal de la Catedral
    "Soho": (36.7160, -4.4245),                                # barrio del arte urbano y el CAC
    "Plaza de la Merced": (36.7236, -4.4174),                  # familias y turistas por la tarde
    "Muelle Uno": (36.7176, -4.4140),                          # paseo del puerto, por donde salen los cruceristas
    "Plaza de la Marina": (36.7182, -4.4209),                  # llegada de los autobuses lanzadera del puerto
    "Calle San Agustín": (36.7216, -4.4185),                   # frente al Museo Picasso
}
# Distancia en metros para decir que un museo o comercio está "cerca" de una zona
RADIO_ZONA = 300

# --- Conexión ---
TIEMPO_ESPERA = 15  # segundos que esperamos a que responda una web antes de dar error
