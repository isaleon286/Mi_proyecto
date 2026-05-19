class Tabla:
    def mostrar(self, headers, rows):
        if not headers or not rows:
            print("No hay datos para mostrar en tabla.")
            return

        anchuras = [len(str(header)) for header in headers]
        for row in rows:
            for index, cell in enumerate(row):
                anchuras[index] = max(anchuras[index], len(str(cell)))

        separador = "+" + "+".join("-" * (anchura + 2) for anchura in anchuras) + "+"
        print(separador)
        fila_headers = "| " + " | ".join(str(headers[i]).ljust(anchuras[i]) for i in range(len(headers))) + " |"
        print(fila_headers)
        print(separador)

        for row in rows:
            fila = "| " + " | ".join(str(row[i]).ljust(anchuras[i]) for i in range(len(headers))) + " |"
            print(fila)

        print(separador)
