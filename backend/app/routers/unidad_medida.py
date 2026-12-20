from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.database import obtener_sesion
from app.models.unidad_medida import UnidadMedida
from app.schemas.unidad_medida import UnidadMedidaRespuesta

router = APIRouter(prefix="/unidades-medida", tags=["Unidades de Medida"])

@router.get("/", response_model=List[UnidadMedidaRespuesta])
def listar_unidades_medida(db: Session = Depends(obtener_sesion)):
    return db.query(UnidadMedida).all()