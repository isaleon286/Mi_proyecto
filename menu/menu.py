from .boton import Boton
from .marco import Marco

class Menu:
    def __init__(self, titulo, botones=None, marco=None):
        self.titulo = titulo
        self.botones = botones or []
        self.marco = marco or Marco()

    def mostrar(self):
        self.marco.limpiar()
        self.marco.dibujar_titulo(self.titulo)
        for boton in self.botones:
            print(str(boton))
        print()

    def seleccionar(self, opcion):
        seleccionado = str(opcion).upper().strip()
        for boton in self.botones:
            if boton.key.upper() == seleccionado:
                return boton
        return None
