import bcrypt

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