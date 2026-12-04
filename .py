import random

from banco import conectar

chamados = []
option = ""
usuarios = []
uschamados = []


def cadastrar_usuario():
    while True:
        try:
            name = input("Qual é o seu nome?")
            if not name.isalpha():
                raise ValueError
            break
        except ValueError:
            print("Nome invalido, digite-o novamente")
    while True:
        try:
            number = int(input("Qual é o seu número de telefone?"))
            if not number:
                raise ValueError
            break
        except ValueError:
            print("Numero invalido")
    email = input("Digite seu e-mail:")
    usuario = {
        "nome": name,
        "numero": number,
        "email": email,
        "chamados": uschamados,
    }
    usuarios.append(usuario)

    conexao = conectar()
    cursor = conexao.cursor()

    sql = """
          INSERT INTO usuarios (nome, email, numero)
          VALUES (%s, %s, %s)
      """

    valores = (name, email, number)

    cursor.execute(sql, valores)

    conexao.commit()
    cursor.close()
    conexao.close()

    print("Usuário cadastrado com sucesso!")


def cadastrar_chamados():
    conexao = conectar()
    cursor = conexao.cursor()
    user = str(input("qual o usuario que deseja buscar?"))
    cursor.execute("SELECT * FROM usuarios WHERE nome = %s", (user,))

    usuario = cursor.fetchone()
    status = "aberto"

    if usuario:
        print("Usuário já cadastrado!")
    else:
        print("Usuário não cadastrado.")

    if usuario:
        idd = ""
        tipos_chamados = {
            1: "Problemas em dispositivos",
            2: "Problemas em software",
            3: "Dúvidas sobre os produtos",
            4: "Falta de matéria-prima",
            5: "Permissões",
        }
        for numeros, descricao in tipos_chamados.items():
            print(f"{numeros} - {descricao}")

        typee = int(input("Qual o tipo de chamado?"))

        problem = str(input("Descreva com suas palavras o problema:"))
        statts = "aberto"
        chamado = {
            "tipo de chamado": tipos_chamados[typee],
            "problema": problem,
            "status": statts,
            "id": idd,
        }
        chamados.append(chamado)
        uschamados.append(chamado)
        conexao = conectar()
        cursor = conexao.cursor()
        sql = """
              INSERT INTO chamados (tipo_problema, problema, status)
              VALUES (%s, %s, %s)
          """
        valores = (typee, problem, statts)

        cursor.execute(sql, valores)

        conexao.commit()
        usuario_id = cursor.lastrowid
        cursor.close()
        conexao.close()

        for chamado in chamados:
            if chamado["id"] == "":
                idd = random.randint(0000000, 9999999)
                chamado["id"] = idd
                print(f"O seu id é:{idd}")
    else:
        cadastrar_usuario()


def visualizar_usuarios():
    for usuario in usuarios:
        print(usuario["nome"])
        print(usuario["email"])
        print(usuario["chamados"])
    conexao = conectar()
    cursor = conexao.cursor()
    sql = "SELECT nome, email, numero FROM usuarios"
    cursor.execute(sql)

    aaa = cursor.fetchall()
    for chamado in aaa:
        print(f"nome: {chamado[0]}")
        print(f"email:{chamado[1]}")
        print(f"numero:{chamado[2]}")
        print("-" * 30)

    cursor.close()
    conexao.close()


def visualizar_chamados():

    conexao = conectar()
    cursor = conexao.cursor()

    sql = "SELECT id, tipo_problema, problema, status FROM chamados"

    cursor.execute(sql)

    aaa = cursor.fetchall()
    for chamado in aaa:
        print(f"ID: {chamado[0]}")
        print(f"Tipo: {chamado[1]}")
        print(f"Problema: {chamado[2]}")
        print(f"Status: {chamado[3]}")
        print("-" * 30)

    cursor.close()
    conexao.close()


def atualizar_status():
    codigo = int(input("Qual o id do chamado?"))
    status = str(input("qual o status do chamado atual?"))

    conexao = conectar()
    cursor = conexao.cursor()

    sql = """
       update chamados
       set status = %s
       where id = %s
       """
    valores = (status, codigo)
    cursor.execute(sql, valores)
    conexao.commit()
    cursor.close()
    conexao.close()


def buscar_chamado():
    id_do_chamado = int(input("Qual o id do chamado?"))

    conexao = conectar()
    cursor = conexao.cursor()

    sql = "SELECT * FROM chamados where id = %s"

    cursor.execute(sql, (id_do_chamado,))
    aaa = cursor.fetchall()
    for a in aaa:
        print(f"tipo do problema:{a[0]}")
        print(f"problema:{a[1]}")
        print(f"id:{a[2]}")
        print(f"status:{a[3]}")
        print("-" * 30)
    cursor.close()
    conexao.close()


def buscar_usuarios():
    usuario_id = int(input("qual o id do usuario que deseja buscar?"))
    conexao = conectar()
    cursor = conexao.cursor()
    sql = "SELECT * FROM usuarios where usuarios_id = %s"
    valores = (usuario_id,)
    cursor.execute(sql, valores)
    aaa = cursor.fetchall()
    for chamados in aaa:
        print(f"nome : {chamados[0]}")
        print(f"email: {chamados[1]}")
        print(f"numero de telefone: {chamados[2]}")
        print("-" * 30)
    cursor.close()
    conexao.close()


def editar_chamado():
    codigo = int(input("Qual o código do chamado?"))
    tipo_do_problema = str(input("Qual o tipo do novo problema?"))
    problem = str(input("qual o novo problema?"))
    status = "aberto"

    conexao = conectar()
    cursor = conexao.cursor()
    sql = """UPDATE chamados 
           SET tipo_problema = %s,
                    problema = %s,
                    status = %s
           WHERE id = %s"""
    cursor.execute(sql, (tipo_do_problema, problem, status, codigo))
    conexao.commit()
    cursor.close()
    conexao.close()


def modificar_usuario():
    usuario_id = int(input("qual o nome do titular do chamado"))
    conexao = conectar()
    cursor = conexao.cursor()
    nome = str(input("qual o novo nome?"))
    email = str(input("qual o email?"))
    number = int(input("Qual o numero de telefone?"))
    sql = """UPDATE usuarios
       SET nome = %s,
           email = %s,
           numero = %s
       WHERE usuarios_id = %s
    """
    valores = (nome, email, number, usuario_id)
    cursor.execute(sql, valores)
    conexao.commit()
    cursor.close()
    conexao.close()


while True:
    option = int(
        input(
            "O que deseja fazer?\n1-cadastrar usuario\n2- cadastrar chamado\n3- visualizar chamados\n4-visualizar usuarios\n5- atualizar status do chamado\n6- buscar chamado\n7-buscar usuário\n8- editar chamado\n9-editar usuario\n10- sair"
        )
    )

    if option == 1:
        cadastrar_usuario()
    elif option == 2:
        cadastrar_chamados()

    elif option == 3:
        visualizar_chamados()

    elif option == 4:
        visualizar_usuarios()

    elif option == 5:
        atualizar_status()

    elif option == 6:
        buscar_chamado()

    elif option == 7:
        buscar_usuarios()

    elif option == 8:
        editar_chamado()

    elif option == 9:
        modificar_usuario()

    elif option == 10:
        print("Programa encerrado")
    break
