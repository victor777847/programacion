""" Factura alineada en formato europeo """

print(f"{'Concepto' :<12}{' Uds. ' :>10}{'Precio':>10}{'Importe':>14}")
print("-" * 46)
print(f"{'Portatil':<12}{2:>10}{849:>10.2f} €{849:>10.2f} €")
print(f"{'Ratón':<12}{12:>10}{19.95:>10.2f} €{39.90:>10.2f} €")
print(f"{'Monitor':<12}{1:>10}{189.90:>10.2f} €{379.80:>10.2f} €")
print("-" * 46)
print(f"{'Base imponible' :>11}{' 1.268,70 ' :>31}€")
print(f"{'IVA (21%)' :>8}{' 266,43 ' :>36}€")
print(f"{'Total' :<16}{' 1.535,13 ' :>29}€")