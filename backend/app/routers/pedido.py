from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from decimal import Decimal
from app.database import obtener_sesion
from app.models.pedido import Pedido
from app.models.detalle_pedido import DetallePedido
from app.models.distribuidor import Distribuidor
from app.models.variante_precio import VariantePrecio
from app.schemas.pedido import PedidoCrear, PedidoRespuesta
from app.seguridad import obtener_usuario_actual

router = APIRouter(prefix="/pedidos", tags=["Pedidos"])

@router.post("/", response_model=PedidoRespuesta, status_code=201)
def crear_pedido(
    datos: PedidoCrear,
    usuario_actual: dict = Depends(obtener_usuario_actual),
    db: Session = Depends(obtener_sesion)
):
    distribuidor = db.query(Distribuidor).filter(
        Distribuidor.usuario_id == usuario_actual["id"]
    ).first()
    if not distribuidor:
        raise HTTPException(
            status_code=404,
            detail="Debes crear un perfil de distribuidor primero"
        )

    total = Decimal("0.00")
    items_validados = []

    for item in datos.detalles:
        variante = db.query(VariantePrecio).filter(
            VariantePrecio.id == item.variante_precio_id
        ).first()
        if not variante:
            raise HTTPException(
                status_code=404,
                detail=f"Variante de precio con id {item.variante_precio_id} no encontrada"
            )
        subtotal = variante.precio * Decimal(str(item.cantidad))
        total += subtotal
        items_validados.append((item, variante.precio))

    nuevo_pedido = Pedido(
        distribuidor_id=distribuidor.id,
        estado="pendiente",
        precio_total=total
    )
    db.add(nuevo_pedido)
    db.flush()  # Obtiene el id del pedido antes de hacer commit

    detalles_creados = []
    for item, precio_unitario in items_validados:
        detalle = DetallePedido(
            pedido_id=nuevo_pedido.id,
            variante_precio_id=item.variante_precio_id,
            cantidad=item.cantidad,
            precio_unitario=precio_unitario
        )
        db.add(detalle)
        detalles_creados.append(detalle)

    db.commit()
    db.refresh(nuevo_pedido)
    for d in detalles_creados:
        db.refresh(d)

    return {
        "id": nuevo_pedido.id,
        "distribuidor_id": nuevo_pedido.distribuidor_id,
        "estado": nuevo_pedido.estado,
        "precio_total": nuevo_pedido.precio_total,
        "fecha_pedido": nuevo_pedido.fecha_pedido,
        "detalles": detalles_creados
    }

@router.get("/mis-pedidos", response_model=List[PedidoRespuesta])
def listar_mis_pedidos(
    usuario_actual: dict = Depends(obtener_usuario_actual),
    db: Session = Depends(obtener_sesion)
):
    distribuidor = db.query(Distribuidor).filter(
        Distribuidor.usuario_id == usuario_actual["id"]
    ).first()
    if not distribuidor:
        raise HTTPException(
            status_code=404,
            detail="Debes crear un perfil de distribuidor primero"
        )

    pedidos = db.query(Pedido).filter(
        Pedido.distribuidor_id == distribuidor.id
    ).all()

    resultado = []
    for p in pedidos:
        detalles = db.query(DetallePedido).filter(
            DetallePedido.pedido_id == p.id
        ).all()
        resultado.append({
            "id": p.id,
            "distribuidor_id": p.distribuidor_id,
            "estado": p.estado,
            "precio_total": p.precio_total,
            "fecha_pedido": p.fecha_pedido,
            "detalles": detalles
        })
    return resultado
