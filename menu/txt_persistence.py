import hashlib
import os
import datetime
import stat

class TxtPersistence:
    def __init__(self, folder):
        self.folder = os.path.abspath(folder)
        os.makedirs(self.folder, exist_ok=True)

    def save(self, bloque, ejercicio, contenido):
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"bloque{bloque}_ejercicio{ejercicio}_{timestamp}.txt"
        path = os.path.join(self.folder, filename)

        texto = self._formatear_contenido(bloque, ejercicio, contenido, timestamp)
        hash_value = self._calcular_hash(texto)

        with open(path, "w", encoding="utf-8") as archivo:
            archivo.write(texto)
            archivo.write("\n--- HASH INTEGRIDAD ---\n")
            archivo.write(hash_value)

        self._set_read_only(path)
        return path

    def save_batch(self, bloque, contenido):
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"bloque{bloque}_todos_{timestamp}.txt"
        path = os.path.join(self.folder, filename)

        texto = self._formatear_contenido(bloque, "todos", contenido, timestamp)
        hash_value = self._calcular_hash(texto)

        with open(path, "w", encoding="utf-8") as archivo:
            archivo.write(texto)
            archivo.write("\n--- HASH INTEGRIDAD ---\n")
            archivo.write(hash_value)

        self._set_read_only(path)
        return path

    def verify(self, path):
        if not os.path.exists(path):
            return False

        with open(path, "r", encoding="utf-8") as archivo:
            contenido = archivo.read().rstrip()

        if "--- HASH INTEGRIDAD ---" not in contenido:
            return False

        texto, hash_stored = contenido.rsplit("--- HASH INTEGRIDAD ---", 1)
        hash_stored = hash_stored.strip()
        return hash_stored == self._calcular_hash(texto.rstrip())

    def _formatear_contenido(self, bloque, ejercicio, contenido, timestamp):
        return "\n".join([
            "=== INICIO ===",
            f"Timestamp: {timestamp}",
            f"Bloque: {bloque}",
            f"Ejercicio: {ejercicio}",
            "",
            str(contenido).strip(),
        ])

    def _calcular_hash(self, texto):
        return hashlib.sha256(texto.encode("utf-8")).hexdigest()

    def _set_read_only(self, path):
        try:
            os.chmod(path, stat.S_IREAD)
        except PermissionError:
            pass
