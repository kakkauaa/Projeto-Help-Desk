from pwdlib import PasswordHash 
from schemas import UsuarioCreate
from dotenv import load_dotenv
from datetime import datetime, timedelta, timezone
import os
import jwt
load_dotenv()
password_hash = PasswordHash.recommended()
SECRET_KEY = os.getenv("JWT_SECRET_KEY")
ALGORITHM = "HS256"
if not SECRET_KEY:
    raise ValueError("JWT_SECRET_KEY não foi encontrada no .env")

def criar_token(dados:dict):
    payload = dados.copy()

    expiracao = datetime.now(timezone.utc) + timedelta(minutes=30)

    payload["exp"] = expiracao
    token = jwt.encode(
        payload,
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    return token
