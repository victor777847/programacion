
# UT01_A05. Tipos de datos básicos

# LISTA A: valores

print(type(17))       # Predicción: int
print(type(-3.0))     # Predicción: float
print(type("17"))     # Predicción: str
print(type('False'))  # Predicción: str
print(type(False))    # Predicción: bool
print(type(None))     # Predicción: NoneType
print(type(1e3))      # Predicción: float
print(type(""))       # Predicción: str
print(type(0))        # Predicción: int
print(type(2_500))    # Predicción: int


# LISTA B: expresiones

print(type(7 + 2))       # Predicción: int
print(type(7 + 2.0))     # Predicción: float
print(type(8 / 2))       # Predicción: float
print(type("7" + "2"))   # Predicción: str
print(type(3 * 1.5))     # Predicción: float
print(type(True + 1))    # Predicción: int

# Error: TypeError: no se puede sumar un str y un int
# print(type("7" + 2))
