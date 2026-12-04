import os
from datetime import UTC, datetime, timedelta

import jwt
from dotenv import load_dotenv
from pwdlib import PasswordHash

load_dotenv()
password_hash = PasswordHash.recommended()
SECRET_KEY = os.getenv("JWT_SECRET_KEY")
ALGORITHM = "HS256"
if not SECRET_KEY:
    raise ValueError("JWT_SECRET_KEY não foi encontrada no .env")


def criar_token(dados: dict):
    payload = dados.copy()

    expiracao = datetime.now(UTC) + timedelta(minutes=30)

    payload["exp"] = expiracao
    token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

    return token
