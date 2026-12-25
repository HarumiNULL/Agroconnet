from sqlalchemy import Column, Integer, Float, Numeric, ForeignKey
from app.database import base

class DetallePedido(base):
    __tablename__ = "detalle_pedido"

    id = Column(Integer, primary_key=True, index=True)
    pedido_id = Column(Integer, ForeignKey("pedido.id"), nullable=True)
    variante_precio_id = Column(Integer, ForeignKey("variante_precio.id"), nullable=True)
    cantidad = Column(Float, nullable=True)
    precio_unitario = Column(Numeric(10, 2), nullable=True)
