import json
import os

class JSONHandler:
    def __init__(self, filepath):
        self.filepath = filepath
        self.data = self._load()

    def _load(self):
        if not os.path.exists(self.filepath):
            raise FileNotFoundError(f"JSON no encontrado: {self.filepath}")
        with open(self.filepath, encoding="utf-8") as archivo:
            return json.load(archivo)

    def get_bloque(self, bloque_key):
        return self.data.get(bloque_key, {})
