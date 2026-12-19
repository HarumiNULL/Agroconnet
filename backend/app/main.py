from fastapi import FastAPI, Depends
from sqlalchemy import text 
from sqlalchemy.orm import Session
from app.database import obtener_sesion
from app.routers import usuario, agricultor, categoria, producto

app = FastAPI(title="agroconnect")

@app.get("/estado-sistema")
def verificar_conexion(db: Session = Depends(obtener_sesion)):
    db.execute(text("SELECT 1"))
    return {"servidor": "activo", "base_datos": "conectada"}

app.include_router(usuario.router)
app.include_router(agricultor.router)
app.include_router(categoria.router)
app.include_router(producto.router)