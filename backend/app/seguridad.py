import bcrypt
import os
import datetime 
import jwt
from dotenv import load_dotenv
from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

esquema_seguridad = HTTPBearer()
load_dotenv()
SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITMO = "HS256"

def encriptar_clave(clave_plana: str) -> str:
    clave_bytes = clave_plana.encode("utf-8")
    sal = bcrypt.gensalt()
    clave_encriptada = bcrypt.hashpw(clave_bytes, sal)
    return clave_encriptada.decode("utf-8")

def verificar_clave(clave_plana: str, clave_encriptada: str) -> bool:
    return bcrypt.checkpw(
        clave_plana.encode("utf-8"),
        clave_encriptada.encode("utf-8")
    )

def crear_token_acceso(datos: dict) -> str:
    datos_a_codificar = datos.copy()
    expiracion = datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=8)
    datos_a_codificar.update({"exp": expiracion})
    return jwt.encode(datos_a_codificar, SECRET_KEY, algorithm=ALGORITMO)

def obtener_usuario_actual(
    credenciales: HTTPAuthorizationCredentials = Depends(esquema_seguridad)
) -> dict:
    token = credenciales.credentials
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITMO])
        usuario_id = payload.get("sub")
        rol_id = payload.get("rol_id")
        if usuario_id is None:
            raise HTTPException(status_code=401, detail="Token inválido")
        return {"id": int(usuario_id), "rol_id": rol_id}
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="El token ha expirado")
    except jwt.PyJWTError:
        raise HTTPException(status_code=401, detail="Token inválido o manipulado")
