from dataclasses import dataclass, field
from datetime import datetime
from decimal import Decimal

from app.domain.entities.item_compra_entity import ItemCompra
from app.domain.entities.pagamento_entity import Pagamento
from app.domain.exceptions import DadosInvalidosError, PagamentoExcedeSaldoError

ZERO = Decimal("0.00")


@dataclass
class Compra:
    cliente_id: int
    data_compra: datetime
    itens: list[ItemCompra]
    observacao: str | None = None
    id: int | None = None
    criado_em: datetime | None = None
    pagamentos: list[Pagamento] = field(default_factory=list)
    cliente_nome: str | None = None

    def __post_init__(self) -> None:
        if not self.itens:  # RN03
            raise DadosInvalidosError("A compra deve conter pelo menos um item.")

    @property
    def valor_total(self) -> Decimal:  # RN06
        return sum((i.subtotal for i in self.itens), ZERO)

    @property
    def total_pago(self) -> Decimal:
        return sum((p.valor_pago for p in self.pagamentos), ZERO)

    @property
    def saldo_restante(self) -> Decimal:  # RN12
        return self.valor_total - self.total_pago

    @property
    def descricao_resumo(self) -> str:
        return ", ".join(i.descricao for i in self.itens)

    def validar_pagamento(self, valor: Decimal) -> None:
        """RN10: a soma dos pagamentos não pode ultrapassar o valor da compra."""
        if valor > self.saldo_restante:
            raise PagamentoExcedeSaldoError(
                f"O valor excede o saldo restante da compra "
                f"(R$ {str(self.saldo_restante).replace('.', ',')})."
            )
