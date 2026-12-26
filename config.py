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

# --- Conexión ---
TIEMPO_ESPERA = 15  # segundos que esperamos a que responda una web antes de dar error
