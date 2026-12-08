"""
UT02_A18. Localización de un error con el depurador.

Tabla de traza (punto de ruptura en línea 9, entradas: 3 días -> 12, 9, 15):
Vuelta | dia | temperatura | minima (al llegar a línea 9)
-------|-----|-------------|-------------------------------
1      | 1   | 12.0        | 0
2      | 2   | 9.0         | 0
3      | 3   | 15.0        | 0

Causa del error:
'minima' empieza en 0. Si todas las temperaturas introducidas son positivas,
la condición 'temperatura < minima' nunca se cumple y el resultado queda en 0.

Casos de prueba:
- Funciona en el original: 3 días con -2, 5, 1 -> Temperatura mínima: -2.0
- Falla en el original:    3 días con 12, 9, 15 -> Original: 0 | Corregido: 9.0
"""

dias = int(input("Número de días: "))

minima = None
dia = 1
while dia <= dias:
    temperatura = float(input(f"Día {dia}: "))
    if minima is None or temperatura < minima:
        minima = temperatura
    dia += 1
print("Temperatura mínima:", minima)
