# BLOQUE 2: VARIABLES Y TIPOS DE DATOS

import os
from menu import TxtPersistence, guardar_todos_ejercicios

def ejercicio_tipos_basicos():
    #Declara variables de tipos simples y complejos e imprime sus valores
    entero = 19
    flotante = 3.14
    cadena = "Hola Python"
    booleano = True
    nulo = None

    lista = [1, 2, 3, "python"]
    tupla = (10, "texto", 3.5)
    diccionario = {"nombre": "Ana", "edad": 25}
    conjunto = {1, 2, 3, 4}

    print(f"Entero: {entero}, Flotante: {flotante}, Cadena: {cadena}, Booleano: {booleano}, Nulo: {nulo}")
    print(f"Lista: {lista}, Tupla: {tupla}, Diccionario: {diccionario}, Conjunto: {conjunto}")


def ejercicio_lista_indices():
    #Crea una lista y muestra primer, último y un rango de elementos
    lista = [10, 20, 30, 40, 50]
    print(f"Lista completa: {lista}")
    print(f"Primer elemento: {lista[0]}")
    print(f"Último elemento: {lista[-1]}")
    print(f"Elementos del índice 1 al 3: {lista[1:4]}")


def ejercicio_clase_con_datos():
    """Crea una clase con un método que maneje str, list y dict"""
    class Datos:
        def mostrar(self):
            texto = "Programación"
            lista = ["Python", "Java", "C++"]
            diccionario = {"lenguaje": "Python", "nivel": "Básico"}

            print(f"Primer carácter del texto: {texto[0]}")
            print(f"Último elemento de la lista: {lista[-1]}")
            print(f"Valor de la clave 'lenguaje': {diccionario['lenguaje']}")

    datos = Datos()
    datos.mostrar()


def _guardar_todos():
    root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    persistence = TxtPersistence(os.path.join(root_dir, "Data", "txt"))
    opciones = {
        "1": ("Declarar variables de distintos tipos", ejercicio_tipos_basicos),
        "2": ("Trabajar con índices y slicing en listas", ejercicio_lista_indices),
        "3": ("Clase con str, list y dict", ejercicio_clase_con_datos)
    }
    guardar_todos_ejercicios("2", opciones, persistence)
    input("Presione ENTER para continuar...")

# MENÚ PRINCIPAL DEL BLOQUE 2
def menu_Bloque2():
    opciones = {
        "1": ("Declarar variables de distintos tipos", ejercicio_tipos_basicos),
        "2": ("Trabajar con índices y slicing en listas", ejercicio_lista_indices),
        "3": ("Clase con str, list y dict", ejercicio_clase_con_datos),
        "4": ("Salir", None),
        "5": ("Guardar todos los ejercicios en .txt", _guardar_todos)
    }

    while True:
        print("\n=== BLOQUE 2: VARIABLES Y TIPOS DE DATOS ===")
        for key, (descripcion, _) in opciones.items():
            print(f"{key}. {descripcion}")

        seleccion = input("Seleccione una opción: ")

        if seleccion == "4":
            print("Cerrando menú del Bloque 2...")
            break
        elif seleccion == "5":
            _guardar_todos()
        elif seleccion in opciones:
            opciones[seleccion][1]()  # ejecuta la función correspondiente
        else:
            print("Opción inválida, intente nuevamente.")


# Ejecutar menú si se corre directamente
if __name__ == "__main__":
    menu_Bloque2()
