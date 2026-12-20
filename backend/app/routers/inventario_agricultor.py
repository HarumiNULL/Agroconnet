from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import obtener_sesion
from app.models.inventario_agricultor import InventarioAgricultor
from app.models.agricultor import Agricultor
from app.models.producto import Producto
from app.models.unidad_medida import UnidadMedida
from app.schemas.inventario_agricultor import InventarioCrear, InventarioRespuesta
from app.seguridad import obtener_usuario_actual

router = APIRouter(prefix="/inventario", tags=["Inventario"])

@router.post("/", response_model=InventarioRespuesta, status_code=201)
def registrar_inventario(
    datos: InventarioCrear,
    usuario_actual: dict = Depends(obtener_usuario_actual),
    db: Session = Depends(obtener_sesion)
):
    agricultor = db.query(Agricultor).filter(Agricultor.usuario_id == usuario_actual["id"]).first()
    if not agricultor:
        raise HTTPException(status_code=404, detail="Debes crear un perfil de agricultor primero")

    producto = db.query(Producto).filter(Producto.id == datos.producto_id).first()
    if not producto:
        raise HTTPException(status_code=404, detail="Producto no encontrado")

    unidad = db.query(UnidadMedida).filter(UnidadMedida.id == datos.unidad_medida_id).first()
    if not unidad:
        raise HTTPException(status_code=404, detail="Unidad de medida no encontrada")
    
    stock_en_kg = datos.cantidad * unidad.factor_conversion_kg

    nuevo_registro = InventarioAgricultor(
        agricultor_id=agricultor.id,
        producto_id=datos.producto_id,
        stock_inicial_kg=stock_en_kg,
        stock_actual_kg=stock_en_kg,
        fecha_cosecha=datos.fecha_cosecha,
        estado="disponible"
    )
    db.add(nuevo_registro)
    db.commit()
    db.refresh(nuevo_registro)
    return nuevo_registro

@router.get("/mi-inventario", response_model=List[InventarioRespuesta])
def ver_mi_inventario(
    usuario_actual: dict = Depends(obtener_usuario_actual),
    db: Session = Depends(obtener_sesion)
):
    agricultor = db.query(Agricultor).filter(Agricultor.usuario_id == usuario_actual["id"]).first()
    if not agricultor:
        raise HTTPException(status_code=404, detail="Perfil de agricultor no encontrado")

    return db.query(InventarioAgricultor).filter(
        InventarioAgricultor.agricultor_id == agricultor.id
    ).all()
