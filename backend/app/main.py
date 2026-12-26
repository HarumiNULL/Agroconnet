from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text 
from sqlalchemy.orm import Session
from app.database import obtener_sesion
from app.routers import usuario, agricultor, categoria, producto, inventario_agricultor, unidad_medida, variante_precio, distribuidor
from app.routers import pedido
app = FastAPI(title="agroconnect")

origenes_permitidos = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origenes_permitidos,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/estado-sistema")
def verificar_conexion(db: Session = Depends(obtener_sesion)):
    db.execute(text("SELECT 1"))
    return {"servidor": "activo", "base_datos": "conectada"}

app.include_router(usuario.router)
app.include_router(agricultor.router)
app.include_router(categoria.router)
app.include_router(producto.router)
app.include_router(inventario_agricultor.router)
app.include_router(unidad_medida.router)
app.include_router(variante_precio.router)
app.include_router(distribuidor.router)
app.include_router(pedido.router)