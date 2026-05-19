import os
import platform

class Marco:
    def limpiar(self):
        comando = "cls" if platform.system().lower().startswith("win") else "clear"
        os.system(comando)

    def dibujar_titulo(self, titulo):
        ancho = max(len(titulo) + 4, 60)
        print("=" * ancho)
        print(f"= {titulo.center(ancho - 4)} =")
        print("=" * ancho)

    def dibujar_texto(self, texto):
        lineas = texto.splitlines() or [""]
        ancho = max(len(linea) for linea in lineas) + 4
        print("-" * ancho)
        for linea in lineas:
            print(f"| {linea.ljust(ancho - 4)} |")
        print("-" * ancho)
