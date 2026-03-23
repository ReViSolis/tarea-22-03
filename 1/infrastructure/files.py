from datetime import datetime

class File:
    def __init__(self, filename: str = "ENTRADAS.txt"):
        self.filename = filename

    def log(self, data: dict):
        with open(self.filename, "a", encoding="utf-8") as f:
            linea = (
                f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] "
                f"id={data.get('id')} | "
                f"nombre={data.get('nombre')} | "
                f"gmail={data.get('gmail')} | "
                f"telefono={data.get('telefono')}\n"
            )
            f.write(linea)