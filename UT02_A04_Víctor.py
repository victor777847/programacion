"""Suma de los pares y vocales de un texto"""

# PARTE A. Suma de los números pares

n = int(input("n: "))

# Suma con while
suma_while = 0
contador = 2

while contador <= n:
    suma_while = suma_while + contador
    contador = contador + 2

print("Suma de los pares (while):", suma_while)

# Suma con for y range()
suma_for = 0

for numero in range(2, n + 1, 2):
    suma_for = suma_for + numero

print("Suma de los pares (for):", suma_for)


# PARTE B. Contar las vocales de un texto

VOCALES = "aeiouáéíóúüAEIOUÁÉÍÓÚÜ"

texto = input("Texto: ")

contador_vocales = 0

for letra in texto:
    if letra in VOCALES:
        contador_vocales = contador_vocales + 1

print("Vocales:", contador_vocales)
