from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal

from app.domain.exceptions import DadosInvalidosError

CENTAVOS = Decimal("0.01")


@dataclass
class Pagamento:
    compra_id: int
    valor_pago: Decimal
    data_pagamento: datetime
    observacao: str | None = None
    id: int | None = None
    criado_em: datetime | None = None
    # Dados de apresentação, preenchidos nas consultas.
    cliente_id: int | None = None
    cliente_nome: str | None = None

    def __post_init__(self) -> None:
        self.valor_pago = Decimal(self.valor_pago).quantize(CENTAVOS)
        if self.valor_pago <= 0:  # RN08
            raise DadosInvalidosError("O valor do pagamento deve ser maior que zero.")
