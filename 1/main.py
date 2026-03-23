from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from application.use_cases import ClienteUseCases
from infrastructure.db_adapter import MySQLClienteRepository
from infrastructure.rabbit_adapter import RabbitMQPublisher
from infrastructure.files import File
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
file_logger = File()
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

# Inyección de dependencias
use_cases = ClienteUseCases(
    repo=MySQLClienteRepository(),
    events=RabbitMQPublisher()
)

class ClienteSchema(BaseModel):
    nombre: str
    gmail: str
    telefono: str

@app.get('/')
def root():
    return {'Server': 'Running', 'Status': 'Ok'}

@app.post("/clientes")
def crear(data: ClienteSchema):
    try:
        cliente = use_cases.crear(data.nombre, data.gmail, data.telefono)
        file_logger.log(cliente.__dict__)  # 3. guardar en archivo
        return {"status": "ok", "cliente": cliente}
    except Exception as e:
        return {"status": "error", "message": str(e)}


@app.get("/clientes")
def listar():
    return {"status": "ok", "clientes": use_cases.listar()}

@app.get("/clientes/{id}")
def obtener(id: int):
    c = use_cases.obtener(id)
    if not c: raise HTTPException(404, "Cliente no encontrado")
    return {"status": "ok", "cliente": c}

@app.put("/clientes/{id}")
def actualizar(id: int, data: ClienteSchema):
    c = use_cases.actualizar(id, data.nombre, data.gmail, data.telefono)
    if not c: raise HTTPException(404, "Cliente no encontrado")
    return {"status": "ok", "message": f"Cliente {id} actualizado"}

@app.delete("/clientes/{id}")
def eliminar(id: int):
    if not use_cases.eliminar(id):
        raise HTTPException(404, "Cliente no encontrado")
    return {"status": "ok", "message": f"Cliente {id} eliminado"}