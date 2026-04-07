const estudiantes = [
    { nombre: "Ana", edad: 20, promedio: 4.5 },
    { nombre: "Pedro", edad: 22, promedio: 3.8 },
    { nombre: "Lucia", edad: 19, promedio: 4.9 }
];

// Recorrido
estudiantes.forEach(e => console.log(`${e.nombre}: ${e.promedio}`));

// Modificación
const estudiante = estudiantes.find(e => e.nombre === "Pedro");
if (estudiante) estudiante.promedio = 4.0;