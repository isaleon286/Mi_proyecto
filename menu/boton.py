class Boton:
    def __init__(self, key, label, action=None, enabled=True):
        self.key = str(key)
        self.label = label
        self.action = action
        self.enabled = enabled

    def __str__(self):
        estado = "" if self.enabled else " (deshabilitado)"
        return f"[{self.key}] {self.label}{estado}"

    def activar(self):
        if not self.enabled:
            raise RuntimeError("Botón deshabilitado")
        if callable(self.action):
            return self.action()
        return None
