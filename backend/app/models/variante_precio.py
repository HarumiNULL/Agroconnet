from sqlalchemy import Column, Integer, Numeric, ForeignKey
from app.database import base

class VariantePrecio(base):
    __tablename__="variante_precio"

    id = Column(Integer, primary_key=True, index=True)
    inventario_id = Column(Integer, ForeignKey("inventario_agricultor.id"), nullable=True)
    unidad_medida_id = Column(Integer, ForeignKey("unidades_medida.id"), nullable=True)
    precio = Column(Numeric(10,2), nullable=False)