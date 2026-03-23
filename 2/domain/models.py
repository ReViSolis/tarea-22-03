from dataclasses import dataclass

@dataclass
class Pedido:
    cliente_id: int
    producto:   str
    cantidad:   int
    id:         int | None = None