import mysql.connector
def conectar():
 conexxao = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "Fao65769***",
    database = "helpdesk"
 )
 return conexxao

from fastapi import FastAPI
app = FastAPI()
@app.get("/usuarios")
def listar_usuarios():
    conexao = conectar()
    cursor = conexao.cursor()
    sql = "SELECT nome, email, numero FROM usuarios"
    cursor.execute(sql)
    aaa = cursor.fetchall()
    for chamado in aaa:
         print(f'nome: {chamado[0]}')
         print(f'email:{chamado[1]}')
         print(f'numero:{chamado[2]}')
         print("-" * 30)
    cursor.close()
    conexao.close()
    return aaa
    
