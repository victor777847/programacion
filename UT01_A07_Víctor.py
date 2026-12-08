
"""Presupuesto de vallado y césped de una parcela."""

#print("Parcela de", 32.5, "x", 18, "metros")
#print("Vallado:", (32.5 * 2 + 18 * 2) * 12.75, "euros")
#print("Césped:", 32.5 * 18 * 4.25, "euros")

# Datos de la parcela
largo = 32.5
ancho = 18
precio_valla = 12.75
precio_cesped = 4.25

# Cálculo del perímetro y del área
perimetro = largo * 2 + ancho * 2
area = largo * ancho

# Cálculo de los costes
coste_valla = perimetro * precio_valla
coste_cesped = area * precio_cesped
coste_total = coste_valla + coste_cesped

# Mostrar resultados
print("Parcela de", largo, "x", ancho, "metros")
print("Perímetro:", perimetro, "metros")
print("Área:", area, "metros cuadrados")
print("Vallado:", coste_valla, "euros")
print("Césped:", coste_cesped, "euros")
print("Coste total:", coste_total, "euros")
