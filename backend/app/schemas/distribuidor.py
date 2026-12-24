from pydantic import BaseModel, ConfigDict, Field
from typing import Optional
from decimal import Decimal

class DistribuidorCrear(BaseModel):
    nombre: Optional[str] = None
    tipo: Optional[str] = None
    municipio: Optional[str] = None
    direccion: Optional[str] = None
    coordenadas: Optional[str] = None
    presupuesto_semanal: Optional[Decimal] = Field(default=None, ge=0, max_digits=10, decimal_places=2)
    canal_compra_actual: Optional[str] = None

class DistribuidorRespuesta(DistribuidorCrear):
    id: int
    usuario_id: Optional[int] = None

    model_config = ConfigDict(from_attributes=True)
