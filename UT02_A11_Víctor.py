"""Piedra, papel o tijera"""
import random

META = 3
puntos_usuario = 0
puntos_ordenador = 0

while puntos_usuario < META and puntos_ordenador < META:
    eleccion = int(input("1. Piedra  2. Papel  3. Tijera: "))
    while eleccion not in (1, 2, 3):
        eleccion = int(input("Elige 1, 2 o 3: "))

    pc = random.randint(1, 3)

    match pc:
        case 1:
            nombre_pc = "piedra"
        case 2:
            nombre_pc = "papel"
        case 3:
            nombre_pc = "tijera"

    print(f"El ordenador saca {nombre_pc}.")

    if eleccion == pc:
        print("Empate: se repite la partida.")
    elif (eleccion == 1 and pc == 3) or (eleccion == 2 and pc == 1) or (eleccion == 3 and pc == 2):
        puntos_usuario += 1
        print("Ganas esta partida.")
    else:
        puntos_ordenador += 1
        print("Gana el ordenador.")

    print(f"Marcador (tú - ordenador): {puntos_usuario}-{puntos_ordenador}")

if puntos_usuario == META:
    print("¡Has ganado la serie!")
else:
    print("Ha ganado el ordenador la serie.")