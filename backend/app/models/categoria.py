from sqlalchemy import Column, Integer, String
from app.database import base

class Categoria(base):
    __tablename__="categoria"
    
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(255), nullable=False) 
