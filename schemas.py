from pydantic import BaseModel


class UsuarioCreate(BaseModel):
    nome: str
    email: str
    numero: str
    senha: str


class ChamadoCreate(BaseModel):
    tipo_problema: int
    problema: str


class UpdateStatus(BaseModel):
    status: str


class UsuarioLogin(BaseModel):
    email: str
    senha: str
