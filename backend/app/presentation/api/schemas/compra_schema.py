from datetime import datetime

from pydantic import Field, field_validator

from app.presentation.api.schemas import Dinheiro, SchemaBase, ValorPositivo, sem_fuso
from app.presentation.api.schemas.pagamento_schema import PagamentoResposta


class ItemCompraRequest(SchemaBase):
    descricao: str = Field(min_length=1, max_length=150)
    quantidade: int = Field(gt=0)
    valor_unitario: ValorPositivo


class CompraRequest(SchemaBase):
    cliente_id: int
    itens: list[ItemCompraRequest] = Field(min_length=1)
    data_compra: datetime | None = None
    observacao: str | None = None

    _sem_fuso = field_validator("data_compra")(sem_fuso)


class ItemCompraResposta(SchemaBase):
    id: int | None
    descricao: str
    quantidade: int
    valor_unitario: Dinheiro
    subtotal: Dinheiro


class CompraResposta(SchemaBase):
    id: int
    cliente_id: int
    cliente_nome: str | None
    data_compra: datetime
    observacao: str | None
    descricao_resumo: str
    itens: list[ItemCompraResposta]
    valor_total: Dinheiro
    total_pago: Dinheiro
    saldo_restante: Dinheiro
    pagamentos: list[PagamentoResposta]
