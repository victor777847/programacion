"""Calcula la nómina semanal de un trabajador."""

PRECIO_HORA = 12.5
PRECIO_HORA_EXTRA = 18.0
HORAS_ORDINARIAS = 40
RETENCION = 15  # porcentaje

horas = int(input("Horas trabajadas: "))
if horas > HORAS_ORDINARIAS:
    extra = horas - HORAS_ORDINARIAS
else:
    extra = 0

# Ejemplo de error introducido en horas extra para probar la aserción:
# extra = extra + 5

ordinarias = horas - extra

assert ordinarias + extra == horas, "La suma de horas ordinarias y extra no coincide con las horas trabajadas."
assert ordinarias <= HORAS_ORDINARIAS, "Las horas ordinarias superan la jornada ordinaria."

bruto = ordinarias * PRECIO_HORA + extra * PRECIO_HORA_EXTRA
retencion = bruto * RETENCION / 100
neto = bruto - retencion

assert neto <= bruto, "El salario neto no puede ser mayor que el salario bruto."

print("Horas ordinarias:", ordinarias)
print("Horas extra:", extra)
print(f"Bruto: {bruto:.2f} €".replace(".", ","))
print(f"Retención: {retencion:.2f} €".replace(".", ","))
print(f"Neto: {neto:.2f} €".replace(".", ","))

# --- PRUEBA DE ERROR Y EJECUCIÓN CON -O ---
# 1. Al introducir un error en las horas extra (por ejemplo, extra = extra + 5 con horas = 45):
#    Se dispara la aserción: assert ordinarias + extra == horas
#    Mensaje: AssertionError: La suma de horas ordinarias y extra no coincide con las horas trabajadas.
# 2. Al ejecutar con `python -O UT02_A16.py`:
#    Python ignora todas las sentencias `assert` (__debug__ es False), por lo que no salta
#    el AssertionError y el programa continúa con el cálculo erróneo.
# 3. Corrección: eliminar la línea que altera `extra` o asegurar que `extra` se calcule correctamente.

# --- ¿ASERCIÓN O EXCEPCIÓN? ---
# a) Horas negativas:
#    Aserción (o validación previa). Es una condición que no debería darse en la lógica interna del programa
#    si se asume que las horas trabajadas son válidas, aunque si viene de entrada de usuario suele
#    controlarse con comprobación/excepción. En el contexto de aserciones, comprobar `assert horas >= 0`
#    verifica un invariante del dominio.
# b) RETENCION cambiada por error a 150:
#    Aserción. Es un error de programación / configuración interna (una constante mal definida),
#    adecuado para comprobar con `assert 0 <= RETENCION <= 100`.
# c) «cuarenta» como horas:
#    Excepción. `int("cuarenta")` lanza naturalmente `ValueError` porque la entrada del usuario
#    no tiene un formato convertible a entero.
# d) Retención negativa tras el cálculo:
#    Aserción. Si el bruto y el porcentaje son válidos, la retención no puede ser negativa; si ocurre,
#    indica un fallo en la lógica del cálculo (`assert retencion >= 0`).
# e) Retención leída por teclado igual a 120:
#    Excepción (o validación de entrada). Es un dato externo inválido introducido por el usuario
#    (fuera del rango 0-100), no un fallo interno de programación.