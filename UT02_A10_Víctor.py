"""Números primos y suma de dígitos"""
# Parte A: Números primos hasta n
n = int(input("Primos hasta: "))

for candidato in range(2, n + 1):
    es_primo = True
    divisor = 2
    while divisor * divisor <= candidato and es_primo:
        if candidato % divisor == 0:
            es_primo = False
        divisor += 1
    if es_primo:
        print(candidato, end=" ")
print()

# Parte B: Cantidad de cifras y suma de dígitos
num = int(input("Número entero positivo: "))

aux = num
cifras = 0
suma_digitos = 0

while aux > 0:
    suma_digitos += aux % 10
    aux //= 10
    cifras += 1

print(f"{num} tiene {cifras} cifras, que suman {suma_digitos}")