from pydantic import BaseModel, ConfigDict

class CategoriaCrear(BaseModel):
    nombre: str 

class CategoriaRespuesta(CategoriaCrear):
    id: int

    model_config = ConfigDict(from_attributes=True)