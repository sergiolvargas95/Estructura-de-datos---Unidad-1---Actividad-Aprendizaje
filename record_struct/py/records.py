from dataclasses import dataclass
@dataclass

class Estudiante:
    nombre: str
    edad: int
    promedio: float

# Guardar en arreglo
estudiantes = [
    Estudiante("Ana", 20, 4.5),
    Estudiante("Pedro", 22, 3.8),
    Estudiante("Lucia", 19, 4.9)
]

# Recorrido
for e in estudiantes:
    print(f"Nombre: {e.nombre}, Promedio: {e.promedio}")

# Modificación
estudiantes[1].promedio = 4.0