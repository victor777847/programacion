"""Cajero automático simplificado"""
class SaldoInsuficienteError(Exception):
    """Error lanzado cuando se intenta retirar más dinero del saldo disponible."""


class ImporteNoValidoError(ValueError):
    """Error lanzado cuando el importe ingresado o retirado es cero o negativo."""


saldo = 100.0
opcion = -1

while opcion != 0:
    print("1. Ingresar  2. Retirar  3. Consultar saldo  0. Salir")
    try:
        opcion = int(input("Opción: "))
