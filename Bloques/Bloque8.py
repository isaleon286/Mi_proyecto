# BLOQUE 8: LISTAS

import os
from menu import TxtPersistence, guardar_todos_ejercicios

def ejercicio_crear_lista():
    """Crea una lista, agrega 3 elementos con append(), la ordena y la muestra"""
    lista = []
    for elemento in [5, 2, 9]:
        lista.append(elemento)
    print(f"Lista inicial: {lista}")
    lista.sort()
    print(f"Lista ordenada: {lista}")


def ejercicio_operaciones_lista():
    """Calcula suma, máximo y mínimo de una lista fija"""
    numeros = [5, 3, 8, 1, 9, 3]
    print(f"Lista: {numeros}")
    print(f"Suma total: {sum(numeros)}")
    print(f"Valor máximo: {max(numeros)}")
    print(f"Valor mínimo: {min(numeros)}")


def ejercicio_referencia_vs_copia():
    """Demuestra la diferencia entre referencia y copia en listas"""
    lista = [1, 2, 3]
    copia_ref = lista 
    copia_ref.append(4)
    print(f"Lista original tras modificar copia_ref: {lista}")
    print("Explicación: ambas variables apuntan al mismo objeto en memoria.")


def _guardar_todos():
    root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    persistence = TxtPersistence(os.path.join(root_dir, "Data", "txt"))
    opciones = {
        "1": ("Crear lista y ordenarla", ejercicio_crear_lista),
        "2": ("Operaciones básicas en lista", ejercicio_operaciones_lista),
        "3": ("Referencia vs copia en listas", ejercicio_referencia_vs_copia)
    }
    guardar_todos_ejercicios("8", opciones, persistence)
    input("Presione ENTER para continuar...")

# MENÚ PRINCIPAL DEL BLOQUE 8
def menu_Bloque8():
    opciones = {
        "1": ("Crear lista y ordenarla", ejercicio_crear_lista),
        "2": ("Operaciones básicas en lista", ejercicio_operaciones_lista),
        "3": ("Referencia vs copia en listas", ejercicio_referencia_vs_copia),
        "4": ("Salir", None),
        "5": ("Guardar todos los ejercicios en .txt", _guardar_todos)
    }

    while True:
        print("\n=== BLOQUE 8: LISTAS ===")
        for key, (descripcion, _) in opciones.items():
            print(f"{key}. {descripcion}")

        seleccion = input("Seleccione una opción: ")

        if seleccion == "4":
            print("Cerrando menú del Bloque 8...")
            break
        elif seleccion == "5":
            _guardar_todos()
        elif seleccion in opciones:
            opciones[seleccion][1]() 
        else:
            print("Opción inválida, intente nuevamente.")


if __name__ == "__main__":
    menu_Bloque8()
