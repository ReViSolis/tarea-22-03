from datetime import datetime
from domain.ports import PedidoLogger

class FileLogger(PedidoLogger):
    def __init__(self, filename: str = "ENTRADAS.txt"):
        self.filename = filename

    def log(self, data: dict):
        with open(self.filename, "a", encoding="utf-8") as f:
            linea = (
                f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] "
                f"id={data.get('id')} | "
                f"cliente_id={data.get('cliente_id')} | "
                f"producto={data.get('producto')} | "
                f"cantidad={data.get('cantidad')}\n"
            )
            f.write(linea)