import datetime
from pydantic import BaseModel, ConfigDict

class UsuarioCrear(BaseModel):
    correo: str
    telefono: str
    clave: str
    rol_id: int

class UsuarioRespuesta(BaseModel):
    id: int
    correo: str
    telefono: str
    estado: str
    rol_id: int
    fecha_registro: datetime.date 

    model_config= ConfigDict(from_attributes=True)


class UsuarioLogin(BaseModel):
    correo: str
    clave: str

class TokenRespuesta(BaseModel):
    access_token: str 
    token_type: str
    rol_id: int 