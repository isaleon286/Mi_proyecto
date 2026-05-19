# Bloque 16: Archivos y JSON
import json
import os
from menu import TxtPersistence, guardar_todos_ejercicios

def ejercicio1():
    # Escribe "Python" en un archivo y léelo
    with open("archivo.txt", "w") as f:
        f.write("Python\n")
    with open("archivo.txt", "r") as f:
        contenido = f.read()
    print("Contenido del archivo:", contenido)

def ejercicio2():
    # Guarda {"x":10, "y":20} en JSON y vuelve a cargarlo
    datos = {"x": 10, "y": 20}
    with open("datos.json", "w") as f:
        json.dump(datos, f, indent=2)
    with open("datos.json", "r") as f:
        cargado = json.load(f)
    print("Datos cargados desde JSON:", cargado)

def ejercicio3():
    # Guarda una lista de 2 usuarios en JSON, carga y recorre con for
    usuarios = [
        {"nombre": "Ana", "edad": 20},
        {"nombre": "Luis", "edad": 30}
    ]
    with open("usuarios.json", "w") as f:
        json.dump(usuarios, f, indent=2)
    with open("usuarios.json", "r") as f:
        cargado = json.load(f)
    print("Usuarios cargados desde JSON:")
    for u in cargado:
        print(f"Nombre: {u['nombre']}, Edad: {u['edad']}")


def _guardar_todos():
    root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    persistence = TxtPersistence(os.path.join(root_dir, "Data", "txt"))
    opciones = {
        "1": ("Escribir 'Python' en un archivo y leerlo", ejercicio1),
        "2": ("Guardar y cargar diccionario en JSON", ejercicio2),
        "3": ("Guardar lista de usuarios en JSON y recorrerla", ejercicio3)
    }
    guardar_todos_ejercicios("16", opciones, persistence)
    input("Presione ENTER para continuar...")

# Menú general para Bloque 16
def menu_Bloque16():
    while True:
        print("\n--- MENÚ BLOQUE 16: ARCHIVOS Y JSON ---")
        print("1. Escribir 'Python' en un archivo y leerlo")
        print("2. Guardar y cargar diccionario en JSON")
        print("3. Guardar lista de usuarios en JSON y recorrerla")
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
            print("Saliendo del menú Bloque 16...")
            break
        else:
            print("Opción inválida, intente nuevamente.")

# Ejecutar menú
if __name__ == "__main__":
    menu_Bloque16()
