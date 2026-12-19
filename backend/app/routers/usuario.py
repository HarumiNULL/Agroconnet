from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import obtener_sesion 
from app.models.usuario import Usuario
from app.schemas.usuario import UsuarioCrear, UsuarioRespuesta, UsuarioLogin, TokenRespuesta
import datetime
from app.seguridad import crear_token_acceso, encriptar_clave, verificar_clave, obtener_usuario_actual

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

@router.post("/login", response_model=TokenRespuesta)
def iniciar_sesion(datos: UsuarioLogin, db: Session = Depends(obtener_sesion)):
    usuario = db.query(Usuario).filter(Usuario.correo == datos.correo).first()
    if not usuario or not verificar_clave(datos.clave, usuario.clave):
        raise HTTPException(status_code=401, detail="Correo o contraseña incorrectos")
    if usuario.estado != "activo":
        raise HTTPException(status_code=403, datail="La cuenta no está activa")
    
    usuario.ultimo_login = datetime.datetime.now()
    db.commit()

    token = crear_token_acceso({"sub": str(usuario.id), "rol_id": usuario.rol_id})
    return{
        "access_token": token,
        "token_type": "bearer",
        "rol_id" : usuario.rol_id
    }

@router.get("/yo", response_model=UsuarioRespuesta)
def ver_mi_perfil (
    usuario_actual: dict = Depends(obtener_usuario_actual),
    db: Session = Depends(obtener_sesion)
):
    usuario = db.query(Usuario).filter(Usuario.id == usuario_actual["id"]).first()
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no conectado")
    return usuario