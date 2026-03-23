from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from application.use_cases import PedidoUseCases
from infrastructure.db_adapter import MySQLPedidoRepository
from infrastructure.rabbit_adapter import RabbitMQPublisher
from infrastructure.file_adapter import FileLogger
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Servicio de Pedidos")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

use_cases = PedidoUseCases(
    repo   = MySQLPedidoRepository(),
    events = RabbitMQPublisher(),
    logger = FileLogger()
)

class PedidoSchema(BaseModel):
    cliente_id: int
    producto:   str
    cantidad:   int

@app.get("/")
def root():
    return {"Server": "Pedidos", "Status": "Ok", "Puerto": 8001}

@app.post("/pedidos")
def crear(data: PedidoSchema):
    try:
        pedido = use_cases.crear(data.cliente_id, data.producto, data.cantidad)
        return {"status": "ok", "pedido": pedido}
    except Exception as e:
        return {"status": "error", "message": str(e)}

@app.get("/pedidos")
def listar():
    return {"status": "ok", "pedidos": use_cases.listar()}

@app.get("/pedidos/{id}")
def obtener(id: int):
    p = use_cases.obtener(id)
    if not p:
        raise HTTPException(404, "Pedido no encontrado")
    return {"status": "ok", "pedido": p}

# Obtener todos los pedidos de un cliente
@app.get("/pedidos/cliente/{cliente_id}")
def por_cliente(cliente_id: int):
    pedidos = use_cases.listar_por_cliente(cliente_id)
    return {"status": "ok", "pedidos": pedidos}

@app.put("/pedidos/{id}")
def actualizar(id: int, data: PedidoSchema):
    p = use_cases.actualizar(id, data.cliente_id, data.producto, data.cantidad)
    if not p:
        raise HTTPException(404, "Pedido no encontrado")
    return {"status": "ok", "message": f"Pedido {id} actualizado"}

@app.delete("/pedidos/{id}")
def eliminar(id: int):
    if not use_cases.eliminar(id):
        raise HTTPException(404, "Pedido no encontrado")
    return {"status": "ok", "message": f"Pedido {id} eliminado"}