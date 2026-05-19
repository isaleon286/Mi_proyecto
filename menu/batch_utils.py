import builtins
import io
import sys
from contextlib import redirect_stdout


def capturar_salida(funcion, respuestas=None):
    respuestas_iter = iter(respuestas or [])
    entrada_original = builtins.input

    def entrada_simulada(prompt=""):
        try:
            return next(respuestas_iter)
        except StopIteration:
            raise RuntimeError(f"No hay más respuestas simuladas para input: {prompt}")

    buffer = io.StringIO()
    try:
        if respuestas is not None:
            builtins.input = entrada_simulada
        with redirect_stdout(buffer):
            funcion()
    finally:
        builtins.input = entrada_original

    return buffer.getvalue()


def guardar_todos_ejercicios(bloque, opciones, persistence, prompts=None):
    contenido = []
    prompts = prompts or {}

    for key in sorted(opciones.keys(), key=lambda k: int(k) if str(k).isdigit() else k):
        descripcion, funcion = opciones[key]
        if funcion is None:
            continue

        contenido.append(f"=== Ejercicio {key} ===")
        contenido.append(f"Título: {descripcion}")
        contenido.append("Resultado:")

        respuestas = prompts.get(key)
        resultado = capturar_salida(funcion, respuestas=respuestas)
        contenido.append(resultado.strip())
        contenido.append("")

    path = persistence.save_batch(str(bloque), "\n".join(contenido).strip() + "\n")
    print(f"Archivo .txt con todos los ejercicios guardado en: {path}")
    return path
