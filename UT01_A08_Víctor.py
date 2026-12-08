"""Conversión de unidades con constantes"""
# Constantes
METROS_POR_KM = 1000
KM_POR_MILLA = 1.609344

# Variables
distancia_km = 42.195
distancia_metros = distancia_km * METROS_POR_KM
distancia_millas = distancia_km / KM_POR_MILLA

# Mostrar resultados
print("Distancia en metros:\t", distancia_metros)
print("Distancia en millas:\t", distancia_millas)

# Mostrar ruta como cadena raw
print(r"C:\DAW\ut01")
