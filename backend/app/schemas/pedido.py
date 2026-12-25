from pydantic import BaseModel, ConfigDict, Field
from typing import List, Optional
from decimal import Decimal
from datetime import datetime

class DetallePedidoCrear(BaseModel):
    variante_precio_id: int
    cantidad: float = Field(gt=0)

class PedidoCrear(BaseModel):
    detalles: List[DetallePedidoCrear] = Field(min_length=1)

class DetallePedidoRespuesta(BaseModel):
    id: int
    pedido_id: Optional[int] = None
    variante_precio_id: Optional[int] = None
    cantidad: Optional[float] = None
    precio_unitario: Optional[Decimal] = None

    model_config = ConfigDict(from_attributes=True)

class PedidoRespuesta(BaseModel):
    id: int
    distribuidor_id: Optional[int] = None
    estado: Optional[str] = None
    precio_total: Optional[Decimal] = None
    fecha_pedido: Optional[datetime] = None
    detalles: List[DetallePedidoRespuesta] = []

    model_config = ConfigDict(from_attributes=True)
