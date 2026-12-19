from sqlalchemy import Column, Integer, String, ForeignKey
from app.database import base

class Producto(base):
    __tablename__="producto"

    id = Column(Integer, primary_key=True, index=True)
    categoria_id = Column(Integer, ForeignKey("categoria.id"), nullable=False)
    nombre = Column(String(255), nullable=False)
    qr_codigo_base = Column(String(255), nullable=True)
    imagen_url = Column(String(500), nullable=True)
