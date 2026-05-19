import os
from menu import Boton, Marco, Tabla, JSONHandler, TxtPersistence, Menu, SubMenu

# BLOQUE 1: CONSTRUCTOR __init__
class Producto:
    def __init__(self, codigo, nombre, precio):
        if precio < 0:
            raise ValueError("El precio no puede ser negativo")
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio

    def __str__(self):
        return f"{self.codigo} - {self.nombre}: ${self.precio:.2f}"


class Estudiante:
    def __init__(self, nombre: str, notas=None):
        self.nombre = nombre
        self.notas = list(notas) if notas is not None else []

    @classmethod
    def desde_diccionario(cls, datos: dict):
        return cls(datos.get("nombre"), datos.get("notas", []))

    def __str__(self):
        return f"{self.nombre}: {self.notas}"


def ejercicio_producto(tabla=None):
    tabla = tabla or Tabla()
    try:
        p1 = Producto("P001", "Laptop", 900)
        p2 = Producto("P002", "Mouse", 25)
        filas = [
            [p1.codigo, p1.nombre, f"${p1.precio:.2f}"],
            [p2.codigo, p2.nombre, f"${p2.precio:.2f}"]
        ]
        tabla.mostrar(["Código", "Nombre", "Precio"], filas)
    except ValueError as e:
        print(f"Error al crear producto: {e}")


def ejercicio_validacion_precio(tabla=None):
    tabla = tabla or Tabla()
    try:
        Producto("P003", "Teclado", -50)
    except ValueError as err:
        print(f"Error al crear producto: {err}")
        print("No se permite un precio menor que cero.")
        return
    tabla.mostrar(["Código", "Nombre", "Precio"], [["P003", "Teclado", "-50"]])


def ejercicio_estudiante(tabla=None):
    tabla = tabla or Tabla()
    e1 = Estudiante("Ana")
    e2 = Estudiante("Luis", [8, 9, 10])
    filas = [[e1.nombre, str(e1.notas)], [e2.nombre, str(e2.notas)]]
    tabla.mostrar(["Nombre", "Notas"], filas)


def ejercicio_estudiante_dict(tabla=None):
    tabla = tabla or Tabla()
    datos = {"nombre": "Carlos", "notas": [7, 8]}
    estudiante = Estudiante.desde_diccionario(datos)
    filas = [[estudiante.nombre, str(estudiante.notas)]]
    tabla.mostrar(["Nombre", "Notas"], filas)


def _ejecutar_todos_ejercicios(submenu, funciones, persistence):
    contenidos = []
    for ejercicio in submenu.ejercicios:
        funcion = funciones.get(ejercicio.get("funcion"))
        contenidos.append(f"=== EJERCICIO {ejercicio['id']} ===")
        contenidos.append(f"Título: {ejercicio.get('titulo', '')}")
        contenidos.append(f"Descripción: {ejercicio.get('descripcion', '')}")
        contenidos.append(f"Metodología: {ejercicio.get('metodologia', '')}")
        contenidos.append("Resultado:")

        if funcion is None:
            contenidos.append("Función del ejercicio no encontrada.")
            contenidos.append("")
            continue

        resultado = submenu._capturar_salida(lambda: funcion(Tabla()))
        contenidos.append(resultado.strip())
        contenidos.append("")

    contenido_completo = "\n".join(contenidos).strip() + "\n"
    path = persistence.save_batch("1", contenido_completo)
    print(f"Archivo .txt con todos los ejercicios guardado en: {path}")
    input("Presione ENTER para regresar al menú...")


def menu_Bloque1():
    root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    config_path = os.path.join(root_dir, "Data", "menu_data.json")
    persistence_path = os.path.join(root_dir, "Data", "txt")

    marco = Marco()
    handler = JSONHandler(config_path)
    bloque_data = handler.get_bloque("bloque1")

    if not bloque_data:
        raise RuntimeError("No se encontró la configuración del Bloque 1 en el archivo JSON.")

    menu_principal = Menu(
        bloque_data.get("titulo", "BLOQUE 1"),
        botones=[
            Boton("1", "Ver ejercicios de Bloque 1"),
            Boton("2", "Ejecutar todos los ejercicios"),
            Boton("S", "Salir al menú principal")
        ],
        marco=marco
    )

    submenu = SubMenu("bloque1", bloque_data, marco=marco)
    persistence = TxtPersistence(persistence_path)
    funciones = {
        "ejercicio_producto": ejercicio_producto,
        "ejercicio_validacion_precio": ejercicio_validacion_precio,
        "ejercicio_estudiante": ejercicio_estudiante,
        "ejercicio_estudiante_dict": ejercicio_estudiante_dict,
    }

    while True:
        menu_principal.mostrar()
        seleccion = input("Seleccione una opción: ").strip().upper()

        if seleccion == "S":
            print("Volviendo al menú principal...")
            break

        if seleccion == "1":
            while True:
                submenu.mostrar()
                seleccion_ejercicio = input("Seleccione un ejercicio o S para volver: ").strip().upper()
                ejercicio = submenu.seleccionar_ejercicio(seleccion_ejercicio)

                if ejercicio is None:
                    print("Opción inválida, intente nuevamente.")
                    input("Presione ENTER para continuar...")
                    continue

                if ejercicio.get("volver"):
                    break

                funcion = funciones.get(ejercicio.get("funcion"))
                if funcion is None:
                    print("Función del ejercicio no encontrada.")
                    input("Presione ENTER para continuar...")
                    continue

                submenu.ejecutar_ejercicio(ejercicio, lambda: funcion(Tabla()), persistence=persistence)
                input("Presione ENTER para regresar al submenú...")
        elif seleccion == "2":
            _ejecutar_todos_ejercicios(submenu, funciones, persistence)
        else:
            print("Opción inválida, intente nuevamente.")
            input("Presione ENTER para continuar...")


if __name__ == "__main__":
    menu_Bloque1()


