import io
import sys
from .menu import Menu
from .boton import Boton

class SubMenu(Menu):
    def __init__(self, bloque_key, bloque_data, marco=None):
        super().__init__(bloque_data.get("titulo", "Submenú"), marco=marco)
        self.bloque_key = bloque_key
        self.descripcion = bloque_data.get("descripcion", "")
        self.ejercicios = bloque_data.get("ejercicios", [])
        self.botones = [Boton(str(item["id"]), item["titulo"]) for item in self.ejercicios]
        self.botones.append(Boton("S", "Volver"))

    def mostrar(self):
        self.marco.limpiar()
        self.marco.dibujar_titulo(self.titulo)
        if self.descripcion:
            print(self.descripcion)
            print()
        for boton in self.botones:
            print(str(boton))
        print()

    def seleccionar_ejercicio(self, opcion):
        valor = str(opcion).upper().strip()
        if valor == "S":
            return {"volver": True}
        for ejercicio in self.ejercicios:
            if str(ejercicio.get("id")) == valor:
                return ejercicio
        return None

    def ejecutar_ejercicio(self, ejercicio, funcion, persistence=None):
        self.marco.limpiar()
        self.marco.dibujar_titulo(f"{self.titulo} - Ejercicio {ejercicio['id']}")

        print("Descripción:")
        print(ejercicio.get("descripcion", ""))
        print("\nMetodología:")
        print(ejercicio.get("metodologia", ""))
        print("\nResultado:")

        resultado = self._capturar_salida(funcion)
        print(resultado)

        if persistence:
            contenido = self._arma_contenido(ejercicio, resultado)
            path = persistence.save(self.bloque_key.replace("bloque", ""), ejercicio["id"], contenido)
            print(f"Archivo .txt guardado en: {path}")

        return resultado

    def _capturar_salida(self, funcion):
        stdout_original = sys.stdout
        buffer = io.StringIO()
        sys.stdout = buffer
        try:
            funcion()
        finally:
            sys.stdout = stdout_original
        return buffer.getvalue()

    def _arma_contenido(self, ejercicio, resultado):
        piezas = [
            f"Bloque: {self.bloque_key}",
            f"Ejercicio: {ejercicio['id']}",
            f"Título: {ejercicio.get('titulo', '')}",
            f"Descripción: {ejercicio.get('descripcion', '')}",
            f"Metodología: {ejercicio.get('metodologia', '')}",
            "Resultado:",
            resultado.strip(),
        ]
        return "\n".join(piezas)
