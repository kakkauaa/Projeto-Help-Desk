from pydantic import BaseModel

class UsuarioCreate(BaseModel):
    nome:str
    email:str
    numero: str


class ChamadoCreate(BaseModel):
   tipo_problema : int
   problema : str

class UpdateStatus(BaseModel):
    status : str
   