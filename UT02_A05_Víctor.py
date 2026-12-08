"""Suma de números hasta un 0"""
contador = 0
suma = 0
positivos = 0

numero = int(input("Número (0 para terminar): "))

while numero != 0:
    contador += 1
    suma += numero
    if numero > 0:
        positivos += 1
    numero = int(input("Número (0 para terminar): "))

print(f"Números leídos: {contador}")
print(f"Suma: {suma}")
print(f"Positivos: {positivos}")

# Explicación si el primer número es 0:
# Gracias a la lectura anticipada, la condición del bucle (numero != 0) se evalúa
# como falsa desde el principio, por lo que el bucle no se ejecuta ninguna vez.
# El programa muestra 0 en números leídos, 0 en suma y 0 en positivos, y termina.