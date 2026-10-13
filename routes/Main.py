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
from routes.routes_chamados import router_chamados
from routes.routes_users import router_users
app.include_router(router_chamados)
app.include_router(router_users)


    
