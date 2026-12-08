"""Triángulo de asteriscos y tablas de multiplicar"""
# Parte A: Triángulo de asteriscos
altura = int(input("Altura: "))

for fila in range(1, altura + 1):
    for _ in range(fila):
        print("*", end="")
    print()

print()

# Parte B: Tablas de multiplicar del 1 al 10
for tabla in range(1, 11):
    print(f"Tabla del {tabla}")
    for factor in range(1, 11):
        producto = tabla * factor
        print(f"{tabla:2d} x {factor:2d} = {producto:3d}")
    print()