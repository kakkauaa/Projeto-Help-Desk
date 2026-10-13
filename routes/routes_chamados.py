from fastapi import APIRouter

router_chamados = APIRouter(prefix="/chamados", tags=["chamados"])
@router_chamados.get("/lista")
async def visualizar_chamados():
    #mensagem que diz que vce acessou a rota de visualizar chamados
    return {"mensagem":"você acessou a rota de visualizar chamados"}



