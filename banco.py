import mysql.connector


def conectar():
    conexao = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Fao65769***",
        database="helpdesk"
    )

    return conexao


