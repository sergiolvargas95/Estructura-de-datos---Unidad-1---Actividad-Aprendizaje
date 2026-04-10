#include <stdio.h>
#include <string.h>


struct Estudiante {
    char nombre[50];
    int edad;
    float promedio;
    void (*mostrarInfo)(struct Estudiante*);
};

void mostrarInfoImpl(struct Estudiante* e) {
    printf("Estudiante: %s, Promedio: %.1f\n", e->nombre, e->promedio);
}

void setPromedio(struct Estudiante* e, float nuevo) {
    if(nuevo >= 0 && nuevo <= 5) e->promedio = nuevo;
}

int main() {
    struct Estudiante e1;
    strcpy(e1.nombre, "Ana");
    e1.promedio = 4.5;
    e1.mostrarInfo = mostrarInfoImpl; 

    e1.mostrarInfo(&e1);
    
    return 0;
}