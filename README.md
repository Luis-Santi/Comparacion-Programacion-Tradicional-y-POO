# Comparación entre Programación Tradicional y Programación Orientada a Objetos (POO)

**Estudiante:** Luis Eduardo Santi Túquerez  
**Asignatura:** Programación Orientada a Objetos — Semana 3  

## Descripción de los programas desarrollados

Este proyecto resuelve el mismo problema —registrar y mostrar la información básica de una mascota (nombre, especie y edad)— utilizando dos paradigmas distintos en Python:

1. **Programación Tradicional (`programacion_tradicional/tradicional.py`):**  
   Implementa la solución mediante funciones independientes (`registrar_mascota`, `mostrar_informacion`, `main`) y variables que almacenan los datos ingresados por teclado. No utiliza clases ni objetos.

2. **Programación Orientada a Objetos (`programacion_poo/`):**  
   Divide la solución en dos módulos:
   - `mascota.py`: define la clase `Mascota` con los atributos `nombre`, `especie` y `edad`, además de los métodos `mostrar_informacion()` y `hacer_sonido()`.
   - `main.py`: importa la clase `Mascota`, crea múltiples objetos (instancias) y ejecuta sus métodos.

## Estructura del repositorio

```text
├── programacion_tradicional/
│   └── tradicional.py
├── programacion_poo/
│   ├── main.py
│   └── mascota.py
└── README.md
```

## Reflexión: Diferencias entre Programación Tradicional y POO

- **Organización del código:** En la programación tradicional el programa se organiza como una secuencia de funciones que reciben y devuelven datos almacenados en variables separadas. En la POO, los datos (atributos) y las operaciones que trabajan sobre ellos (métodos) se agrupan dentro de una misma unidad llamada clase (`Mascota`).
- **Gestión de múltiples entidades:** Si en el enfoque tradicional se necesitara manejar varias mascotas a la vez, habría que administrar múltiples variables o estructuras paralelas. En POO basta con crear nuevas instancias (`Mascota(...)`), lo que mantiene el código más claro y ordenado.
- **Modularidad y reutilización:** Separar la definición de la clase (`mascota.py`) del archivo de ejecución (`main.py`) permite reutilizar la clase `Mascota` en otros programas y facilita agregar nuevos atributos o comportamientos sin alterar la estructura principal.
