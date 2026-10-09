from fastapi import ApiRouter

router_chamados = ApiRouter(prefix+"/chamados", tags=["chamados"])
@router_chamados.get("/lista")
def listar_usuarios():
    conexao = conectar()
    cursor = conexao.cursor()
    sql = "SELECT nome, email, numero FROM usuarios"
    cursor.execute(sql)
    lista_chamados = cursor.fetchall()
    for chamado in lista_chamados:
         print(f'nome: {chamado[0]}')
         print(f'email:{chamado[1]}')
         print(f'numero:{chamado[2]}')
         print("-" * 30)
    cursor.close()
    conexao.close()
    return lista_chamados