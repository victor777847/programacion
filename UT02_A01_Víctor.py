num1 = int(input("Primer número: "))
num2 = int(input("Segundo número: "))
num3 = int(input("Tercer número: "))

if num1 >= num2 and num1 >= num3:
    mayor = num1
elif num2 >= num1 and num2 >= num3:
    mayor = num2
else:
    mayor = num3

print(f"El mayor es {mayor}")

if mayor % 2 == 0:
    print(f"{mayor} es par")
else:
    print(f"{mayor} es impar")

if mayor % 5 == 0:
    print(f"{mayor} es múltiplo de 5")