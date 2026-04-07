#include <stdio.h>
#include <string.h>

// Definición del Struct
struct Estudiante {
    char nombre[20];
    int edad;
    float promedio;
};

int main() {
    // Guardado en un arreglo de tamaño fijo
    struct Estudiante lista[3] = {
        {"Ana", 20, 4.5},
        {"Pedro", 22, 3.8},
        {"Lucia", 19, 4.9}
    };

    // Recorrido
    printf("Registro de Estudiantes:\n");
    for(int i = 0; i < 3; i++) {
        printf("Nombre: %s, Promedio: %.1f\n", lista[i].nombre, lista[i].promedio);
    }

    // Modificación Directa
    // En C accedemos directamente a la dirección de memoria
    lista[1].promedio = 4.0;
    
    printf("Promedio de Pedro actualizado a: %.1f\n", lista[1].promedio);

    return 0;
}