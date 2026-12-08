"""Precio de una entrada de cine"""

PRECIO_GENERAL = 9.0
PRECIO_REDUCIDO = 6.0
SUPL_FIN_SEMANA = 1.0
DSCTO_MIERCOLES = 0.25

edad = int(input("Edad: "))
dia = int(input("Día de la semana (1 = lunes ... 7 = domingo): "))

if edad < 0 or dia < 1 or dia > 7:
    print("Datos no válidos")
else:
    if edad < 12 or edad > 64:
        precio = PRECIO_REDUCIDO
    else:
        precio = PRECIO_GENERAL
        if dia == 6 or dia == 7:
            precio += SUPL_FIN_SEMANA

    if dia == 3:
        precio -= precio * DSCTO_MIERCOLES

    print(f"Precio de la entrada: {precio:0.2f} €".replace(".", ","))
