from abc import ABC, abstractmethod
from typing import Optional
from domain.models import Cliente

# Puerto de salida → repositorio de datos
class ClienteRepository(ABC):
    @abstractmethod
    def save(self, cliente: Cliente) -> Cliente: ...

    @abstractmethod
    def find_all(self) -> list[Cliente]: ...

    @abstractmethod
    def find_by_id(self, id: int) -> Optional[Cliente]: ...

    @abstractmethod
    def update(self, id: int, data: Cliente) -> Optional[Cliente]: ...

    @abstractmethod
    def delete(self, id: int) -> bool: ...

# Puerto de salida → mensajería
class EventPublisher(ABC):
    @abstractmethod
    def publish(self, message: str) -> bool: ...