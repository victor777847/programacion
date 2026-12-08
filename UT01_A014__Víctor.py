
# UT01_A14. Factura alineada en formato europeo

# Constante
IVA = 0.21

# Datos de los productos
concepto1 = "Portátil"
unidades1 = 1
precio1 = 849.00

concepto2 = "Ratón"
unidades2 = 2
precio2 = 19.95

concepto3 = "Monitor"
unidades3 = 2
precio3 = 189.90

# Cálculo de importes
importe1 = unidades1 * precio1
importe2 = unidades2 * precio2
importe3 = unidades3 * precio3

# Cálculo de totales
base_imponible = importe1 + importe2 + importe3
iva_calculado = base_imponible * IVA
total = base_imponible + iva_calculado

# Formato europeo
def euros(cantidad):
    return f"{cantidad:,.2f} €".replace(",", "X").replace(".", ",").replace("X", ".")

# Mostrar factura
print("Salida esperada")
print()
print(f"{'Concepto':<15}{'Uds.':>5}{'Precio':>12}{'Importe':>13}")
print("-" * 45)

print(f"{concepto1:<15}{unidades1:>5}{euros(precio1):>12}{euros(importe1):>13}")
print(f"{concepto2:<15}{unidades2:>5}{euros(precio2):>12}{euros(importe2):>13}")
print(f"{concepto3:<15}{unidades3:>5}{euros(precio3):>12}{euros(importe3):>13}")

print("-" * 45)
print(f"{'Base imponible':<32}{euros(base_imponible):>13}")
print(f"{'IVA (21 %)':<32}{euros(iva_calculado):>13}")
print(f"{'Total':<32}{euros(total):>13}")
