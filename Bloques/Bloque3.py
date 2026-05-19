# BLOQUE 3: OPERADORES

import os
from menu import TxtPersistence, guardar_todos_ejercicios

def ejercicio_operadores_aritmeticos():
    #Muestra resultados de operadores aritméticos con a=20 y b=4
    a, b = 20, 4
    print(f"Suma: {a + b}")
    print(f"Resta: {a - b}")
    print(f"Multiplicación: {a * b}")
    print(f"División decimal: {a / b}")
    print(f"División entera: {a // b}")
    print(f"Módulo: {a % b}")
    print(f"Potencia: {a ** b}")


def ejercicio_comparacion_listas():
    #Demuestra diferencia entre == y is en listas
    lista1 = [1, 2]
    lista2 = [1, 2]
    lista3 = lista1
    print(f"lista1 == lista2 -> {lista1 == lista2}") 
    print(f"lista1 is lista2 -> {lista1 is lista2}")  
    print(f"lista1 is lista3 -> {lista1 is lista3}")  


def ejercicio_precedencia():
    """Evalúa expresión con precedencia de operadores"""
    x = 2 + 1 * 2 % 2 + (2 ** 1) // 2
    print(f"Resultado de la expresión: {x}")
    print("Explicación del orden: potencia -> módulo -> división entera -> suma")


def _guardar_todos():
    root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    persistence = TxtPersistence(os.path.join(root_dir, "Data", "txt"))
    opciones = {
        "1": ("Operadores aritméticos con a=20, b=4", ejercicio_operadores_aritmeticos),
        "2": ("Comparación de listas con == y is", ejercicio_comparacion_listas),
        "3": ("Precedencia de operadores en expresión", ejercicio_precedencia)
    }
    guardar_todos_ejercicios("3", opciones, persistence)
    input("Presione ENTER para continuar...")

# MENÚ PRINCIPAL DEL BLOQUE 3
def menu_Bloque3():
    opciones = {
        "1": ("Operadores aritméticos con a=20, b=4", ejercicio_operadores_aritmeticos),
        "2": ("Comparación de listas con == y is", ejercicio_comparacion_listas),
        "3": ("Precedencia de operadores en expresión", ejercicio_precedencia),
        "4": ("Salir", None),
        "5": ("Guardar todos los ejercicios en .txt", _guardar_todos)
    }

    while True:
        print("\n=== BLOQUE 3: OPERADORES ===")
        for key, (descripcion, _) in opciones.items():
            print(f"{key}. {descripcion}")

        seleccion = input("Seleccione una opción: ")

        if seleccion == "4":
            print("Cerrando menú del Bloque 3...")
            break
        elif seleccion == "5":
            _guardar_todos()
        elif seleccion in opciones:
            opciones[seleccion][1]()  # ejecuta la función correspondiente
        else:
            print("Opción inválida, intente nuevamente.")


# Ejecutar menú si se corre directamente
if __name__ == "__main__":
    menu_Bloque3()
