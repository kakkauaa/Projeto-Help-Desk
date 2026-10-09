from fastapi import APIRouter

router_users = APIRouter(prefix="/users", tags = ["usuarios"])

@router_users.get("/lista")
async def listar_usuarios():
  return {"mensagem":"você acessou a rota de listar usuários"} 