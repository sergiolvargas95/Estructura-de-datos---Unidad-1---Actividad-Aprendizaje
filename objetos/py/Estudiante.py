from dataclasses import dataclass
import random

@dataclass
class EstudianteRecord:
    nombre: str
    edad: int
    promedio: float

class EstudianteObjeto:
    def __init__(self, nombre, edad, promedio):
        self.nombre = nombre
        self.edad = edad
        self.__promedio = promedio

    def mostrar_info(self):
        print(f"Nombre: {self.nombre:10} | Edad: {self.edad} | Promedio: {self.__promedio:.1f}")

    def set_promedio(self, nuevo_promedio):
        if 0 <= nuevo_promedio <= 5:
            self.__promedio = nuevo_promedio
        else:
            print("Error: Promedio fuera de rango.")

def main():
    # Creamos una lista de objetos
    estudiantes = [
        EstudianteObjeto("Ana", 20, 4.5),
        EstudianteObjeto("Pedro", 22, 3.8),
        EstudianteObjeto("Lucia", 19, 4.9)
    ]

    print("=== RECORRIDO INICIAL ===")
    for est in estudiantes:
        est.mostrar_info()

    print("\n=== MODIFICANDO PROMEDIO DE PEDRO ===")
    # Buscamos a Pedro y cambiamos su promedio
    for est in estudiantes:
        if est.nombre == "Pedro":
            est.set_promedio(4.0)
            break

    # Verificación final
    print("=== RECORRIDO POST-MODIFICACIÓN ===")
    for est in estudiantes:
        est.mostrar_info()

if __name__ == "__main__":
    main()