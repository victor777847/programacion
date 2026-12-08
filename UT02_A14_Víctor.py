# --- prediccion1.py ---
# Predicción antes de ejecutar:
# Dividiendo entre 2
# Resultado: 5
# Fin del intento
# Dividiendo entre 1
# Resultado: 10
# Fin del intento
# Dividiendo entre 0
# No se puede dividir entre 0
# Fin del intento
#
# Salida real:
# Dividiendo entre 2
# Resultado: 5
# Fin del intento
# Dividiendo entre 1
# Resultado: 10
# Fin del intento
# Dividiendo entre 0
# No se puede dividir entre 0
# Fin del intento
#
# Diferencias: Ninguna. En cada iteración válida se ejecuta try, else y finally;
# cuando divisor es 0, se captura ZeroDivisionError en except y finally se ejecuta igual.


# --- prediccion2.py ---
# Predicción antes de ejecutar:
# Inverso de 4 = 0.25
# x no es una cifra
# El 0 no tiene inverso
# Fin
#
# Salida real:
# Inverso de 4 = 0.25
# x no es una cifra
# Traceback (most recent call last):
#   ...
# ZeroDivisionError: division by zero
#
# Diferencias: Con caracter = "0", int("0") vale 0 y 1 / 0 lanza ZeroDivisionError,
# pero no hay bloque except para ZeroDivisionError (solo ValueError), por lo que el
# programa termina con una excepción no capturada antes de llegar a "El 0 no tiene inverso"
# y antes de imprimir "Fin".


# --- prediccion3.py ---
# Predicción antes de ejecutar:
# Inicio
# Valor no válido
# Bloque finally
# Fin del programa
#
# Salida real:
# Inicio
# Bloque finally
# Traceback (most recent call last):
#   ...
# TypeError: can only concatenate str (not "int") to str
#
# Diferencias: Sumar un str ("12") y un int (5) lanza TypeError, no ValueError.
# Al no coincidir el except, se ejecuta el bloque finally ("Bloque finally") y luego
# el programa se detiene con el error TypeError sin mostrar "Fin del programa".