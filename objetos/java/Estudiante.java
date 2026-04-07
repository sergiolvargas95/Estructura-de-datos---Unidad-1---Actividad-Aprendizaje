import java.util.ArrayList;
import java.util.List;

class Estudiante {
    private String nombre;
    private int edad;
    private double promedio;

    public Estudiante(String nombre, int edad, double promedio) {
        this.nombre = nombre;
        this.edad = edad;
        this.promedio = promedio;
    }

    public void mostrarInfo() {
        System.out.printf("Estudiante: %-10s | Edad: %d | Promedio: %.1f%n", 
                          this.nombre, this.edad, this.promedio);
    }

    public void setPromedio(double nuevoPromedio) {
        if (nuevoPromedio >= 0.0 && nuevoPromedio <= 5.0) {
            this.promedio = nuevoPromedio;
        } else {
            System.out.println("Error: Promedio fuera de rango para " + this.nombre);
        }
    }

    public String getNombre() {
        return nombre;
    }
}

public class Main {
    public static void main(String[] args) {
        
        List<Estudiante> listaEstudiantes = new ArrayList<>();
        
        listaEstudiantes.add(new Estudiante("Ana", 20, 4.5));
        listaEstudiantes.add(new Estudiante("Pedro", 22, 3.8));
        listaEstudiantes.add(new Estudiante("Lucia", 19, 4.9));


        System.out.println("=== LISTA DE ESTUDIANTES (INICIAL) ===");
        for (Estudiante est : listaEstudiantes) {
            est.mostrarInfo();
        }


        System.out.println("\n=== ACTUALIZANDO PROMEDIO DE PEDRO ===");
        
        for (Estudiante est : listaEstudiantes) {
            if (est.getNombre().equalsIgnoreCase("Pedro")) {
                est.setPromedio(4.0); // Modificación mediante el método set
                break;
            }
        }

        // Verificación final
        System.out.println("=== LISTA DE ESTUDIANTES (ACTUALIZADA) ===");
        for (Estudiante est : listaEstudiantes) {
            est.mostrarInfo();
        }
    }
}