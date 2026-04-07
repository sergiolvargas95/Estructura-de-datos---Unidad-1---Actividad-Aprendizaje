class Estudiante {
    constructor(nombre, edad, promedio) {
        this.nombre = nombre;
        this.edad = edad;
        this._promedio = promedio; 
    }

    mostrarInfo() {
        console.log(`Estudiante: ${this.nombre.padEnd(10)} | Edad: ${this.edad} | Promedio: ${this._promedio.toFixed(1)}`);
    }

    setPromedio(nuevoPromedio) {
        if (nuevoPromedio >= 0 && nuevoPromedio <= 5) {
            this._promedio = nuevoPromedio;
        } else {
            console.error("Error: El promedio debe estar entre 0 y 5.");
        }
    }
}


const listaEstudiantes = [
    new Estudiante("Ana", 20, 4.5),
    new Estudiante("Pedro", 22, 3.8),
    new Estudiante("Lucia", 19, 4.9)
];


console.log("=== LISTA DE ESTUDIANTES (INICIAL) ===");
listaEstudiantes.forEach(est => est.mostrarInfo());


console.log("\n=== ACTUALIZANDO PROMEDIO DE PEDRO ===");

const estudianteABuscar = listaEstudiantes.find(est => est.nombre === "Pedro");

if (estudianteABuscar) {
    estudianteABuscar.setPromedio(4.0); 
}

console.log("=== LISTA DE ESTUDIANTES (ACTUALIZADA) ===");
listaEstudiantes.forEach(est => est.mostrarInfo());