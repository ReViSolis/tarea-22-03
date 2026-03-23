from domain.models import Pedido
from domain.ports import PedidoRepository, EventPublisher, PedidoLogger
from typing import Optional

class PedidoUseCases:
    def __init__(self, repo: PedidoRepository, events: EventPublisher, logger: PedidoLogger):
        self.repo   = repo
        self.events = events
        self.logger = logger

    def crear(self, cliente_id: int, producto: str, cantidad: int) -> Pedido:
        pedido  = Pedido(cliente_id=cliente_id, producto=producto, cantidad=cantidad)
        creado  = self.repo.save(pedido)
        self.events.publish(f"CREAR_PEDIDO | id={creado.id} | cliente_id={creado.cliente_id} | producto={creado.producto} | cantidad={creado.cantidad}")
        self.logger.log(creado.__dict__)
        return creado

    def listar(self) -> list[Pedido]:
        return self.repo.find_all()

    def obtener(self, id: int) -> Optional[Pedido]:
        return self.repo.find_by_id(id)

    def listar_por_cliente(self, cliente_id: int) -> list[Pedido]:
        return self.repo.find_by_cliente(cliente_id)

    def actualizar(self, id: int, cliente_id: int, producto: str, cantidad: int) -> Optional[Pedido]:
        data        = Pedido(cliente_id=cliente_id, producto=producto, cantidad=cantidad)
        actualizado = self.repo.update(id, data)
        if actualizado:
            self.events.publish(f"MODIFICAR_PEDIDO | id={id} | cliente_id={cliente_id} | producto={producto}")
        return actualizado

    def eliminar(self, id: int) -> bool:
        eliminado = self.repo.delete(id)
        if eliminado:
            self.events.publish(f"ELIMINAR_PEDIDO | id={id}")
        return eliminado