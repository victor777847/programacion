"""Adivina el número"""
import random

MAX_INTENTOS = 7

secreto = random.randint(1, 100)
intentos = 0
acertado = False

print("He pensado un número del 1 al 100.")

while intentos < MAX_INTENTOS and not acertado:
    intentos += 1
    apuesta = int(input(f"Intento {intentos}: "))

    if apuesta == secreto:
        acertado = True
    elif secreto > apuesta:
        print("Es mayor.")
    else:
        print("Es menor.")

if acertado:
    print(f"¡Acertado en {intentos} intentos!")
else:
    print(f"No has acertado. El número secreto era el {secreto}.")