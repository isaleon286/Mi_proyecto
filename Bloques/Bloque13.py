# Bloque 13: Decoradores

import os
from menu import TxtPersistence, guardar_todos_ejercicios

# Ejercicio 1: Decorador que imprime "Iniciando..." antes de ejecutar la función
def decorador_iniciar(funcion):
    def wrapper(*args, **kwargs):
        print("Iniciando ...")
        return funcion(*args, **kwargs)
    return wrapper

@decorador_iniciar
def saludar():
    print("Hola, mundo!")

def ejercicio1():
    saludar()


# Ejercicio 2: Decorador que verifica que el argumento sea positivo antes de calcular su cuadrado
def decorador_positivo(funcion):
    def wrapper(x):
        if x < 0:
            print("Error: el número debe ser positivo")
            return None
        return funcion(x)
    return wrapper

@decorador_positivo
def cuadrado(x):
    return x ** 2

def ejercicio2():
    numero = int(input("Ingrese un número: "))
    resultado = cuadrado(numero)
    if resultado is not None:
        print(f"El cuadrado de {numero} es {resultado}")


def _guardar_todos():
    root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    persistence = TxtPersistence(os.path.join(root_dir, "Data", "txt"))
    opciones = {
        "1": ("Decorador que imprime 'Iniciando...' antes de ejecutar", ejercicio1),
        "2": ("Decorador que valida número positivo antes de calcular cuadrado", ejercicio2),
        "3": ("Decorador log que imprime antes de ejecutar suma", ejercicio3)
    }
    prompts = {
        "2": ["5"]
    }
    guardar_todos_ejercicios("13", opciones, persistence, prompts=prompts)
    input("Presione ENTER para continuar...")


# Ejercicio 3: Decorador de log que imprime antes de ejecutar la función
def log(funcion):
    def wrapper(*args, **kwargs):
        print("Llamando función ...")
        return funcion(*args, **kwargs)
    return wrapper

@log
def suma(a, b):
    return a + b

def ejercicio3():
    resultado = suma(2, 3)
    print("Resultado:", resultado)

# Menú general para Bloque 13
def menu_Bloque13():
    while True:
        print("\n--- MENÚ BLOQUE 13: DECORADORES ---")
        print("1. Decorador que imprime 'Iniciando...' antes de ejecutar")
        print("2. Decorador que valida número positivo antes de calcular cuadrado")
        print("3. Decorador log que imprime antes de ejecutar suma")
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
            print("Saliendo del menú Bloque 13...")
            break
        else:
            print("Opción inválida, intente nuevamente.")

# Ejecutar menú
if __name__ == "__main__":
    menu_Bloque13()
