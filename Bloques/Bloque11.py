# Bloque 11: Conjuntos (set)

import os
from menu import TxtPersistence, guardar_todos_ejercicios

def ejercicio1():
    # Crea dos conjuntos y calcula unión, intersección y diferencia
    A = {1, 2, 3, 4}
    B = {3, 4, 5, 6}
    print("Conjunto A:", A)
    print("Conjunto B:", B)
    print("Unión (A | B):", A | B)
    print("Intersección (A & B):", A & B)
    print("Diferencia (A - B):", A - B)

def ejercicio2():
    # Elimina los duplicados de [1,2,2,3,3,3,4] usando set
    lista = [1, 2, 2, 3, 3, 3, 4]
    sin_duplicados = list(set(lista))
    print("Lista original:", lista)
    print("Lista sin duplicados:", sin_duplicados)

def ejercicio3():
    # Calcula (A|B) - (A&B). Explica el resultado.
    A = {1, 2, 3, 4}
    B = {3, 4, 5, 6}
    resultado = (A | B) - (A & B)
    print("Resultado de (A|B) - (A&B):", resultado)
    print("Explicación: es la diferencia simétrica, elementos que no comparten ambos conjuntos.")


def _guardar_todos():
    root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    persistence = TxtPersistence(os.path.join(root_dir, "Data", "txt"))
    opciones = {
        "1": ("Calcular unión, intersección y diferencia de dos conjuntos", ejercicio1),
        "2": ("Eliminar duplicados de una lista usando set", ejercicio2),
        "3": ("Calcular diferencia simétrica (A|B) - (A&B)", ejercicio3)
    }
    guardar_todos_ejercicios("11", opciones, persistence)
    input("Presione ENTER para continuar...")

# Menú general para Bloque 11
def menu_Bloque11():
    while True:
        print("\n--- MENÚ BLOQUE 11: CONJUNTOS ---")
        print("1. Calcular unión, intersección y diferencia de dos conjuntos")
        print("2. Eliminar duplicados de una lista usando set")
        print("3. Calcular diferencia simétrica (A|B) - (A&B)")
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
            print("Saliendo del menú Bloque 11...")
            break
        else:
            print("Opción inválida, intente nuevamente.")

# Ejecutar menú
if __name__ == "__main__":
    menu_Bloque11()
