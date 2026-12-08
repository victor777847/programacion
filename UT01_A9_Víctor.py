"""Desglose de una cantidad de segundos"""
segundos_totales = 200000

dias = segundos_totales // 86400
resto = segundos_totales % 86400

horas = resto // 3600
resto = resto % 3600

minutos = resto // 60
segundos = resto % 60

print(segundos_totales, "segundos son", dias, "días", horas, "h", minutos, "min", segundos, "s")

# Comprobación:
# 200000 segundos son 2 días 7 h 33 min 20 s