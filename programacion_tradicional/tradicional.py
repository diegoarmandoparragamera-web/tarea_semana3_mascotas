# Programa 1: Programación Tradicional (sin clases ni objetos)
# Registra y muestra los datos básicos de una mascota usando funciones y variables.


def registrar_mascota():
    """Solicita por teclado nombre, especie y edad y los retorna."""
    print("=== Registro de Mascota (Programación Tradicional) ===")
    nombre = input("Ingresa el nombre de la mascota: ").strip()
    especie = input("Ingresa la especie de la mascota (ej. Perro, Gato): ").strip()

    while True:
        edad_texto = input("Ingresa la edad de la mascota (en años): ").strip()
        try:
            edad = int(edad_texto)
            if edad < 0:
                print("La edad no puede ser negativa. Intenta nuevamente.")
                continue
            break
        except ValueError:
            print("Ingresa un número entero válido para la edad.")

    return nombre, especie, edad


def mostrar_mascota(nombre, especie, edad):
    """Muestra la información de la mascota de forma organizada."""
    print("\n--- Datos de la Mascota ---")
    print(f"Nombre : {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad   : {edad} {'año' if edad == 1 else 'años'}")
    print("---------------------------")


def main():
    """Coordina el flujo principal del programa tradicional."""
    nombre, especie, edad = registrar_mascota()
    mostrar_mascota(nombre, especie, edad)


if __name__ == "__main__":
    main()