# Bloque 10: Diccionarios

import os
from menu import TxtPersistence, guardar_todos_ejercicios

def ejercicio1():
    # Crea un dict de persona con nombre, edad y ciudad. Accede con [] y con get()
    persona = {"nombre": "Ana", "edad": 25, "ciudad": "Guayaquil"}
    print("Acceso con []:", persona["nombre"], persona["edad"], persona["ciudad"])
    print("Acceso con get():", persona.get("nombre"), persona.get("edad"), persona.get("ciudad"))

def ejercicio2():
    # Itera sobre los items del dict e imprime cada clave y valor
    persona = {"nombre": "Luis", "edad": 30, "ciudad": "Quito"}
    print("Iterando sobre items del diccionario:")
    for clave, valor in persona.items():
        print(f"{clave}: {valor}")

def ejercicio3():
    # ¿Qué pasa si haces copia=datos y luego copia["b"]=2?
    datos = {"a": 1}
    copia = datos  # misma referencia
    copia["b"] = 2
    print("Datos después de modificar copia:", datos)
    print("Explicación: ambas variables apuntan al mismo objeto en memoria. Para evitarlo usar datos.copy().")

# Menú general para Bloque 10
def _guardar_todos():
    root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    persistence = TxtPersistence(os.path.join(root_dir, "Data", "txt"))
    opciones = {
        "1": ("Crear diccionario y acceder con [] y get()", ejercicio1),
        "2": ("Iterar sobre items del diccionario", ejercicio2),
        "3": ("Demostrar referencia vs copia en diccionarios", ejercicio3)
    }
    guardar_todos_ejercicios("10", opciones, persistence)
    input("Presione ENTER para continuar...")


def menu_Bloque10():
    while True:
        print("\n--- MENÚ BLOQUE 10: DICCIONARIOS ---")
        print("1. Crear diccionario y acceder con [] y get()")
        print("2. Iterar sobre items del diccionario")
        print("3. Demostrar referencia vs copia en diccionarios")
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
            print("Saliendo del menú Bloque 10...")
            break
        else:
            print("Opción inválida, intente nuevamente.")

# Ejecutar menú
if __name__ == "__main__":
    menu_Bloque10()
