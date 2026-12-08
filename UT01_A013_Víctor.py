"""Ejemplo de ejecucion"""

nombre = input("Nombre: ")
edad = int(input("Edad: "))
nota1 = float(input("Nota 1: ").replace(",", "."))
nota2 = float(input("Nota 2: ").replace(",", "."))
nota3 = float(input("Nota 3: ").replace(",", "."))

print("Hola, " + nombre + ". El año que viene tendrás " + str(edad + 1) + " años.")
print("Tu nota media es " + str((nota1 + nota2 + nota3) / 3))