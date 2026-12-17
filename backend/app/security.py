from datetime import datetime, timedelta, timezone

import bcrypt
import jwt
from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from .database import get_db, settings
from .models import Usuario

bearer = HTTPBearer(auto_error=False)


def gerar_hash(senha: str) -> str:
    return bcrypt.hashpw(senha.encode(), bcrypt.gensalt()).decode()


def senha_confere(senha: str, senha_hash: str) -> bool:
    dados = senha.encode()
    return len(dados) <= 72 and bcrypt.checkpw(dados, senha_hash.encode())


def gerar_token(usuario_id: int) -> str:
    expira = datetime.now(timezone.utc) + timedelta(minutes=settings.access_token_expire_minutes)
    return jwt.encode({"sub": str(usuario_id), "exp": expira}, settings.jwt_secret_key, "HS256")


def usuario_logado(
    cred: HTTPAuthorizationCredentials | None = Depends(bearer),
    db: Session = Depends(get_db),
) -> Usuario:
    erro = HTTPException(401, "Não autenticado", headers={"WWW-Authenticate": "Bearer"})
    if not cred:
        raise erro
    try:
        dados = jwt.decode(cred.credentials, settings.jwt_secret_key, ["HS256"],
                           options={"require": ["sub", "exp"]})
    except jwt.InvalidTokenError:
        raise erro
    usuario = db.get(Usuario, int(dados["sub"]))
    if not usuario:
        raise erro
    return usuario
