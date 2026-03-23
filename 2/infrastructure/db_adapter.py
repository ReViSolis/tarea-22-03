from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
from sqlalchemy.orm import declarative_base, sessionmaker
from domain.models import Pedido as PedidoDomain
from domain.ports import PedidoRepository
from typing import Optional

engine = create_engine("mysql+pymysql://root:12345@127.0.0.1/rabbit2?charset=utf8mb4")
Base   = declarative_base()

class PedidoORM(Base):
    __tablename__ = "pedidos"
    id         = Column(Integer, primary_key=True, autoincrement=True)
    cliente_id = Column(Integer, nullable=False)  # referencia al servicio de clientes
    producto   = Column(String(150), nullable=False)
    cantidad   = Column(Integer, nullable=False)

Base.metadata.create_all(engine)
Session = sessionmaker(engine)

class MySQLPedidoRepository(PedidoRepository):
    def __init__(self):
        self.session = Session()

    def _to_domain(self, orm: PedidoORM) -> PedidoDomain:
        return PedidoDomain(id=orm.id, cliente_id=orm.cliente_id, producto=orm.producto, cantidad=orm.cantidad)

    def save(self, pedido: PedidoDomain) -> PedidoDomain:
        try:
            orm = PedidoORM(cliente_id=pedido.cliente_id, producto=pedido.producto, cantidad=pedido.cantidad)
            self.session.add(orm)
            self.session.commit()
            self.session.refresh(orm)
            return self._to_domain(orm)
        except Exception as e:
            self.session.rollback()
            raise e

    def find_all(self) -> list[PedidoDomain]:
        return [self._to_domain(p) for p in self.session.query(PedidoORM).all()]

    def find_by_id(self, id: int) -> Optional[PedidoDomain]:
        orm = self.session.query(PedidoORM).filter(PedidoORM.id == id).first()
        return self._to_domain(orm) if orm else None

    def find_by_cliente(self, cliente_id: int) -> list[PedidoDomain]:
        return [self._to_domain(p) for p in self.session.query(PedidoORM).filter(PedidoORM.cliente_id == cliente_id).all()]

    def update(self, id: int, data: PedidoDomain) -> Optional[PedidoDomain]:
        try:
            orm = self.session.query(PedidoORM).filter(PedidoORM.id == id).first()
            if orm:
                orm.cliente_id = data.cliente_id
                orm.producto   = data.producto
                orm.cantidad   = data.cantidad
                self.session.commit()
                return self._to_domain(orm)
            return None
        except Exception as e:
            self.session.rollback()
            raise e

    def delete(self, id: int) -> bool:
        try:
            orm = self.session.query(PedidoORM).filter(PedidoORM.id == id).first()
            if orm:
                self.session.delete(orm)
                self.session.commit()
                return True
            return False
        except Exception as e:
            self.session.rollback()
            raise e