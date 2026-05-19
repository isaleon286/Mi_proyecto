# BLOQUE 4: ENTRADA Y SALIDA

import os
from menu import TxtPersistence, guardar_todos_ejercicios

def ejercicio_nombre_edad():
    #Solicita nombre y edad y muestra un mensaje personalizado
    nombre = input("Ingrese su nombre: ")
    edad = int(input("Ingrese su edad: "))
    print(f"👤 Hola {nombre}, tienes {edad} años.")


def ejercicio_suma_promedio():
    """Lee dos números, calcula su suma y promedio"""
    num1 = int(input("Ingrese el primer número: "))
    num2 = int(input("Ingrese el segundo número: "))
    suma = num1 + num2
    promedio = suma / 2
    print(f"Números: {num1}, {num2}")
    print(f"Suma = {suma}, Promedio = {promedio}")


def ejercicio_concatenacion():
    """Demuestra qué pasa al concatenar input sin conversión"""
    numero = input("Ingrese un número (como texto): ")
    resultado = numero + "5"
    print(f"Concatenación: {resultado}")
    print("Explicación: el input es string, por eso se une como texto.")


def _guardar_todos():
    root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    persistence = TxtPersistence(os.path.join(root_dir, "Data", "txt"))
    opciones = {
        "1": ("Solicitar nombre y edad", ejercicio_nombre_edad),
        "2": ("Calcular suma y promedio", ejercicio_suma_promedio),
        "3": ("Concatenar input sin conversión", ejercicio_concatenacion)
    }
    prompts = {
        "1": ["isabela", "25"],
        "2": ["4", "10"],
        "3": ["7"]
    }
    guardar_todos_ejercicios("4", opciones, persistence, prompts=prompts)
    input("Presione ENTER para continuar...")

# MENÚ PRINCIPAL DEL BLOQUE 4
def menu_Bloque4():
    opciones = {
        "1": ("Solicitar nombre y edad", ejercicio_nombre_edad),
        "2": ("Calcular suma y promedio", ejercicio_suma_promedio),
        "3": ("Concatenar input sin conversión", ejercicio_concatenacion),
        "4": ("Salir", None),
        "5": ("Guardar todos los ejercicios en .txt", _guardar_todos)
    }

    while True:
        print("\n=== BLOQUE 4: ENTRADA Y SALIDA ===")
        for key, (descripcion, _) in opciones.items():
            print(f"{key}. {descripcion}")

        seleccion = input("Seleccione una opción: ")

        if seleccion == "4":
            print("Cerrando menú del Bloque 4...")
            break
        elif seleccion == "5":
            _guardar_todos()
        elif seleccion in opciones:
            opciones[seleccion][1]()  # ejecuta la función correspondiente
        else:
            print("Opción inválida, intente nuevamente.")


# Ejecutar menú si se corre directamente
if __name__ == "__main__":
    menu_Bloque4()
