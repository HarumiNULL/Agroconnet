from pydantic import BaseModel, ConfigDict
from typing import Optional

class ProductoCrear(BaseModel):
    categoria_id: int
    nombre: str
    qr_codigo_base: Optional[str] = None
    imagen_url: Optional[str] = None

class ProductoRespuesta(ProductoCrear):
    id: int

    model_config = ConfigDict(from_attributes=True)