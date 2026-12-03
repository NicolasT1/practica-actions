# main.py - Reto 1: script "Hola Mundo" que ejecuta el workflow hola-mundo.yml
import os


def main():
    nombre = os.getenv("USERNAME", "desconocido")
    print(f"¡Hola, {nombre} desde GitHub!")


if __name__ == "__main__":
    main()
