from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import obtener_sesion
from app.models.variante_precio import VariantePrecio
from app.models.inventario_agricultor import InventarioAgricultor
from app.models.unidad_medida import UnidadMedida
from app.models.agricultor import Agricultor
from app.schemas.variante_precio import VariantePrecioCrear, VariantePrecioRespuesta
from app.seguridad import obtener_usuario_actual

router = APIRouter(prefix="/variantes-precio", tags=["Variantes de Precio"])

@router.post("/", response_model=VariantePrecioRespuesta, status_code=201)
def crear_variante_precio(
    datos: VariantePrecioCrear,
    usuario_actual: dict = Depends(obtener_usuario_actual),
    db: Session = Depends(obtener_sesion)
):
    agricultor = db.query(Agricultor).filter(Agricultor.usuario_id == usuario_actual["id"]).first()
    if not agricultor:
        raise HTTPException(status_code=404, detail="Debes crear un perfil de agricultor primero")

    inventario = db.query(InventarioAgricultor).filter(
        InventarioAgricultor.id == datos.inventario_id,
        InventarioAgricultor.agricultor_id == agricultor.id
    ).first()
    if not inventario:
        raise HTTPException(status_code=404, detail="Inventario no encontrado o no pertenece a este agricultor")

    unidad = db.query(UnidadMedida).filter(UnidadMedida.id == datos.unidad_medida_id).first()
    if not unidad:
        raise HTTPException(status_code=404, detail="Unidad de medida no encontrada")

    nueva_variante = VariantePrecio(
        inventario_id=datos.inventario_id,
        unidad_medida_id=datos.unidad_medida_id,
        precio=datos.precio
    )
    db.add(nueva_variante)
    db.commit()
    db.refresh(nueva_variante)
    return nueva_variante

@router.get("/inventario/{inventario_id}", response_model=List[VariantePrecioRespuesta])
def listar_variantes_por_inventario(
    inventario_id: int,
    db: Session = Depends(obtener_sesion)
):
    return db.query(VariantePrecio).filter(VariantePrecio.inventario_id == inventario_id).all()

