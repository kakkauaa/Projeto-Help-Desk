from fastapi import APIRouter, HTTPException
from mysql.connector import Error

from banco import conectar
from schemas import UsuarioCreate, UsuarioLogin
from security import criar_token, password_hash

router_users = APIRouter(prefix="/users", tags=["usuarios"])


@router_users.get("/lista")
def listar_usuarios():
    conexao = None
    cursor = None

    try:
        conexao = conectar()
        cursor = conexao.cursor(dictionary=True)
        sql = "SELECT usuarios_id, nome, email, numero FROM usuarios"
        cursor.execute(sql)
        usuarios = cursor.fetchall()
        return {"Usuarios": usuarios}

    except Error as erro:
        print(f"Erro ao listar usuários: {erro}")
        raise HTTPException(
            status_code=500, detail="Não foi possível listar os usuários."
        )
    finally:
        if cursor is not None:
            cursor.close()

        if conexao is not None:
            conexao.close()


@router_users.post("/cadastro/")
def cadastrar_usuario(usuario: UsuarioCreate):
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
        cursor.execute(sql, valores)
        conexao.commit()
        return {"mensagem": "usuário cadastrado com sucesso"}

    except Error as erro:
        if conexao is not None:
            conexao.rollback()
            print(f"Não foi possível cadastrar o usuário{erro}")

        raise HTTPException(
            status_code=500, detail="Não foi possível cadastrar o usuário"
        )

    finally:
        if cursor is not None:
            cursor.close()
        if conexao is not None:
            conexao.close()


@router_users.get("/buscar/{usuario_id}")
def buscar_usuario(usuario_id: int):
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
            raise HTTPException(status_code=404, detail="Usuário não encontrado")
        raise HTTPException(
            status_code=500, detail=f"Não foi possível buscar o usuário{erro}"
        )
    finally:
        if cursor is not None:
            cursor.close()
        if conexao is not None:
            conexao.close()


@router_users.put("/editar/{usuario_id}")
def modificar_usuario(usuario_id: int, usuario: UsuarioCreate):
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
        cursor.execute(sql, valores)
        conexao.commit()
        return {f"usuario modificado:{usuario}"}
    except Error as erro:
        conexao.rollback()
        print(f"Não foi possível editar o usuário {erro}")
        raise HTTPException(
            status_code=500, detail=f"Não foi possível editar o usuário {erro}"
        )
    finally:
        if cursor is not None:
            cursor.close()
        if conexao is not None:
            conexao.close()


@router_users.post("/login")
def login(usuario: UsuarioLogin):
    conexao = None
    cursor = None
    try:
        conexao = conectar()
        cursor = conexao.cursor(dictionary=True)
        sql = """SELECT usuarios_id, email, hash_senhas
  FROM usuarios
  WHERE email = %s
"""

        valores = (usuario.email,)
        cursor.execute(sql, valores)
        usuarios = cursor.fetchone()
        if usuarios is not None:
            senha_hash_armazenada = usuarios["hash_senhas"]
            verificacao_senha = password_hash.verify(
                usuario.senha, senha_hash_armazenada
            )
            if verificacao_senha:
                token = criar_token({"sub": str(usuarios["usuarios_id"])})

                return {"access_token": token, "token_type": "bearer"}
            else:
                raise HTTPException(status_code=401, detail="senha inválida")
        else:
            raise HTTPException(
                status_code=401, detail="Não foi possível encontrar o usuário"
            )
    except Error as erro:
        print(f"Não foi possível verificar o login {erro}")
        raise HTTPException(status_code=500, detail="Email ou senha inválidos")
    finally:
        if cursor is not None:
            cursor.close()
        if conexao is not None:
            conexao.close()
