from fastapi import APIRouter
from schemas import ChamadoCreate, UpdateStatus
from banco import conectar
from mysql.connector import Error
from fastapi import APIRouter, HTTPException

router_chamados = APIRouter(prefix="/chamados", tags=["chamados"])
@router_chamados.get("/lista")
def visualizar_chamados():
   conexao = None
   cursor = None

   try:
      conexao = conectar()
      cursor = conexao.cursor(dictionary=True)
      sql = """SELECT * FROM CHAMADOS
"""
      cursor.execute(sql)
      chamados = cursor.fetchall()
      return chamados
   except Error as erro:    
        print(f"Erro ao listar ao visualizar os chamados {erro}")
        raise HTTPException(
         status_code=500,
         detail = "Não foi possível acessar os chamados")

   finally:
       if cursor is not None:
           cursor.close()

       if conexao is not None:
           conexao.close()

@router_chamados.post("/cadastro")
def cadastrar_chamados(chamados : ChamadoCreate):
    conexao = None
    cursor = None
    try:
        conexao = conectar()
        cursor = conexao.cursor(dictionary=True)
        sql = """INSERT INTO chamados (tipo_problema, problema, status)
        VALUES(%s,%s, "aberto")
"""
        valores = (chamados.tipo_problema, chamados.problema)
        cursor.execute(sql, valores)
        conexao.commit()
        return "chamado cadastrado"
    except Error as erro:
        print(f"Erro ao cadastrar usuário{erro}")
        raise HTTPException(
            status_code=500,
            detail="Não foi possível cadastrar o usuário"
        )
    finally:
        if cursor is not None:
            cursor.close()
        if conexao is not None:
            conexao.close()

@router_chamados.put("/editar/{chamado_id}")
def editar_chamados(chamado_id:int, chamado:ChamadoCreate, chamado_status : UpdateStatus):
    conexao = None
    cursor = None
    try:
        conexao = conectar()
        cursor = conexao.cursor(dictionary=True)
        sql = """UPDATE chamados 
        SET tipo_problema = %s, problema = %s, status = %s
        WHERE id = %s
"""
        valores = (chamado.tipo_problema, chamado.problema, chamado_status.status, chamado_id)
        cursor.execute(sql,valores)
        conexao.commit()
        return f"o chamado do id: {chamado_id} foi modificado com sucesso!"
    except Error as erro:
        print(f"Não foi possível editar o usuário {erro}")
        raise HTTPException(
        status_code=500,
        detail = "não foi possível editar o usuário"
        )

    finally:
        if cursor is not None:
            cursor.close()

        if conexao is not None:
            conexao.close()

@router_chamados.get("/buscar{chamado_id}")
def buscar_chamados(chamado_id:int):
    conexao = None
    cursor = None
    try:
        conexao = conectar()
        cursor = conexao.cursor()
        sql = """SELECT tipo_problema, problema, status FROM CHAMADOS
        WHERE id = %s
"""
        valores = (chamado_id,)
        cursor.execute(sql, valores)
        Chamado = cursor.fetchone()
        return f"O chamado buscado é {Chamado}"
    except Error as erro:
        print(f"Ocorreu um erro ao buscar o usuário {erro}")
        raise HTTPException(
        status_code=400,
        detail="Não foi possível buscar o usuário"
        )

    finally:
        if cursor is not None:
            cursor.close()
        if conexao is not None:
            conexao.close()

@router_chamados.patch("/atualizar status")
def atualizar_status_chamado(chamado_id : int, status_chamado : UpdateStatus):
    conexao = None
    cursor = None
    try:
        conexao = conectar()
        cursor = conexao.cursor(dictionary=True)
        sql = """UPDATE chamados
        SET = status = %s
        WHERE id = %s

"""
        valores = (status_chamado.status, chamado_id)
        cursor.execute(sql, valores)
        conexao.commit()
        return f"O status do chamado do ID {chamado_id} foi atualizado com sucesso"
    except Error as erro:
        print("Não foi possível atualizar o status do chamado{erro}")
        raise HTTPException(
        status_code=500,
        detail = "Não foi possível atualizar o status do chamado"

        )
    finally:
        if cursor is not None:
            cursor.close()

        if conexao is not None:
            conexao.close()



