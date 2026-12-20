from pydantic import BaseModel, ConfigDict

class UnidadMedidaRespuesta(BaseModel):
    id:int
    nombre:str
    factor_conversion_kg: float

    model_config = ConfigDict(from_attributes=True)