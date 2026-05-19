# BLOQUE 9: TUPLAS

import os
from menu import TxtPersistence, guardar_todos_ejercicios

def ejercicio_tupla_inmutable():
    """Crea una tupla e intenta modificarla para mostrar el error"""
    tupla = (10, 20, 30, 40)
    print(f"Tupla original: {tupla}")
    try:
        tupla[0] = 99 
    except TypeError as e:
        print(f"No se puede modificar la tupla: {e}")


def ejercicio_unpacking():
    """Usa unpacking para separar valores de una tupla"""
    tupla = (100, 200, 300, 400)
    a, b, *resto = tupla
    print(f"a = {a}, b = {b}, resto = {resto}")


def ejercicio_coordenadas():
    """Recorre una lista de coordenadas (tuplas) e imprime x e y"""
    coordenadas = [(1, 2), (3, 4), (5, 6)]
    for x, y in coordenadas:
        print(f"Coordenada -> x: {x}, y: {y}")


def _guardar_todos():
    root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    persistence = TxtPersistence(os.path.join(root_dir, "Data", "txt"))
    opciones = {
        "1": ("Tupla inmutable", ejercicio_tupla_inmutable),
        "2": ("Unpacking de tupla", ejercicio_unpacking),
        "3": ("Recorrer coordenadas", ejercicio_coordenadas)
    }
    guardar_todos_ejercicios("9", opciones, persistence)
    input("Presione ENTER para continuar...")

# MENÚ PRINCIPAL DEL BLOQUE 9
def menu_Bloque9():
    opciones = {
        "1": ("Tupla inmutable", ejercicio_tupla_inmutable),
        "2": ("Unpacking de tupla", ejercicio_unpacking),
        "3": ("Recorrer coordenadas", ejercicio_coordenadas),
        "4": ("Salir", None),
        "5": ("Guardar todos los ejercicios en .txt", _guardar_todos)
    }

    while True:
        print("\n=== BLOQUE 9: TUPLAS ===")
        for key, (descripcion, _) in opciones.items():
            print(f"{key}. {descripcion}")

        seleccion = input("Seleccione una opción: ")

        if seleccion == "4":
            print("Cerrando menú del Bloque 9...")
            break
        elif seleccion == "5":
            _guardar_todos()
        elif seleccion in opciones:
            opciones[seleccion][1]()
        else:
            print("Opción inválida, intente nuevamente.")


# Ejecutar menú si se corre directamente
if __name__ == "__main__":
    menu_Bloque9()
