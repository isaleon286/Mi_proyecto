"""Programa principal con menú general para todos los bloques (0 al 17)."""

from Bloques import MENU_FUNCIONES, BLOQUE_TEMAS
from menu.tabla import Tabla


def mostrar_tabla_bloques():
    tabla = Tabla()
    headers = ["Bloque", "Tema"]
    rows = [[bloque, BLOQUE_TEMAS.get(bloque, "Tema desconocido")] for bloque in sorted(BLOQUE_TEMAS, key=int)]
    tabla.mostrar(headers, rows)


def menu_general():
    while True:
        print("\n=== MENÚ GENERAL DE LA GUÍA (Bloques 0 - 17) ===")
        mostrar_tabla_bloques()
        print("99. Salir\n")

        opcion = input("Seleccione un bloque: ").strip()

        if opcion == "99":
            print("Saliendo del programa principal...")
            break

        funcion = MENU_FUNCIONES.get(opcion)
        if funcion:
            funcion()
        else:
            print("Opción inválida, intente nuevamente.")


if __name__ == "__main__":
    menu_general()

