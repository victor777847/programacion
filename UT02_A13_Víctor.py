"""Lectura validada de notas entre 0 y 10."""


def leer_nota():
    """Pide una nota hasta que es válida y la devuelve."""
    while True:
        entrada = input("Nota (0-10): ").strip()
        try:
            nota = float(entrada.replace(",", "."))
        except ValueError:
            print(f"{entrada} no es un número.")
        else:
            if 0 <= nota <= 10:
                return nota
            print("La nota debe estar entre 0 y 10.")


# Programa principal: lee las tres notas y muestra la media
print("Notas de las tres actividades")
nota1 = leer_nota()
nota2 = leer_nota()
nota3 = leer_nota()

media = (nota1 + nota2 + nota3) / 3
print(f"Nota media: {media:.2f}".replace(".", ","))