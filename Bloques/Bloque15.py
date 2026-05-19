# Bloque 15: Funciones de Orden Superior (map, filter, reduce)

import os
from menu import TxtPersistence, guardar_todos_ejercicios
from functools import reduce

def ejercicio1():
    # Usa map() para incrementar en 1 cada elemento de [2,4,6]
    numeros = [2, 4, 6]
    resultado = list(map(lambda x: x + 1, numeros))
    print("Lista original:", numeros)
    print("Resultado con map (+1):", resultado)

def ejercicio2():
    # Usa filter() para obtener los mayores a 3 de [1,2,3,4,5]
    numeros = [1, 2, 3, 4, 5]
    resultado = list(filter(lambda x: x > 3, numeros))
    print("Lista original:", numeros)
    print("Resultado con filter (>3):", resultado)

def ejercicio3():
    # Usa reduce() para multiplicar todos los elementos de [1,2,3,4]
    numeros = [1, 2, 3, 4]
    resultado = reduce(lambda x, y: x * y, numeros)
    print("Lista original:", numeros)
    print("Resultado con reduce (multiplicación):", resultado)


def _guardar_todos():
    root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    persistence = TxtPersistence(os.path.join(root_dir, "Data", "txt"))
    opciones = {
        "1": ("Incrementar en 1 cada elemento con map()", ejercicio1),
        "2": ("Filtrar mayores a 3 con filter()", ejercicio2),
        "3": ("Multiplicar todos los elementos con reduce()", ejercicio3)
    }
    guardar_todos_ejercicios("15", opciones, persistence)
    input("Presione ENTER para continuar...")

# Menú general para Bloque 15
def menu_Bloque15():
    while True:
        print("\n--- MENÚ BLOQUE 15: FUNCIONES DE ORDEN SUPERIOR ---")
        print("1. Incrementar en 1 cada elemento con map()")
        print("2. Filtrar mayores a 3 con filter()")
        print("3. Multiplicar todos los elementos con reduce()")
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
            print("Saliendo del menú Bloque 15...")
            break
        else:
            print("Opción inválida, intente nuevamente.")

# Ejecutar menú
if __name__ == "__main__":
    menu_Bloque15()
