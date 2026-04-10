from dataclasses import dataclass

@dataclass
class LlamadaRecord:
    id_llamada: int
    contacto: str
    duracion: int

class GestorLlamadas:
    def __init__(self, lista_llamadas):
        self.registro = lista_llamadas

    def calcular_total_minutos(self):
        total = 0

        for llamada in self.registro:
            total += llamada.duracion

        return total

    def obtener_llamada_mayor_duracion(self):
        if not self.registro:
            return None
        mayor_duracion = self.registro[0]

        for llamada in self.registro:
            if llamada.duracion > mayor_duracion.duracion:
                mayor_duracion = llamada

        return mayor_duracion

    def mostrar_informe(self):
        print(f"{'ID': <5} | {'Contacto': <15} | {'Duración'}")
        print("-" * 35)
        for l in self.registro:
            print(f"{l.id_llamada: <5} | {l.contacto: <15} | {l.duracion} minutos")

# ===================== EJECUCIÓN DEL EJERCICIO ===========================

datos_llamadas = [
    LlamadaRecord(1, "Juan Pérez", 10),
    LlamadaRecord(2, "María Gómez", 5),
    LlamadaRecord(3, "Carlos López", 15),
    LlamadaRecord(4, "Ana Martínez", 7),
    LlamadaRecord(5, "Luis Rodríguez", 20),
    LlamadaRecord(6, "Sofía Fernández", 12),
    LlamadaRecord(7, "Miguel Sánchez", 8),
    LlamadaRecord(8, "Laura Díaz", 3),
]

mi_gestor = GestorLlamadas(datos_llamadas)

mi_gestor.mostrar_informe()
total_minutos = mi_gestor.calcular_total_minutos()
top_llamada = mi_gestor.obtener_llamada_mayor_duracion()

print("-" * 35)
print(f"Total minutos: {total_minutos}")
print(f"Llamada más larga: {top_llamada.contacto} ({top_llamada.duracion} minutos)") 