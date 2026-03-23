from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker
from domain.models import Cliente as ClienteDomain
from domain.ports import ClienteRepository
from typing import Optional

engine = create_engine("mysql+pymysql://root:12345@127.0.0.1/rabbit?charset=utf8mb4")
Base   = declarative_base()

class ClienteORM(Base):
    __tablename__ = "clientes"
    id       = Column(Integer, primary_key=True, autoincrement=True)
    nombre   = Column(String(100), nullable=False)
    gmail    = Column(String(150), nullable=False, unique=True)
    telefono = Column(String(20),  nullable=False)

Base.metadata.create_all(engine)
Session = sessionmaker(engine)

class MySQLClienteRepository(ClienteRepository):
    def __init__(self):
        self.session = Session()

    def _to_domain(self, orm: ClienteORM) -> ClienteDomain:
        return ClienteDomain(id=orm.id, nombre=orm.nombre, gmail=orm.gmail, telefono=orm.telefono)

    def save(self, cliente: ClienteDomain) -> ClienteDomain:
        orm = ClienteORM(nombre=cliente.nombre, gmail=cliente.gmail, telefono=cliente.telefono)
        self.session.add(orm)
        self.session.commit()
        self.session.refresh(orm)
        return self._to_domain(orm)

    def find_all(self) -> list[ClienteDomain]:
        return [self._to_domain(c) for c in self.session.query(ClienteORM).all()]

    def find_by_id(self, id: int) -> Optional[ClienteDomain]:
        orm = self.session.query(ClienteORM).filter(ClienteORM.id == id).first()
        return self._to_domain(orm) if orm else None

    def update(self, id: int, data: ClienteDomain) -> Optional[ClienteDomain]:
        orm = self.session.query(ClienteORM).filter(ClienteORM.id == id).first()
        if orm:
            orm.nombre, orm.gmail, orm.telefono = data.nombre, data.gmail, data.telefono
            self.session.commit()
            return self._to_domain(orm)
        return None

    def delete(self, id: int) -> bool:
        orm = self.session.query(ClienteORM).filter(ClienteORM.id == id).first()
        if orm:
            self.session.delete(orm)
            self.session.commit()
            return True
        return False