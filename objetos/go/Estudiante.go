package main

import "fmt"

type Estudiante struct {
	nombre   string
	edad     int
	promedio float64
}

func (e Estudiante) MostrarInfo() {
	fmt.Printf("Estudiante: %s, Promedio: %.1f\n", e.nombre, e.promedio)
}

func (e *Estudiante) SetPromedio(nuevo float64) {
	if nuevo >= 0 && nuevo <= 5 {
		e.promedio = nuevo
	}
}

func main() {
	// Inicialización y Guardado
	lista := []Estudiante{
		{nombre: "Ana", edad: 20, promedio: 4.5},
		{nombre: "Pedro", edad: 22, promedio: 3.8},
	}

	// Recorrido y llamada a método
	for _, est := range lista {
		est.MostrarInfo()
	}

	// Modificación
	lista[1].SetPromedio(4.0)
}