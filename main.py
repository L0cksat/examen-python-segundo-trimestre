from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session
from auth import router as auth_router
from deps import get_current_user

from db import get_db
from models import Incidencia

app = FastAPI(
    title="FastApi + Swagger + JWT (básico) - Prueba Segundo Trimestre",
    description="Login -> token -> enpoint protegido para la parte practica de la prueba",
    version="1.0.0"
)

class IncidenciaCreate(BaseModel):
    titulo: str = Field(min_length=1, max_length=150)
    descripcion: str = Field(min_length=1)
    prioridad: str = Field(min_length=1, max_length=20)
    estado: str = Field(min_length=1, max_length=20)

class IncidenciaResponse(IncidenciaCreate):
    id: int
    class Config:
        from_attributes = True

app.include_router(auth_router)

@app.get("/")
def root():
    return {"ok": True, "mensaje": "API con MySQL lista. Por favor Ve a /docs"}

@app.get("/privado")
def privado(usuario: str = Depends(get_current_user)):
    return {"mensaje": f"Hola {usuario}, estás autenticado"}

@app.get("/nombre")
def nombre(usuario: str = Depends(get_current_user)):
    return {"usuario": usuario}

@app.get("/incidencias", response_model=list[IncidenciaResponse])
def listar_incidencias(db: Session = Depends(get_db)):
    return db.query(Incidencia).all()

@app.post("/incidencias", response_model=IncidenciaResponse, status_code=201)
def crear_incidencia(incidencia: IncidenciaCreate, db: Session = Depends(get_db), usuario: str = Depends(get_current_user)):
    nuevo = Incidencia(titulo=incidencia.titulo, descripcion=incidencia.descripcion, prioridad=incidencia.prioridad, estado=incidencia.estado)
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo