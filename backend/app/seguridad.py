import bcrypt
import os
import datetime 
import jwt
from dotenv import load_dotenv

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

