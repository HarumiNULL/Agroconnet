from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import obtener_sesion
from app.models.agricultor import Agricultor
from app.schemas.agricultor import AgricultorCrear, AgricultorRespuesta
from app.seguridad import obtener_usuario_actual

router = APIRouter(prefix="/agricultores", tags=["Agricultores"])

@router.post("/", response_model=AgricultorRespuesta, status_code=201)
def crear_perfil_agricultor(
    datos: AgricultorCrear,
    usuario_actual: dict = Depends(obtener_usuario_actual),
    db: Session = Depends(obtener_sesion)
):
    existente = db.query(Agricultor).filter(Agricultor.usuario_id == usuario_actual["id"]).first()
    if existente:
        raise HTTPException(status_code=400, detail="Este usuario ya tiene un perfil de agricultor")
    nuevo_agricultor = Agricultor(
        usuario_id=usuario_actual["id"],
        nombre=datos.nombre,
        municipio=datos.municipio,
        vereda=datos.vereda,
        direccion=datos.direccion,
        coordenadas=datos.coordenadas,
        hectareas=datos.hectareas,
        cultivo_principal=datos.cultivo_principal,
        acceso_internet=datos.acceso_internet,
        nivel_digital=datos.nivel_digital
    )
    db.add(nuevo_agricultor)
    db.commit()
    db.refresh(nuevo_agricultor)
    return nuevo_agricultor

@router.get("/mi-perfil", response_model=AgricultorRespuesta)
def ver_mi_perfil_agricultor(
    usuario_actual: dict = Depends(obtener_usuario_actual),
    db: Session = Depends(obtener_sesion)
):
    agricultor = db.query(Agricultor).filter(Agricultor.usuario_id == usuario_actual["id"]).first()
    if not agricultor:
        raise HTTPException(status_code=404, detail="Perfil de agricultor no encontrado")
    return agricultor