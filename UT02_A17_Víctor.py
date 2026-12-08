
"""
Caso | Entradas | Salida esperada | Salida obtenida | Correcto (Sí/No)
-----------------------------------------------------------------------------------
CP01 | 0 | Fin del programa | Fin del programa | Sí
CP02 | 3, 100, 0 | 100,00 °C = 212,00 °F; Fin del programa | 100,00 °C = 212,00 °F; Fin del programa | Sí
CP03 | 3, -40, 0 | -40,00 °C = -40,00 °F; Fin del programa | -40,00 °C = -40,00 °F; Fin del programa | Sí
CP04 | 4, 212, 0 | 212,00 °F = 100,00 °C; Fin del programa | 212,00 °F = 100,00 °C; Fin del programa | Sí
CP05 | 5, 0 | Opción no válida; Fin del programa | Opción no válida; Fin del programa | Sí
CP06 | 1, 10, 0 | 10,00 km = 6,21 millas; Fin del programa | 10,00 km = 6,21 millas; Fin del programa | Sí
CP07 | 2, -5, 0 | -5,00 millas = -8,05 km; Fin del programa | -5,00 millas = -8,05 km; Fin del programa | Sí
CP08 | 1, 0, 0 | 0,00 km = 0,00 millas; Fin del programa | 0,00 km = 0,00 millas; Fin del programa | Sí
CP09 | 3, 36,5, 0 | 36,50 °C = 97,70 °F; Fin del programa | 36,50 °C = 97,70 °F; Fin del programa | Sí
CP10 | 3, 36.5, 0 | 36,50 °C = 97,70 °F; Fin del programa | 36,50 °C = 97,70 °F; Fin del programa | Sí
CP11 | 3, abc, 0 | Error controlado / mensaje de número no válido | ValueError: could not convert string to float: 'abc' | No
CP12 | 3, "", 0 | Error controlado / mensaje de número no válido | ValueError: could not convert string to float: '' | No
CP13 | a, 0 | Opción no válida; Fin del programa | Opción no válida; Fin del programa | Sí
CP14 | "", 0 | Opción no válida; Fin del programa | Opción no válida; Fin del programa | Sí
"""

try:
    valor = float(input("Grados Celsius: ").replace(",", "."))
except ValueError:
    print("Error: introduce un número válido.")
    continue
