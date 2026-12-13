# Tarea Semana 3: Comparación entre Programación Tradicional y Programación Orientada a Objetos en Python

**Estudiante:** Diego Armando Párraga Mera

## Descripción de los programas

- **Programación Tradicional (`programacion_tradicional/tradicional.py`):** Registra y muestra los datos básicos de una mascota (nombre, especie y edad) solicitados por teclado mediante funciones y variables, sin usar clases ni objetos.
- **Programación Orientada a Objetos (`programacion_poo/mascota.py` y `programacion_poo/main.py`):** Define la clase `Mascota` con los atributos `nombre`, `especie` y `edad` y los métodos `mostrar_informacion()` y `hacer_sonido()`, creando objetos en `main.py` para ejecutar sus métodos.

## Reflexión sobre las diferencias

La diferencia central radica en cómo se organizan los datos y las operaciones. En la programación tradicional, las variables pasan entre funciones sueltas, lo que resulta directo para tareas simples pero menos modular cuando el programa crece. En la programación orientada a objetos, cada objeto encapsula sus propios datos y comportamientos dentro de una clase (`Mascota`), y dividir la clase en `mascota.py` y la ejecución en `main.py` mejora el orden, la reutilización y el mantenimiento del código.