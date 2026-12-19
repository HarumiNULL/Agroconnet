from pydantic import BaseModel, ConfigDict
from typing import Optional

class AgricultorCrear(BaseModel):
    nombre: str
    municipio: str
    vereda: Optional[str] = None 
    direccion: Optional[str] = None
    coordenadas: Optional[str] = None
    hectareas: Optional[float] = None 
    cultivo_principal: Optional[str] = None
    acceso_internet: Optional[bool] = True
    nivel_digital: Optional[int] = None

class AgricultorRespuesta(AgricultorCrear):
    id: int
    usuario_id: int
    estado_verificacion: str

    model_config = ConfigDict(from_attributes=True)