from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import date

class InventarioCrear(BaseModel):
    producto_id: int 
    cantidad: float
    unidad_medida_id: int
    fecha_cosecha: Optional[date] = None

class InventarioRespuesta(BaseModel):
    id: int
    agricultor_id: int
    producto_id: int
    stock_inicial_kg: float
    stock_actual_kg: float
    fecha_cosecha: Optional[date] = None
    estado:str

    model_config = ConfigDict(from_attributes=True)