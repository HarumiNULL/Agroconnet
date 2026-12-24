from pydantic import BaseModel, ConfigDict, Field
from decimal import Decimal

class VariantePrecioCrear(BaseModel):
    inventario_id: int
    unidad_medida_id: int
    precio: Decimal = Field(gt=0, max_digits=10, decimal_places=2)

class VariantePrecioRespuesta(BaseModel):
    id: int
    inventario_id: int
    unidad_medida_id: int
    precio: Decimal

    model_config = ConfigDict(from_attributes=True)