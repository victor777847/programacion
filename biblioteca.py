
"""Programa de gestión de préstamos de la biblioteca."""

class CarneError(Exception):
    """Indica que el número de carné no es válido."""


DIAS_PRESTAMO = 15
MAX_LIBROS = 3
MULTA_DIA = 0.20
MULTA_MAXIMA = 3.0

# Validación del carné
intentos = 0
valido = False

while intentos < 3 and not valido:
    carne = input("Carné de lector: ")

    try:
        if not carne.isdigit():
            raise ValueError

        if len(carne) != 6:
            raise CarneError("El carné tiene seis cifras")

        numero = int(carne)
        control = numero % 10
        cifras = numero // 10
        suma = 0

        while cifras > 0:
            suma += cifras % 10
            cifras //= 10

        if suma % 10 != control:
            raise CarneError("Dígito de control erróneo")

        valido = True

    except ValueError:
        print("El carné solo tiene cifras")
        intentos += 1

    except CarneError as error:
        print(error)
        intentos += 1


# Gestión de préstamos
if valido:
    prestados = 0
    devueltos = 0
    total_multas = 0.0
    opcion = 0

    while opcion != 4:
        print("1. Prestar  2. Devolver  3. Resumen  4. Salir")

        try:
            opcion = int(input("Opción: "))
        except ValueError:
            print("Opción no válida")
            opcion = 0

        else:
            if opcion == 1:
                if prestados >= MAX_LIBROS:
                    print(f"Ya tienes {prestados} libros")
                else:
                    libros = int(input("Libros: "))

                    while libros < 1 or libros > MAX_LIBROS - prestados:
                        print(f"Puedes llevarte de 1 a {MAX_LIBROS - prestados}")
                        libros = int(input("Libros: "))

                    prestados += libros

                    if libros == 1:
                        print("Préstamo de 1 libro")
                    else:
                        print(f"Préstamo de {libros} libros")

                    assert 0 <= prestados <= MAX_LIBROS

            elif opcion == 2:
                if prestados > 0:
                    dias = int(input("Días de préstamo: "))

                    retraso = dias - DIAS_PRESTAMO
                    multa = 0.0

                    if retraso > 0:
                        multa = retraso * MULTA_DIA

                        if multa > MULTA_MAXIMA:
                            multa = MULTA_MAXIMA

                    assert 0 <= multa <= MULTA_MAXIMA

                    prestados -= 1
                    devueltos += 1
                    total_multas += multa

                    print(f"Multa: {multa:.2f} €")

                    assert 0 <= prestados <= MAX_LIBROS

                else:
                    print("No tienes libros prestados")

            elif opcion == 3:
                print(f"Prestados: {prestados} | Devueltos: {devueltos}")
                print(f"Multas: {total_multas:.2f} €")

            elif opcion == 4:
                print(f"Hasta pronto. Sin devolver: {prestados}")

            else:
                print("Opción no válida")

else:
    print("Carné bloqueado: acude al mostrador")
