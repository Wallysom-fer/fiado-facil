from datetime import datetime

from pydantic import field_validator

from app.presentation.api.schemas import Dinheiro, SchemaBase, ValorPositivo, sem_fuso


class PagamentoRequest(SchemaBase):
    compra_id: int
    valor_pago: ValorPositivo
    data_pagamento: datetime | None = None
    observacao: str | None = None

    _sem_fuso = field_validator("data_pagamento")(sem_fuso)


class PagamentoResposta(SchemaBase):
    id: int
    compra_id: int
    cliente_id: int | None = None
    cliente_nome: str | None = None
    valor_pago: Dinheiro
    data_pagamento: datetime
    observacao: str | None = None
