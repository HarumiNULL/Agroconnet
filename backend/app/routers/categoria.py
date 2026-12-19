from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import obtener_sesion
from app.models.categoria import Categoria
from app.schemas.categoria import CategoriaCrear, CategoriaRespuesta
from app.seguridad import obtener_usuario_actual

router = APIRouter(prefix="/categorias", tags=["Categorias"])

@router.post("/", response_model=CategoriaRespuesta, status_code=201)
def crear_categoria(
    datos: CategoriaCrear,
    usuario_actual: dict = Depends(obtener_usuario_actual),
    db: Session = Depends(obtener_sesion)
): 
    nueva_categoria = Categoria(nombre=datos.nombre)
    db.add(nueva_categoria)
    db.commit()
    db.refresh(nueva_categoria)
    return nueva_categoria

@router.get("/", response_model=List[CategoriaRespuesta])
def lista_categorias(db: Session = Depends(obtener_sesion)):
    return db.query(Categoria).all()