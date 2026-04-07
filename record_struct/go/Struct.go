package main

import "fmt"

// Definición del Struct
type Estudiante struct {
	Nombre   string
	Edad     int
	Promedio float64
}

func main() {
	// Guardado en un Slice (Arreglo dinámico)
	lista := []Estudiante{
		{Nombre: "Ana", Edad: 20, Promedio: 4.5},
		{Nombre: "Pedro", Edad: 22, Promedio: 3.8},
		{Nombre: "Lucia", Edad: 19, Promedio: 4.9},
	}

	// Recorrido usando range
	fmt.Println("Lista de Estudiantes:")
	for _, e := range lista {
		fmt.Printf("Nombre: %s, Promedio: %.1f\n", e.Nombre, e.Promedio)
	}

	// Modificación
	// Accedemos al índice directamente
	lista[1].Promedio = 4.0
	fmt.Printf("Nuevo promedio de %s: %.1f\n", lista[1].Nombre, lista[1].Promedio)
}