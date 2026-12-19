from sqlalchemy import Boolean, Column, Float, Integer, String, Date, DateTime, ForeignKey
from app.database import base 

class Agricultor(base):
    __tablename__= "agricultor"
    id = Column(Integer, primary_key=True, index=True)
    usuario_id = Column(Integer, ForeignKey("usuario.id"), unique=True, nullable=False)
    nombre = Column(String(150), nullable=False)
    municipio = Column(String(100), nullable=False)
    vereda = Column(String(100), nullable=True)
    direccion = Column(String(200), nullable=True)
    coordenadas = Column(String(100), nullable=True)
    hectareas = Column(Float, nullable=True)
    cultivo_principal = Column(String(100), nullable=True)
    acceso_internet = Column(Boolean, default=True)
    nivel_digital = Column(Integer, nullable=True)
    estado_verificacion = Column(String(50), default="pendiente")
