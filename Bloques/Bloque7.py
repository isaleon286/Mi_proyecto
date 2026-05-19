# BLOQUE 7: FUNCIONES

import os
from menu import TxtPersistence, guardar_todos_ejercicios

def ejercicio_doble():
    """Calcula el doble de un número"""
    def doble(x):
        return x * 2
    numero = int(input("Ingrese un número: "))
    print(f"El doble de {numero} es {doble(numero)}")


def ejercicio_sumar_lista():
    """Suma todos los elementos de una lista usando *args"""
    def sumar_todos(*numeros):
        return sum(numeros)

    entrada = input("Ingrese números separados por espacio: ").split()
    lista = [int(x) for x in entrada]
    resultado = sumar_todos(*lista)
    print(f"La suma de {lista} es {resultado}")


def ejercicio_factorial():
    """Calcula el factorial de un número de forma recursiva"""
    def factorial(n):
        return 1 if n == 0 else n * factorial(n - 1)

    numero = int(input("Ingrese un número para calcular su factorial: "))
    print(f"El factorial de {numero} es {factorial(numero)}")


def _guardar_todos():
    root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    persistence = TxtPersistence(os.path.join(root_dir, "Data", "txt"))
    opciones = {
        "1": ("Calcular el doble de un número", ejercicio_doble),
        "2": ("Sumar elementos de una lista (*args)", ejercicio_sumar_lista),
        "3": ("Factorial recursivo", ejercicio_factorial)
    }
    prompts = {
        "1": ["5"],
        "2": ["1 2 3"],
        "3": ["4"]
    }
    guardar_todos_ejercicios("7", opciones, persistence, prompts=prompts)
    input("Presione ENTER para continuar...")

# MENÚ PRINCIPAL DEL BLOQUE 7
def menu_Bloque7():
    opciones = {
        "1": ("Calcular el doble de un número", ejercicio_doble),
        "2": ("Sumar elementos de una lista (*args)", ejercicio_sumar_lista),
        "3": ("Factorial recursivo", ejercicio_factorial),
        "4": ("Salir", None),
        "5": ("Guardar todos los ejercicios en .txt", _guardar_todos)
    }

    while True:
        print("\n=== BLOQUE 7: FUNCIONES ===")
        for key, (descripcion, _) in opciones.items():
            print(f"{key}. {descripcion}")

        seleccion = input("Seleccione una opción: ")

        if seleccion == "4":
            print("Cerrando menú del Bloque 7...")
            break
        elif seleccion == "5":
            _guardar_todos()
        elif seleccion in opciones:
            opciones[seleccion][1]()
        else:
            print("⚠️ Opción inválida, intente nuevamente.")


# Ejecutar menú si se corre directamente
if __name__ == "__main__":
    menu_Bloque7()
