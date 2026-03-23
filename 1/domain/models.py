from dataclasses import dataclass

@dataclass
class Cliente:
    nombre:   str
    gmail:    str
    telefono: str
    id:       int | None = None