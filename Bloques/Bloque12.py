# BLOQUE 12: EXCEPCIONES

import os
from menu import TxtPersistence, guardar_todos_ejercicios

def ejercicio_value_error():
    #Captura el ValueError al convertir input del usuario a int
    try:
        numero = int(input("Ingrese un número entero: "))
        print(f"Número ingresado correctamente: {numero}")
    except ValueError as err:
        print(f"Error: El valor ingresado no es válido -> {err}")


def ejercicio_index_error():
    #Captura IndexError al acceder a un índice inválido
    lista = [10, 20, 30]
    try:
        print(f"Accediendo al índice 5: {lista[5]}")
    except IndexError as err:
        print(f"Error: índice fuera de rango -> {err}")


def ejercicio_multiples_excepciones():
    #Maneja tanto ValueError como ZeroDivisionError
    try:
        num1 = int(input("Ingrese el primer número: "))
        num2 = int(input("Ingrese el segundo número: "))
        resultado = num1 / num2
        print(f"Resultado de la división: {resultado}")
    except ValueError as err:
        print(f"Error: Debe ingresar números enteros -> {err}")
    except ZeroDivisionError as err:
        print(f"Error: No se puede dividir entre cero -> {err}")


def _guardar_todos():
    root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    persistence = TxtPersistence(os.path.join(root_dir, "Data", "txt"))
    opciones = {
        "1": ("Capturar ValueError al convertir input a int", ejercicio_value_error),
        "2": ("Capturar IndexError al acceder índice inválido", ejercicio_index_error),
        "3": ("Manejar ValueError y ZeroDivisionError", ejercicio_multiples_excepciones)
    }
    prompts = {
        "1": ["10"],
        "3": ["10", "2"]
    }
    guardar_todos_ejercicios("12", opciones, persistence, prompts=prompts)
    input("Presione ENTER para continuar...")


# MENÚ PRINCIPAL DEL BLOQUE 12
def menu_Bloque12():
    opciones = {
        "1": ("Capturar ValueError al convertir input a int", ejercicio_value_error),
        "2": ("Capturar IndexError al acceder índice inválido", ejercicio_index_error),
        "3": ("Manejar ValueError y ZeroDivisionError", ejercicio_multiples_excepciones),
        "4": ("Salir", None),
        "5": ("Guardar todos los ejercicios en .txt", _guardar_todos)
    }

    while True:
        print("\n=== BLOQUE 12: EXCEPCIONES ===")
        for key, (descripcion, _) in opciones.items():
            print(f"{key}. {descripcion}")

        seleccion = input("Seleccione una opción: ")

        if seleccion == "4":
            print("Cerrando menú del Bloque 12...")
            break
        elif seleccion == "5":
            _guardar_todos()
        elif seleccion in opciones:
            opciones[seleccion][1]() 
        else:
            print("Opción inválida, intente nuevamente.")


# Ejecutar menú si se corre directamente
if __name__ == "__main__":
    menu_Bloque12()
