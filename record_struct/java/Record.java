import java.util.ArrayList;
import java.util.List;

public class GestionEstudiantes {
    public record Estudiante(String nombre, int edad, double promedio) {}

    public static void main(String[] args) {
        // Guardado en un arreglo (List)
        List<Estudiante> lista = new ArrayList<>();
        lista.add(new Estudiante("Ana", 20, 4.5));
        lista.add(new Estudiante("Pedro", 22, 3.8));
        lista.add(new Estudiante("Lucia", 19, 4.9));

        // Recorrido
        System.out.println("Lista de Estudiantes:");
        for (Estudiante e : lista) {
            System.out.println("Nombre: " + e.nombre() + " | Promedio: " + e.promedio());
        }

        // Modificación (Inmutabilidad)
        // Como es un Record, no podemos hacer e.setPromedio(). 
        // Reemplazamos la posición con una nueva instancia.
        lista.set(1, new Estudiante(lista.get(1).nombre(), lista.get(1).edad(), 4.0));
    }
}