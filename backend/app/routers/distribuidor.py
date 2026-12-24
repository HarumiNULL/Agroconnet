from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import obtener_sesion
from app.models.distribuidor import Distribuidor
from app.schemas.distribuidor import DistribuidorCrear, DistribuidorRespuesta
from app.seguridad import obtener_usuario_actual

router = APIRouter(prefix="/distribuidores", tags=["Distribuidores"])

@router.post("/", response_model=DistribuidorRespuesta, status_code=201)
def crear_perfil_distribuidor(
    datos: DistribuidorCrear,
    usuario_actual: dict = Depends(obtener_usuario_actual),
    db: Session = Depends(obtener_sesion)
):
    existente = db.query(Distribuidor).filter(
        Distribuidor.usuario_id == usuario_actual["id"]
    ).first()
    if existente:
        raise HTTPException(status_code=400, detail="Este usuario ya tiene un perfil de distribuidor")

    nuevo_distribuidor = Distribuidor(
        usuario_id=usuario_actual["id"],
        nombre=datos.nombre,
        tipo=datos.tipo,
        municipio=datos.municipio,
        direccion=datos.direccion,
        coordenadas=datos.coordenadas,
        presupuesto_semanal=datos.presupuesto_semanal,
        canal_compra_actual=datos.canal_compra_actual
    )
    db.add(nuevo_distribuidor)
    db.commit()
    db.refresh(nuevo_distribuidor)
    return nuevo_distribuidor

@router.get("/mi-perfil", response_model=DistribuidorRespuesta)
def obtener_mi_perfil(
    usuario_actual: dict = Depends(obtener_usuario_actual),
    db: Session = Depends(obtener_sesion)
):
    distribuidor = db.query(Distribuidor).filter(
        Distribuidor.usuario_id == usuario_actual["id"]
    ).first()
    if not distribuidor:
        raise HTTPException(status_code=404, detail="Perfil de distribuidor no encontrado")
    return distribuidor
