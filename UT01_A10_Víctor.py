"""
PARTE A: Evaluación de expresiones (Orden de operadores y resultados)

a) 5 + 3 * 2 ** 2
   1. Exponenciación
   2. Multiplicación
   3. Suma
   Resultado: 17

b) (5 + 3) * 2 ** 2
   1. Paréntesis
   2. Exponenciación
   3. Multiplicación
   Resultado

c) 17 // 5 * 5 + 17 % 5
   1. División entera (izq)
   2. Multiplicación
   3. Módulo (resto)
   4. Suma
   Resultado: 17

d) -9 // 4 y -9 % 4
   -9 // 4 -> División entera hacia abajo
   -9 % 4  -> Módulo en Python
   Resultados

e) not 3 > 2 or 1 == 1.0
   1. Comparaciones
   2. Not
   3. Or
   Resultado: True

f) 4 > 2 > 1
   Es una comparación encadenada
   Resultado: True

g) "casa" < "Casa"
   Compara valores ASCII
   Resultado: False

h) 3 > 2 and "a" in "hola" or 1 / 0 > 0
   1. Comparación/Pertenencia
   2. And: True and True -> True
   3. Or con cortocircuito
   Resultado: True

i) 2 ** -1
   Exponenciación con exponente negativo
   Resultado: 0.5
"""

# PARTE B y C: Año bisiesto
anio = 2024

es_bisiesto = (anio % 4 == 0 and anio % 100 != 0) or (anio % 400 == 0)

# Comprobaciones
print(f"¿Es bisiesto {anio}? {es_bisiesto}")

for test_anio in [2024, 2000, 1900, 2026]:
    res = (test_anio % 4 == 0 and test_anio % 100 != 0) or (test_anio % 400 == 0)
    print(f"Año {test_anio}: {res}")

