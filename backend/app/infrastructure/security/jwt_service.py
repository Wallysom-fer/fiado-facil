from datetime import datetime, timedelta, timezone

import jwt

from app.core.config import get_settings


def criar_token_acesso(usuario_id: int) -> str:
    """Cria um JWT assinado cujo ``sub`` é o id do comerciante (RNF04)."""
    settings = get_settings()
    agora = datetime.now(timezone.utc)
    payload = {
        "sub": str(usuario_id),
        "iat": agora,
        "exp": agora + timedelta(minutes=settings.access_token_expire_minutes),
    }
    return jwt.encode(payload, settings.jwt_secret_key, algorithm=settings.jwt_algorithm)


def decodificar_token(token: str) -> int | None:
    """Retorna o id do usuário do token ou ``None`` se inválido/expirado."""
    settings = get_settings()
    try:
        payload = jwt.decode(
            token, settings.jwt_secret_key, algorithms=[settings.jwt_algorithm]
        )
        return int(payload["sub"])
    except (jwt.PyJWTError, KeyError, ValueError):
        return None
