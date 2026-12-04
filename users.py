from banco import conectar

conexao = conectar()
cursor = conexao.cursor()

cursor.execute("SELECT * FROM usuarios")

usuarios = cursor.fetchall()

for usuario in usuarios:
    print(usuario)

cursor.close()
conexao.close()
