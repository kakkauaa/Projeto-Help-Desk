from fastapi import APIRouter

router_chamados = APIRouter(prefix="/chamados", tags=["chamados"])
@router_chamados.get("/lista")
async def visualizar_chamados():
 
 conexao = conectar()
 cursor = conexao.cursor()

 sql = "SELECT id, tipo_problema, problema, status FROM chamados"

 cursor.execute(sql)

 lista_chamados = cursor.fetchall()
 for chamado in lista_chamados:
    print(f"ID: {chamado[0]}")
    print(f"Tipo: {chamado[1]}")
    print(f"Problema: {chamado[2]}")
    print(f"Status: {chamado[3]}")
    print("-" * 30)

 cursor.close()
 conexao.close()



