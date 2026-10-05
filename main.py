from banco import conectar

conexao = conectar()

if conexao.is_connected():
    print("Conectado ao MySQL!")

conexao.close()