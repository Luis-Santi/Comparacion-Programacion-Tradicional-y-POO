# ==============================================================================
# Programa 1: Gestión de Mascotas con Programación Tradicional
# Enfoque: Uso de variables y funciones (sin clases ni objetos).
# ==============================================================================


def registrar_mascota():
    """Solicita por teclado los datos básicos de una mascota y los retorna."""
    print("=== Registro de Mascota (Programación Tradicional) ===")
    nombre = input("Ingrese el nombre de la mascota: ").strip()
    especie = input("Ingrese la especie (ej. Perro, Gato, Ave): ").strip()

    # Validación para asegurar que la edad sea un número entero no negativo
    while True:
        try:
            edad = int(input("Ingrese la edad de la mascota (en años): "))
            if edad < 0:
                print("La edad no puede ser negativa. Intente de nuevo.")
                continue
            break
        except ValueError:
            print("Por favor, ingrese un número entero válido para la edad.")

    return nombre, especie, edad


def mostrar_informacion(nombre, especie, edad):
    """Muestra de forma organizada la información de la mascota registrada."""
    print("\n--- Información de la Mascota ---")
    print(f"Nombre : {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad   : {edad} año(s)")
    print("---------------------------------")


def main():
    """Función principal que coordina el flujo del programa."""
    # Captura de datos en variables independientes
    nombre_mascota, especie_mascota, edad_mascota = registrar_mascota()

    # Visualización de los datos registrados
    mostrar_informacion(nombre_mascota, especie_mascota, edad_mascota)


# Punto de entrada del programa
if __name__ == "__main__":
    main()
