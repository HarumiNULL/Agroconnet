from sqlalchemy import Column, Integer, Float, String, Date,ForeignKey
from app.database import base

class InventarioAgricultor(base):
    __tablename__= "inventario_agricultor"
    id = Column(Integer, primary_key=True, index=True)
    agricultor_id = Column(Integer, ForeignKey("agricultor.id"), nullable=False)
    producto_id = Column(Integer, ForeignKey("producto.id"), nullable=False)
    stock_inicial_kg = Column(Float, nullable=False)
    stock_actual_kg = Column(Float, nullable=False)
    fecha_cosecha = Column(Date, nullable=True)
    estado = Column(String(255), default="disponible")