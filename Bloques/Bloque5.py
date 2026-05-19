# BLOQUE 5: CONDICIONALES

import os
from menu import TxtPersistence, guardar_todos_ejercicios

def ejercicio_par_impar():
    """Determina si un número es par o impar"""
    numero = int(input("Ingrese un número: "))
    resultado = "PAR" if numero % 2 == 0 else "IMPAR"
    print(f"El número ingresado es {resultado}")


def ejercicio_calificacion():
    """Asigna calificación en letras según la nota numérica"""
    nota = int(input("Ingrese la nota: "))
    if nota >= 90:
        letra = "A"
    elif nota >= 80:
        letra = "B"
    elif nota >= 70:
        letra = "C"
    else:
        letra = "D"
    print(f"Calificación obtenida: {letra}")


def ejercicio_login():
    """Sistema de login simple"""
    usuario = input("Usuario: ")
    clave = input("Contraseña: ")
    if usuario == "admin" and clave == "123":
        print("Bienvenido al sistema")
    else:
        print("Acceso denegado")


def _guardar_todos():
    root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    persistence = TxtPersistence(os.path.join(root_dir, "Data", "txt"))
    opciones = {
        "1": ("Verificar número par/impar", ejercicio_par_impar),
        "2": ("Asignar calificación", ejercicio_calificacion),
        "3": ("Login de usuario", ejercicio_login)
    }
    prompts = {
        "1": ["4"],
        "2": ["85"],
        "3": ["admin", "123"]
    }
    guardar_todos_ejercicios("5", opciones, persistence, prompts=prompts)
    input("Presione ENTER para continuar...")

# MENÚ PRINCIPAL DEL BLOQUE 5
def menu_Bloque5():
    opciones = {
        "1": ("Verificar número par/impar", ejercicio_par_impar),
        "2": ("Asignar calificación", ejercicio_calificacion),
        "3": ("Login de usuario", ejercicio_login),
        "4": ("Salir", None),
        "5": ("Guardar todos los ejercicios en .txt", _guardar_todos)
    }

    while True:
        print("\n=== BLOQUE 5: CONDICIONALES ===")
        for key, (desc, _) in opciones.items():
            print(f"{key}. {desc}")

        seleccion = input("Seleccione una opción: ")

        if seleccion == "4":
            print("Cerrando menú del Bloque 5...")
            break
        elif seleccion == "5":
            _guardar_todos()
        elif seleccion in opciones:
            opciones[seleccion][1]()  # ejecuta la función correspondiente
        else:
            print("Opción inválida, intente nuevamente.")


# Ejecutar menú si se corre directamente
if __name__ == "__main__":
    menu_Bloque5()
