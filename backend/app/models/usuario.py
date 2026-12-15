from sqlalchemy import Column, Integer, String, Date, DateTime, ForeignKey
from app.database import base

class Rol(base):
    __tablename__="rol"
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)

class Usuario(base):
    __tablename__="usuario"
    id = Column(Integer, primary_key=True, index=True)
    correo =Column(String(255), unique=True, nullable=False)
    telefono =Column(String(15), unique=True, nullable=False)
    clave=Column(String(255), nullable=False)
    estado=Column(String(50), default="activo", nullable=False)
    rol_id=Column(Integer, ForeignKey("rol.id"),nullable=False)
    fecha_registro=Column(Date, nullable=False)
    token_confirmacion= Column(String(255), nullable=True)
    timestamp_confirmacion= Column(DateTime, nullable=True)
    token_recuperar=Column(String(255), nullable=True)
    timestamp_recuperar=Column(DateTime, nullable=True)
    ultimo_login=Column(DateTime, nullable=True)