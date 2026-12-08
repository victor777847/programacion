"""Calcular el capital restando el total"""

capital = 12000  #capital anual
interes_anual = 4.5 #la parte que te quitan anualmente
anios = 5 # pagar intereses durante cinco años

i = interes_anual / 100 / 12 #Calcula el interes mensual a partir del anual
n = anios * 12 # Calcula el número total de meses multiplicando los años por 12
cuota = capital * i / (1 - (1 + i) ** -n) # Calcula la cuota mensual mediante una fórmula
total = cuota * n #Calcula el importe total pagado al cabo de todos los meses
print(cuota) # Muestra por pantalla la cuota mensual
print(total - capital) # Muestra por pantalla los intereses totales restando el capital inicial al total pagado