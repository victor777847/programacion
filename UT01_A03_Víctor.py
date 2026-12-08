minima = 12
maxima = 27
media = (minima + maxima) / 2
amplitud = maxima - minima
maxima = maxima + 3
amplitud = maxima - minima
print("Media:", media, "Amplitud:", amplitud)

#¿Por qué 'media' no cambia al modificar 'maxima' en la línea 5?

#En Python las variables almacenan el valor resultante de una expresión en el momento exacto en que se evalúa (evaluación por valor), no una fórmula o vínculo dinámico.
#Línea | minima | maxima | media | amplitud | Salida por pantalla
#----------------------------------------------------------------------
#  1   |   12   |  None  | None  |   None   |
#  2   |   12   |   27   | None  |   None   |
#  3   |   12   |   27   | 19.5  |   None   |
#  4   |   12   |   27   | 19.5  |    15    |
#  5   |   12   |   30   | 19.5  |    15    |
#  6   |   12   |   30   | 19.5  |    18    |
#  7   |   12   |   30   | 19.5  |    18    | Media: 19.5 Amplitud: 18