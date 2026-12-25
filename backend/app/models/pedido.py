from sqlalchemy import Column, Integer, String, Numeric, DateTime, ForeignKey, func
from app.database import base

class Pedido(base):
    __tablename__ = "pedido"

    id = Column(Integer, primary_key=True, index=True)
    distribuidor_id = Column(Integer, ForeignKey("distribuidor.id"), nullable=True)
    estado = Column(String(255), nullable=True)
    precio_total = Column(Numeric(10, 2), nullable=True)
    fecha_pedido = Column(DateTime, server_default=func.now(), nullable=True)
