from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from app.database import obtener_sesion
from app.models.producto import Producto
from app.models.categoria import Categoria
from app.schemas.producto import ProductoCrear, ProductoRespuesta
from app.seguridad import obtener_usuario_actual

router = APIRouter(prefix="/productos", tags=["Productos"])

@router.post("/", response_model=ProductoRespuesta, status_code=201)
def crear_producto(
    datos: ProductoCrear,
    usuario_actual: dict = Depends(obtener_usuario_actual),
    db: Session = Depends(obtener_sesion)
):
    categoria = db.query(Categoria).filter(Categoria.id == datos.categoria_id).first()
    if not categoria:
        raise HTTPException(status_code=404, detail="Categoría no encontrada")

    nuevo_producto = Producto(
        categoria_id=datos.categoria_id,
        nombre=datos.nombre,
        qr_codigo_base=datos.qr_codigo_base,
        imagen_url=datos.imagen_url
    )
    db.add(nuevo_producto)
    db.commit()
    db.refresh(nuevo_producto)
    return nuevo_producto

@router.get("/", response_model=List[ProductoRespuesta])
def listar_productos(
    categoria_id: Optional[int] = None,
    db: Session = Depends(obtener_sesion)
):
    consulta = db.query(Producto)
    if categoria_id is not None:
        consulta = consulta.filter(Producto.categoria_id == categoria_id)
    return consulta.all()
