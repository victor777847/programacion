"""Programa de gestión de préstamos de la biblioteca."""

class CarneError(Exception):
    """Indica que el número de carné no es válido."""


DIAS_PRESTAMO = 15
MAX_LIBROS = 3
MULTA_DIA = 0.20
MULTA_MAXIMA = 3.0


def pedir_entero(mensaje, minimo, maximo=None):
    """Pide un número entero hasta que no esté vacío y esté en el rango indicado."""
    while True:
        texto = input(mensaje).strip()

        if texto == "":
            print("El dato es obligatorio")
            continue

        try:
            valor = int(texto)
        except ValueError:
            print("Debe ser un número entero")
            continue

        if valor < minimo or (maximo is not None and valor > maximo):
            if maximo is None:
                print(f"Debe ser como mínimo {minimo}")
            else:
                print(f"Debe estar entre {minimo} y {maximo}")
            continue

        return valor


# Validación del carné
intentos = 0
valido = False

while intentos < 3 and not valido:
    carne = input("Carné de lector: ").strip()

    try:
        if carne == "":
            raise CarneError("El carné es obligatorio")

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
                    libros = pedir_entero("Libros: ", 1, MAX_LIBROS - prestados)

                    prestados += libros

                    if libros == 1:
                        print("Préstamo de 1 libro")
                    else:
                        print(f"Préstamo de {libros} libros")

                    assert 0 <= prestados <= MAX_LIBROS

            elif opcion == 2:
                if prestados > 0:
                    dias = pedir_entero("Días de préstamo: ", 0)

                    retraso = dias - DIAS_PRESTAMO
                    multa = 0.0

                    if retraso > 0:
                        multa = retraso * MULTA_DIA

                        if multa > MULTA_MAXIMA:
                            multa = MULTA_MAXIMA

                    assert 0 <= multa