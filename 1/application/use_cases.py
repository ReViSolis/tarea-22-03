from domain.models import Cliente
from domain.ports import ClienteRepository, EventPublisher
from typing import Optional

class ClienteUseCases:
    def __init__(self, repo: ClienteRepository, events: EventPublisher):
        self.repo   = repo
        self.events = events

    def crear(self, nombre: str, gmail: str, telefono: str) -> Cliente:
        cliente = Cliente(nombre=nombre, gmail=gmail, telefono=telefono)
        creado  = self.repo.save(cliente)
        self.events.publish(f"CREAR | id={creado.id} | nombre={creado.nombre} | gmail={creado.gmail}")
        return creado

    def listar(self) -> list[Cliente]:
        return self.repo.find_all()

    def obtener(self, id: int) -> Optional[Cliente]:
        return self.repo.find_by_id(id)

    def actualizar(self, id: int, nombre: str, gmail: str, telefono: str) -> Optional[Cliente]:
        data = Cliente(nombre=nombre, gmail=gmail, telefono=telefono)
        actualizado = self.repo.update(id, data)
        if actualizado:
            self.events.publish(f"MODIFICAR | id={id} | nombre={nombre} | gmail={gmail}")
        return actualizado

    def eliminar(self, id: int) -> bool:
        eliminado = self.repo.delete(id)
        if eliminado:
            self.events.publish(f"ELIMINAR | id={id}")
        return eliminado