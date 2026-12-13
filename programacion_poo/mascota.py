# Archivo: mascota.py
# Define la clase Mascota con sus atributos (nombre, especie, edad) y métodos.


class Mascota:
    """Representa una mascota con atributos básicos y métodos propios."""

    def __init__(self, nombre, especie, edad):
        """Inicializa los atributos de cada instancia de Mascota."""
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Muestra la información completa de la mascota."""
        etiqueta_edad = "año" if self.edad == 1 else "años"
        print(
            f"Nombre: {self.nombre} | Especie: {self.especie} | "
            f"Edad: {self.edad} {etiqueta_edad}"
        )

    def hacer_sonido(self):
        """Imprime un sonido acorde a la especie de la mascota."""
        especie_min = self.especie.strip().lower()

        if especie_min in ("perro", "canino"):
            sonido = "¡Guau, guau!"
        elif especie_min in ("gato", "felino"):
            sonido = "¡Miau!"
        elif especie_min in ("ave", "loro", "pajaro", "pájaro"):
            sonido = "¡Pío, pío!"
        else:
            sonido = "¡Sonido característico!"

        print(f"{self.nombre} dice: {sonido}")