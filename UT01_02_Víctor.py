"""Comprueba la instalación de Python y del IDE."""

import platform
import sys

print("Versión de Python:", platform.python_version())
print("Intérprete:, sys.executable")
print("Sistema:", platform.system(), platform.release())
print("Arquitectura:", platform.architecture()[0])

#Consola Integrada
#C:\Users\VICTOR\PycharmProjects\mi_proyecto\.venv\Scripts\python.exe C:\Users\VICTOR\PycharmProjects\mi_proyecto\UT01_A02.py
#Versión de Python: 3.14.7
#Intérprete:, sys.executable
#Sistema: Windows 11

#Process finished with exit code 0


#Consola Python
#(.venv) PS C:\Users\VICTOR\PycharmProjects\mi_proyecto> python UT01_A02.py
#Versión de Python: 3.14.7
#Intérprete:, sys.executable
#Sistema: Windows 11


# ¿se ha usado el mismo intérprete? ¿Por qué?
#Esto se debe a que ambos ejecutan el programa con el mismo intérprete seleccionado.