"""División segura"""
try:
    dividendo = float(input("Dividendo: ").replace(",", "."))
    divisor = float(input("Divisor: ").replace(",", "."))
    cociente = dividendo / divisor
except ValueError:
    print("Error: escribe los números con cifras")
except ZeroDivisionError:
    print("Error: el divisor no puede ser 0")
else:
    print(f"{cociente:.2f}".replace(".", ","))
finally:
    print("Operación terminada")