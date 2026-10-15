from fastapi import APIRouter
from schemas import UsuarioCreate
from banco import conectar
from mysql.connector import Error
from fastapi import APIRouter, HTTPException
from security import password_hash
router_users = APIRouter(prefix="/users", tags = ["usuarios"])

@router_users.get("/lista")
def listar_usuarios():
 conexao = None
 cursor = None

 try:
  conexao = conectar()
  cursor = conexao.cursor(dictionary=True)
  sql = "SELECT * FROM usuarios"
  cursor.execute(sql)
  usuarios = cursor.fetchall()
  return{"Usuarios": usuarios}
  
 except Error as erro:
    print(f"Erro ao listar usuários: {erro}")
    raise HTTPException(
        status_code=500,
        detail="Não foi possível listar os usuários."
    )
 finally:
  if cursor is not None:
   cursor.close()

  if conexao is not None:
   conexao.close()


@router_users.post("/cadastro/")
def cadastrar_usuario(usuario : UsuarioCreate):
 conexao = None
 cursor = None 
 try:
  conexao = conectar()
  cursor = conexao.cursor(dictionary=True)
  senha_hash_gerado = password_hash.hash(usuario.senha)
  sql = """ INSERT INTO usuarios (nome, email, numero, hash_senhas)
  VALUES (%s, %s, %s, %s)
"""
  valores = (usuario.nome, usuario.email, usuario.numero, senha_hash_gerado)
  cursor.execute(sql,valores)
  conexao.commit()
  return{"Usuario cadastrado com sucesso!": usuario}

 except Error as erro:
  if conexao is not None:  
   conexao.rollback()
   print(f"Não foi possível cadastrar o usuário{erro}")

  raise HTTPException(
    status_code = 500,
    detail = "Não foi possível cadastrar o usuário"
   
  )


 finally:
  if cursor is not None:
   cursor.close()
  if conexao is not None:
   conexao.close()


@router_users.get("/buscar/{usuario_id}")
def buscar_usuario(usuario_id:int):
  conexao = None
  cursor = None
  
  try:
   conexao = conectar()
   cursor = conexao.cursor(dictionary=True)
   sql = "select * from usuarios where usuarios_id = %s"
   valores = (usuario_id,)
   cursor.execute(sql, valores)
   usuario_buscado = cursor.fetchone()
   return {"Usuários": usuario_buscado}
  except Error as erro:
   print(f"Não foi possível buscar o usuário{erro}")
   if usuario_buscado is None:
    raise HTTPException(
           status_code = 404,
           detail = f"Usuário não encontrado"
          
         )
   raise HTTPException(
       status_code = 500,
       detail = f"Não foi possível buscar o usuário{erro}"
      
     )
  finally:
   if cursor is not None:
    cursor.close()
   if conexao is not None:
    conexao.close() 

@router_users.put("/editar/{usuario_id}")
def modificar_usuario(usuario_id:int, usuario:UsuarioCreate):
  conexao = None
  cursor = None
  
  try:
   conexao = conectar()
   cursor = conexao.cursor(dictionary=True)
   sql = """UPDATE usuarios
   SET nome = %s,
   numero = %s,
   email = %s
   WHERE usuarios_id = %s
"""
   valores = (usuario.nome, usuario.numero, usuario.email, usuario_id)
   cursor.execute(sql,valores)
   conexao.commit()
   return{f"usuario modificado:{usuario}"}
  except Error as erro:
   conexao.rollback()
   print(f"Não foi possível editar o usuário {erro}")
   raise HTTPException(
       status_code = 500,
       detail = f"Não foi possível editar o usuário {erro}"
      
     )
  finally:
   if cursor is not None:
    cursor.close()
   if conexao is not None:
    conexao.close()

@router_users.post("/login")
def login(usuario : UsuarioLogin):
 conexao = None
 cursor = None
 try:
  conexao = conectar()
  cursor = conexao.cursor(dictionary=True)
  sql = """SELECT (usuarios_id, email, senha_hash)
  FROM usuarios
  WHERE email = %s,
  senha = %s; 
"""
  
  valores = (usuario.email, password_hash.verify(usuario.senha))
  cursor.execute(sql, valores)
 except Error as erro:
  print(f"Não foi possível verificar o login {erro}")
  raise HTTPException(
   status_code= 500,
   detail = "Não foi possível acessar a rota de login"

  )
 finally:
  if cursor is not None:
   cursor.close()
  if conexao is not None:
   conexao.close()
