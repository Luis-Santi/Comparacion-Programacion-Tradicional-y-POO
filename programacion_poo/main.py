# ==============================================================================
# Programa 2: Gestión de Mascotas con Programación Orientada a Objetos (POO)
# Archivo principal encargado de instanciar objetos y ejecutar sus métodos.
# ==============================================================================

from mascota import Mascota


def main():
    """Crea al menos dos objetos Mascota y ejecuta sus métodos."""
    print("=== Sistema de Gestión de Mascotas (POO) ===\n")

    # Creación (instanciación) de objetos de la clase Mascota
    mascota_1 = Mascota("Max", "Perro", 4)
    mascota_2 = Mascota("Luna", "Gato", 2)
    mascota_3 = Mascota("Piolín", "Ave", 1)

    # Ejecución de los métodos definidos para cada objeto
    for mascota in (mascota_1, mascota_2, mascota_3):
        mascota.mostrar_informacion()
        mascota.hacer_sonido()


# Punto de entrada del programa
if __name__ == "__main__":
    main()
