"""Menú de conversión de unidades"""
KM_A_MILLAS = 0.621371

opcion = -1

while opcion != 0:
    print("1. Kilómetros a millas")
    print("2. Millas a kilómetros")
    print("3. Grados Celsius a Fahrenheit")
    print("4. Grados Fahrenheit a Celsius")
    print("0. Salir")

    opcion = int(input("Opción: "))

    match opcion:
        case 1:
            km = float(input("Kilómetros: ").replace(",", "."))
            millas = km * KM_A_MILLAS
            print(f"{km:.2f} km = {millas:.2f} millas".replace(".", ","))
        case 2:
            millas = float(input("Millas: ").replace(",", "."))
            km = millas / KM_A_MILLAS
            print(f"{millas:.2f} millas = {km:.2f} km".replace(".", ","))
        case 3:
            celsius = float(input("Grados Celsius: ").replace(",", "."))
            fahrenheit = celsius * 9 / 5 + 32
            print(f"{celsius:.2f} °C = {fahrenheit:.2f} °F".replace(".", ","))
        case 4:
            fahrenheit = float(input("Grados Fahrenheit: ").replace(",", "."))
            celsius = (fahrenheit - 32) * 5 / 9
            print(f"{fahrenheit:.2f} °F = {celsius:.2f} °C".replace(".", ","))
        case 0:
            print("Fin del programa")
        case _:
            print("Opción no válida")