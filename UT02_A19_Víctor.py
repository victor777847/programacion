"""Menú interactivo por consola para convertir distancias y temperaturas.

Realiza conversiones entre kilómetros y millas, y entre grados Celsius y
Fahrenheit, aceptando tanto punto como coma decimal en las entradas numéricas.

Conversiones disponibles:
    1. Kilómetros a millas.
    2. Millas a kilómetros.
    3. Grados Celsius a Fahrenheit.
    4. Grados Fahrenheit a Celsius.
    0. Salir del programa.

Uso:
    Ejecuta el script desde terminal o consola y selecciona una opción del
    menú. Al introducir un texto no numérico en un valor a convertir, se
    muestra un aviso y se vuelve a mostrar el menú sin detener el programa.

Equivalencias y fórmulas aplicadas:
    - 1 kilómetro = 0,621371 millas (1 milla = 1 / 0,621371 km).
    - °F = °C * 9 / 5 + 32.
    - °C = (°F - 32) * 5 / 9.
"""

KM_A_MILLAS = 0.621371

if __name__ == "__main__":
    opcion = -1

    # El bucle se mantiene activo hasta que el usuario selecciona 0 para salir.
    while opcion != 0:
        print("1. Kilómetros a millas")
        print("2. Millas a kilómetros")
        print("3. Grados Celsius a Fahrenheit")
        print("4. Grados Fahrenheit a Celsius")
        print("0. Salir")

        try:
            opcion = int(input("Opción: "))
        except ValueError:
            # Si la opción no es entera, se asigna -1 para caer en el caso por defecto.
            opcion = -1

        match opcion:
            case 1:
                try:
                    # Normaliza la coma decimal a punto para convertir la cadena a float.
                    km = float(input("Kilómetros: ").replace(",", "."))
                except ValueError:
                    print("Error: introduce un número válido.")
                else:
                    millas = km * KM_A_MILLAS
                    print(f"{km:.2f} km = {millas:.2f} millas".replace(".", ","))
            case 2:
                try:
                    millas = float(input("Millas: ").replace(",", "."))
                except ValueError:
                    print("Error: introduce un número válido.")
                else:
                    # Se divide entre el factor porque 1 km equivale a 0,621371 millas.
                    km = millas / KM_A_MILLAS
                    print(f"{millas:.2f} millas = {km:.2f} km".replace(".", ","))
            case 3:
                try:
                    celsius = float(input("Grados Celsius: ").replace(",", "."))
                except ValueError:
                    print("Error: introduce un número válido.")
                else:
                    # Multiplica por 9/5 para escalar y suma 32 por el desplazamiento del cero.
                    fahrenheit = celsius * 9 / 5 + 32
                    print(f"{celsius:.2f} °C = {fahrenheit:.2f} °F".replace(".", ","))
            case 4:
                try:
                    fahrenheit = float(input("Grados Fahrenheit: ").replace(",", "."))
                except ValueError:
                    print("Error: introduce un número válido.")
                else:
                    # Resta 32 antes de multiplicar por 5/9 para deshacer el desplazamiento.
                    celsius = (fahrenheit - 32) * 5 / 9
                    print(f"{fahrenheit:.2f} °F = {celsius:.2f} °C".replace(".", ","))
            case 0:
                print("Fin del programa")
            case _:
                print("Opción no válida")

    # Comprobación de la documentación del módulo con help().
    help(__import__(__name__))