"""Bucles sin sentencias de salto"""
# Parte A - bucle1.py sin break
CLAVE = "python26"

intentos = 1
texto = input("Contraseña: ")

while texto != CLAVE:
    print("Contraseña incorrecta")
    intentos += 1
    texto = input("Contraseña: ")

print("Acceso concedido en el intento", intentos)


# Parte A - bucle2.py sin break
numero = int(input("Número (mayor que 1): "))

divisor = 2
while divisor <= numero and numero % divisor != 0:
    divisor += 1

if divisor <= numero:
    print("Menor divisor:", divisor)


# Parte B - Predicción de prediccion.py
# 1 3 5 7
# Total: 12
# Consonantes: 5

# Salida real al ejecutar prediccion.py
# 1 3 5 7
# Total: 12
# Consonantes: 5
#
# Explicación de diferencias:
# No hay diferencias entre la predicción y la salida real.
# En el bucle 1, continue salta los pares (2, 4, 6) e imprime 1, 3, 5 y 7 en la misma línea.
# En el bucle 2, continue omite sumar 3 al total (1 + 2 + 4 + 5 = 12).
# En el bucle 3, continue omite las vocales de "programa" (o, a, a) y cuenta 5 consonantes (p, r, g, r, m).