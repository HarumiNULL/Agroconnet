from sqlalchemy import Column, Integer, String, Numeric, ForeignKey
from app.database import base

class Distribuidor(base):
    __tablename__ = "distribuidor"

    id = Column(Integer, primary_key=True, index=True)
    usuario_id = Column(Integer, ForeignKey("usuario.id"), nullable=True)
    nombre = Column(String(255), nullable=True)
    tipo = Column(String(255), nullable=True)
    municipio = Column(String(255), nullable=True)
    direccion = Column(String(255), nullable=True)
    coordenadas = Column(String(255), nullable=True)
    presupuesto_semanal = Column(Numeric(10, 2), nullable=True)
    canal_compra_actual = Column(String(255), nullable=True)
