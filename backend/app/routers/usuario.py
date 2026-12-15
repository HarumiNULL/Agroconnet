from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import obtener_sesion
from app.models.usuario import Usuario
from app.schemas.usuario import UsuarioCrear, UsuarioRespuesta
import datetime
from app.seguridad import encriptar_clave

router = APIRouter(prefix="/usuarios", tags=["Usuarios"])

@router.post("/registro", response_model=UsuarioRespuesta, status_code=201)

def registrar_usuario(datos: UsuarioCrear, db: Session = Depends(obtener_sesion)):
    existe = db.query(Usuario).filter(Usuario.correo == datos.correo).first()
    if existe: 
        raise HTTPException(status_code=400, detail="El correo ya está registrado")
    
    nuevo_usuario = Usuario(
        correo = datos.correo, 
        telefono = datos.telefono,
        clave = encriptar_clave(datos.clave),
        rol_id = datos.rol_id,
        fecha_registro= datetime.date.today())
    
    db.add(nuevo_usuario)
    db.commit()
    db.refresh(nuevo_usuario)
    return nuevo_usuario # type: ignore