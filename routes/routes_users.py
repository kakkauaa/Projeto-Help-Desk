from fastapi import APIRouter

router_users = APIRouter(prefix="/users", tags = ["usuarios"])

@router_users.get("/lista")
async def listar_usuarios():
  return {"mensagem":"você acessou a rota de listar usuários"}
 
@router_users.post("/cadastro")
async def cadastrar_usuario():\
 return {"mensagem":"você acessou a rota de cadastrar usuários"}

@router_users.get("/buscar")
async def buscar_usuario():
  return {"mensagem":"você acessou a rota de buscar usuários"}

@router_users.put("/editar")
async def editar_usuario():
  return{"mensagem":"você acessou a rota de editar usuários"}

