from datetime import datetime
from typing import Literal

from pydantic import Field

from app.presentation.api.schemas import Dinheiro, SchemaBase


class ClienteRequest(SchemaBase):
    nome: str = Field(min_length=1, max_length=100)
    telefone: str = Field(min_length=1, max_length=20)
    observacao: str | None = None


class ClienteResposta(SchemaBase):
    id: int
    nome: str
    telefone: str | None
    observacao: str | None
    saldo_devedor: Dinheiro
    criado_em: datetime | None = None


class MovimentoResposta(SchemaBase):
    id: int
    tipo: Literal["compra", "pagamento"]
    data: datetime
    descricao: str
    valor: Dinheiro
    compra_id: int
