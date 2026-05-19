# BLOQUE 6: BUCLES (for / while)

import os
from menu import TxtPersistence, guardar_todos_ejercicios

def ejercicio_while():
    """Imprime los números del 1 al 10 usando while"""
    numero = 1
    while numero <= 10:
        print(f"Número: {numero}")
        numero += 1


def ejercicio_frutas():
    """Recorre una lista de frutas con enumerate()"""
    frutas = ["manzana", "pera", "uva", "naranja", "sandía"]
    for idx, fruta in enumerate(frutas, start=1):
        print(f"{idx}. {fruta}")


def ejercicio_cuadrados_pares():
    """Genera lista de cuadrados de números pares del 1 al 10"""
    pares_cuadrados = [n**2 for n in range(1, 11) if n % 2 == 0]
    print("Lista de cuadrados de pares:", pares_cuadrados)


def _guardar_todos():
    root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    persistence = TxtPersistence(os.path.join(root_dir, "Data", "txt"))
    opciones = {
        "1": ("Imprimir números del 1 al 10 (while)", ejercicio_while),
        "2": ("Recorrer frutas con enumerate()", ejercicio_frutas),
        "3": ("Cuadrados de pares del 1 al 10", ejercicio_cuadrados_pares)
    }
    guardar_todos_ejercicios("6", opciones, persistence)
    input("Presione ENTER para continuar...")


# MENÚ PRINCIPAL DEL BLOQUE 6
def menu_Bloque6():
    opciones = {
        "1": ("Imprimir números del 1 al 10 (while)", ejercicio_while),
        "2": ("Recorrer frutas con enumerate()", ejercicio_frutas),
        "3": ("Cuadrados de pares del 1 al 10", ejercicio_cuadrados_pares),
        "4": ("Salir", None),
        "5": ("Guardar todos los ejercicios en .txt", _guardar_todos)
    }

    while True:
        print("\n=== BLOQUE 6: BUCLES ===")
        for key, (descripcion, _) in opciones.items():
            print(f"{key}. {descripcion}")

        seleccion = input("Seleccione una opción: ")

        if seleccion == "4":
            print("Cerrando menú del Bloque 6...")
            break
        elif seleccion == "5":
            _guardar_todos()
        elif seleccion in opciones:
            opciones[seleccion][1]()  # ejecuta la función correspondiente
        else:
            print("Opción inválida, intente nuevamente.")


if __name__ == "__main__":
    menu_Bloque6()

