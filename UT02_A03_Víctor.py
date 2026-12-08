"""Calculadora de cuatro operaciones"""

num1 = float(input("Primer número: ").replace(",", "."))
operacion = input("Operación (+ - * /): ")
num2 = float(input("Segundo número: ").replace(",", "."))

match operacion:
    case "+":
        resultado = num1 + num2
        print(f"Resultado: {resultado:.2f}".replace(".", ","))
    case "-":
        resultado = num1 - num2
        print(f"Resultado: {resultado:.2f}".replace(".", ","))
    case "*" | "x" | "X":
        resultado = num1 * num2
        print(f"Resultado: {resultado:.2f}".replace(".", ","))
    case "/":
        if num2 == 0:
            (print("No se puede dividir entre 0"))
        else:
            resultado = num1 / num2
            print(f"Resultado: {resultado:.2f}".replace(".", ","))
    case _:
        print(f"Operación no válida: {operacion}")