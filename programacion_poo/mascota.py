# ==============================================================================
# Definición de la clase Mascota
# Evidencia de: Abstracción, Clase, Atributos y Métodos.
# ==============================================================================


class Mascota:
    """Representa una mascota con sus datos básicos y comportamientos."""

    def __init__(self, nombre, especie, edad):
        """
        Constructor de la clase Mascota.
        Inicializa los atributos principales de cada objeto.
        """
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Muestra de forma organizada los atributos de la mascota."""
        print("--- Información de la Mascota ---")
        print(f"Nombre : {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad   : {self.edad} año(s)")
        print("---------------------------------")

    def hacer_sonido(self):
        """Emite un sonido característico según la especie de la mascota."""
        especie_normalizada = self.especie.strip().lower()

        sonidos = {
            "perro": "¡Guau, guau!",
            "gato": "¡Miau!",
            "ave": "¡Pío, pío!",
            "pajaro": "¡Pío, pío!",
            "pájaro": "¡Pío, pío!",
            "vaca": "¡Muuu!",
        }

        sonido = sonidos.get(
            especie_normalizada, "(sonido característico de su especie)"
        )
        print(f"{self.nombre} ({self.especie}) dice: {sonido}\n")
