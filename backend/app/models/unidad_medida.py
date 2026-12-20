from sqlalchemy import Column, Integer, String, Float
from app.database import base

class UnidadMedida(base): 
    __tablename__="unidades_medida"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(55), nullable=False)
    factor_conversion_kg = Column(Float, nullable=False)