# bloques/bloque0_intro.py
"""
BLOQUE 0: INTRODUCCIÓN A LA POO
Ejercicios:
1. Identificar 5 clases para biblioteca
2. Crear clase Persona y 3 objetos
3. Explicar diferencia clase/objeto
"""

import os
from menu import TxtPersistence, guardar_todos_ejercicios

class Persona:
    """Clase que representa una persona."""

    def __init__(self, nombre: str, edad: int):
        if edad < 0:
            raise ValueError("La edad no puede ser negativa")
        self.nombre = nombre
        self.edad = edad

    def __str__(self):
        return f"{self.nombre} ({self.edad} años)"


def ejercicio1():
    print("\n--- Ejercicio 1: Clases para biblioteca ---")
    clases = ["Libro", "Usuario", "Prestamo", "Autor", "Categoria"]
    for c in clases:
        print(f"- {c}")


def ejercicio2():
    print("\n--- Ejercicio 2: Instancias de Persona ---")
    try:
        p1 = Persona("Ana", 25)
        p2 = Persona("Luis", 30)
        p3 = Persona("Mía", 22)
        for p in [p1, p2, p3]:
            print(p)
    except ValueError as e:
        print(f"Error: {e}")


def ejercicio3():
    print("\n--- Ejercicio 3: Diferencia entre clase y objeto ---")
    print("Clase: Plantilla o molde (ej: Persona)")
    print("Objeto: Instancia concreta de una clase (ej: Persona('Ana',25))")


def _guardar_todos():
    root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    persistence = TxtPersistence(os.path.join(root_dir, "Data", "txt"))
    opciones = {
        "1": ("Ejercicio 1 - Clases biblioteca", ejercicio1),
        "2": ("Ejercicio 2 - Instancias de Persona", ejercicio2),
        "3": ("Ejercicio 3 - Explicación", ejercicio3)
    }
    guardar_todos_ejercicios("0", opciones, persistence)
    input("Presione ENTER para continuar...")


def menu_Bloque():
    """Función principal del bloque 0."""
    while True:
        print("\n=== BLOQUE 0: INTRO A POO ===")
        print("1. Ejercicio 1 - Clases biblioteca")
        print("2. Ejercicio 2 - Instancias de Persona")
        print("3. Ejercicio 3 - Explicación")
        print("4. Guardar todos los ejercicios en .txt")
        print("0. Regresar")

        opcion = input("Opción: ")

        if opcion == "1":
            ejercicio1()
        elif opcion == "2":
            ejercicio2()
        elif opcion == "3":
            ejercicio3()
        elif opcion == "4":
            _guardar_todos()
        elif opcion == "0":
            break
        else:
            print("Opción inválida")


run = menu_Bloque