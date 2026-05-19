# Bloque 17: Mixins
import json
import os
from menu import TxtPersistence, guardar_todos_ejercicios

# Ejercicio 1: PromedioMixin
class PromedioMixin:
    def calcular_promedio(self, notas):
        if not notas:
            return 0
        return sum(notas) / len(notas)

class Estudiante(PromedioMixin):
    def __init__(self, nombre, notas):
        self.nombre = nombre
        self.notas = notas
    
    def mostrar_promedio(self):
        promedio = self.calcular_promedio(self.notas)
        print(f"El promedio de {self.nombre} es {promedio:.2f}")

def ejercicio1():
    estudiante = Estudiante("Daniel", [8, 9, 10])
    estudiante.mostrar_promedio()


# Ejercicio 2: ValidacionMixin
class ValidacionMixin:
    def validar_email(self, correo):
        if "@" in correo and ".com" in correo:
            return True
        return False
    
    def validar_edad(self, edad):
        return edad >= 18

class Usuario(ValidacionMixin):
    def __init__(self, nombre, correo, edad):
        self.nombre = nombre
        self.correo = correo
        self.edad = edad
    
    def registrar(self):
        if not self.validar_email(self.correo):
            print("Correo inválido")
            return
        if not self.validar_edad(self.edad):
            print("Edad inválida, debe ser mayor o igual a 18")
            return
        print(f"Usuario {self.nombre} registrado correctamente.")

def ejercicio2():
    usuario1 = Usuario("Ana", "ana@gmail.com", 20)
    usuario1.registrar()
    usuario2 = Usuario("Luis", "luismail", 15)
    usuario2.registrar()


# Ejercicio 3: ExportarMixin
class ExportarMixin:
    def exportar_json(self, datos):
        return json.dumps(datos, indent=2)
    
    def exportar_csv(self, datos):
        if isinstance(datos, list):
            claves = datos[0].keys()
            filas = [",".join(claves)]
            for d in datos:
                filas.append(",".join(str(d[c]) for c in claves))
            return "\n".join(filas)
        elif isinstance(datos, dict):
            return ",".join(datos.keys()) + "\n" + ",".join(str(v) for v in datos.values())
        else:
            return "Formato no soportado"

class Reporte(ExportarMixin):
    def __init__(self, datos):
        self.datos = datos
    
    def mostrar_exportaciones(self):
        print("JSON:\n", self.exportar_json(self.datos))
        print("\nCSV:\n", self.exportar_csv(self.datos))

def ejercicio3():
    ventas = [
        {"producto": "Laptop", "precio": 900},
        {"producto": "Mouse", "precio": 25}
    ]
    reporte = Reporte(ventas)
    reporte.mostrar_exportaciones()


def _guardar_todos():
    root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    persistence = TxtPersistence(os.path.join(root_dir, "Data", "txt"))
    opciones = {
        "1": ("PromedioMixin en Estudiante", ejercicio1),
        "2": ("ValidacionMixin en Usuario", ejercicio2),
        "3": ("ExportarMixin en Reporte", ejercicio3)
    }
    guardar_todos_ejercicios("17", opciones, persistence)
    input("Presione ENTER para continuar...")


# Menú general para Bloque 17
def menu_Bloque17():
    while True:
        print("\n--- MENÚ BLOQUE 17: MIXINS ---")
        print("1. PromedioMixin en Estudiante")
        print("2. ValidacionMixin en Usuario")
        print("3. ExportarMixin en Reporte")
        print("4. Guardar todos los ejercicios en .txt")
        print("5. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            ejercicio1()
        elif opcion == "2":
            ejercicio2()
        elif opcion == "3":
            ejercicio3()
        elif opcion == "4":
            _guardar_todos()
        elif opcion == "5":
            print("Saliendo del menú Bloque 17...")
            break
        else:
            print("Opción inválida, intente nuevamente.")

# Ejecutar menú
if __name__ == "__main__":
    menu_Bloque17()
