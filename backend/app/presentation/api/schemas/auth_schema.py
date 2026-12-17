from datetime import datetime

from pydantic import Field

from app.presentation.api.schemas import SchemaBase

EMAIL_REGEX = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"


class CadastroRequest(SchemaBase):
    nome: str = Field(min_length=1, max_length=100)
    email: str = Field(max_length=150, pattern=EMAIL_REGEX)
    senha: str = Field(min_length=6, max_length=72)


class LoginRequest(SchemaBase):
    email: str = Field(max_length=150)
    senha: str = Field(min_length=1, max_length=72)


class UsuarioResposta(SchemaBase):
    id: int
    nome: str
    email: str
    criado_em: datetime | None = None


class TokenResposta(SchemaBase):
    access_token: str
    token_type: str = "bearer"
    usuario: UsuarioResposta
