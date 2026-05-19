# BLOQUE 14: UNPACKING

import os
from menu import TxtPersistence, guardar_todos_ejercicios

def ejercicio_unpack_tupla():
    #Desempaqueta una tupla en variables
    tupla = (10, 20, 30, 40)
    primera, *mitad, ultima = tupla
    print(f"Primera: {primera}, Mitad: {mitad}, Última: {ultima}")


def ejercicio_unpack_lista():
    #Usa *lista para pasar argumentos a una función
    def multiplicar(a, b, c):
        return a * b * c

    lista = [2, 3, 4]
    resultado = multiplicar(*lista)
    print(f"Multiplicación de {lista} = {resultado}")


def ejercicio_combinar_dicts():
    #Combina dos diccionarios usando ** sin modificar los originales
    dict1 = {"a": 1, "b": 2}
    dict2 = {"c": 3, "d": 4}
    combinado = {**dict1, **dict2}
    print(f"Diccionario combinado: {combinado}")
    print(f"Dict1 original: {dict1}")
    print(f"Dict2 original: {dict2}")

# MENÚ PRINCIPAL DEL BLOQUE 14
def _guardar_todos():
    root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    persistence = TxtPersistence(os.path.join(root_dir, "Data", "txt"))
    opciones = {
        "1": ("Desempaquetar tupla en variables", ejercicio_unpack_tupla),
        "2": ("Usar *lista para pasar argumentos", ejercicio_unpack_lista),
        "3": ("Combinar diccionarios con **", ejercicio_combinar_dicts)
    }
    guardar_todos_ejercicios("14", opciones, persistence)
    input("Presione ENTER para continuar...")


def menu_Bloque14():
    opciones = {
        "1": ("Desempaquetar tupla en variables", ejercicio_unpack_tupla),
        "2": ("Usar *lista para pasar argumentos", ejercicio_unpack_lista),
        "3": ("Combinar diccionarios con **", ejercicio_combinar_dicts),
        "4": ("Salir", None),
        "5": ("Guardar todos los ejercicios en .txt", _guardar_todos)
    }

    while True:
        print("\n=== BLOQUE 14: UNPACKING ===")
        for key, (descripcion, _) in opciones.items():
            print(f"{key}. {descripcion}")

        seleccion = input("Seleccione una opción: ")

        if seleccion == "4":
            print("Cerrando menú del Bloque 14...")
            break
        elif seleccion == "5":
            _guardar_todos()
        elif seleccion in opciones:
            opciones[seleccion][1]()  # ejecuta la función correspondiente
        else:
            print("Opción inválida, intente nuevamente.")


# Ejecutar menú si se corre directamente
if __name__ == "__main__":
    menu_Bloque14()
