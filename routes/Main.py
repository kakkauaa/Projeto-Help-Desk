import mysql.connector
from dotenv import load_dotenv

load_dotenv()


def conectar():
    conexxao = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME"),
    )
    return conexxao


from fastapi import FastAPI

app = FastAPI()
from routes.routes_chamados import router_chamados
from routes.routes_users import router_users

app.include_router(router_chamados)
app.include_router(router_users)
