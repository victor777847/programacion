
"""Conversiones de tipo y temperatura en Fahrenheit"""

# PARTE A. Predicciones y comprobaciones

# a) int("15") + 5 -> 20
print(int("15") + 5)

# b) int(7.8) -> 7
print(int(7.8))

# c) int(-7.8) -> -7
print(int(-7.8))

# d) float("2.50") -> 2.5
print(float("2.50"))

# e) str(3) * 3 -> "333"
print(str(3) * 3)

# f) round(4.5) -> 4
print(round(4.5))

# g) round(5.5) -> 6
print(round(5.5))

# h) round(3.14159, 3) -> 3.142
print(round(3.14159, 3))

# i) True + True + 0.5 -> 2.5
print(True + True + 0.5)

# j) bool("0") -> True
print(bool("0"))

# k) int("7.0") -> Error: ValueError
# print(int("7.0"))

# l) float("1,5") -> Error: ValueError
# print(float("1,5"))


# PARTE B. Conversión de Celsius a Fahrenheit

texto = input("Temperatura en ºC: ")
celsius = float(texto)
fahrenheit = celsius * 9 / 5 + 32

print(fahrenheit)
