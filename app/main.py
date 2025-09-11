from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

app = FastAPI(title="API Cerrajería", version="1.0")

# --- MODELO Pydantic ---
class Trabajo(BaseModel):
    id: int
    tipo: str
    direccion: str
    fecha: datetime
    estado: str = "pendiente"

# --- BASE DE DATOS EN MEMORIA ---
db: List[Trabajo] = []
contador = 1

# --- ENDPOINTS ---
@app.post("/trabajos/", status_code=201, response_model=Trabajo)
def crear_trabajo(trabajo: Trabajo):
    global contador
    trabajo.id = contador
    contador += 1
    db.append(trabajo)
    return trabajo

@app.get("/trabajos/{trabajo_id}", response_model=Trabajo)
def obtener_trabajo(trabajo_id: int):
    for t in db:
        if t.id == trabajo_id:
            return t
    raise HTTPException(status_code=404, detail="Trabajo no encontrado")

@app.put("/trabajos/{trabajo_id}/cancelar", response_model=Trabajo)
def cancelar_trabajo(trabajo_id: int):
    for t in db:
        if t.id == trabajo_id:
            t.estado = "cancelado"
            return t
    raise HTTPException(status_code=404, detail="Trabajo no encontrado")
