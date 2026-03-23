from abc import ABC, abstractmethod
from typing import Optional
from domain.models import Pedido

class PedidoRepository(ABC):
    @abstractmethod
    def save(self, pedido: Pedido) -> Pedido: ...

    @abstractmethod
    def find_all(self) -> list[Pedido]: ...

    @abstractmethod
    def find_by_id(self, id: int) -> Optional[Pedido]: ...

    @abstractmethod
    def find_by_cliente(self, cliente_id: int) -> list[Pedido]: ...

    @abstractmethod
    def update(self, id: int, data: Pedido) -> Optional[Pedido]: ...

    @abstractmethod
    def delete(self, id: int) -> bool: ...

class EventPublisher(ABC):
    @abstractmethod
    def publish(self, message: str) -> bool: ...

class PedidoLogger(ABC):
    @abstractmethod
    def log(self, data: dict): ...