from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI(title="Gestión de Proyectos")

# Modelo de datos
class Proyecto(BaseModel):
    id: int
    nombre: str
    empresa: str
    tipo: str
    codigo: str
    categoria: str

# Base de datos en memoria (ejemplo)
proyectos: List[Proyecto] = [
    Proyecto(
        id=25,
        nombre="MANRIQUE TORRES",
        empresa="Constructora Edificios Modernos",
        tipo="Proyecto",
        codigo="build_",
        categoria="Tipo A"
    )
]

# Rutas CRUD
@app.get("/proyectos", response_model=List[Proyecto])
def listar_proyectos():
    return proyectos

@app.get("/proyectos/{proyecto_id}", response_model=Proyecto)
def obtener_proyecto(proyecto_id: int):
    for p in proyectos:
        if p.id == proyecto_id:
            return p
    return {"error": "Proyecto no encontrado"}

@app.post("/proyectos", response_model=Proyecto)
def crear_proyecto(proyecto: Proyecto):
    proyectos.append(proyecto)
    return proyecto

@app.put("/proyectos/{proyecto_id}", response_model=Proyecto)
def actualizar_proyecto(proyecto_id: int, datos: Proyecto):
    for i, p in enumerate(proyectos):
        if p.id == proyecto_id:
            proyectos[i] = datos
            return datos
    return {"error": "Proyecto no encontrado"}

@app.delete("/proyectos/{proyecto_id}")
def eliminar_proyecto(proyecto_id: int):
    for i, p in enumerate(proyectos):
        if p.id == proyecto_id:
            proyectos.pop(i)
            return {"msg": "Proyecto eliminado"}
    return {"error": "Proyecto no encontrado"}
