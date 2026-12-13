# Archivo: main.py
# Crea al menos dos objetos Mascota y ejecuta mostrar_informacion() y hacer_sonido().

from mascota import Mascota


def main():
    """Instancia objetos de la clase Mascota y ejecuta sus métodos."""
    print("=== Sistema de Gestión de Mascotas (POO) ===\n")

    mascota1 = Mascota("Toby", "Perro", 3)
    mascota2 = Mascota("Nina", "Gato", 2)

    print("Mascota 1:")
    mascota1.mostrar_informacion()
    mascota1.hacer_sonido()

    print()

    print("Mascota 2:")
    mascota2.mostrar_informacion()
    mascota2.hacer_sonido()


if __name__ == "__main__":
    main()