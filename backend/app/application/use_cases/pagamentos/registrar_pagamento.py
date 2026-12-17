from datetime import datetime
from decimal import Decimal

from app.domain.entities import Pagamento
from app.domain.exceptions import NaoEncontradoError
from app.domain.repositories import CompraRepository, PagamentoRepository


class RegistrarPagamento:
    """RF14: pagamento parcial ou total de uma compra (RN07-RN11)."""

    def __init__(self, compras: CompraRepository, pagamentos: PagamentoRepository):
        self.compras = compras
        self.pagamentos = pagamentos

    def execute(
        self,
        usuario_id: int,
        compra_id: int,
        valor_pago: Decimal,
        data_pagamento: datetime | None = None,
        observacao: str | None = None,
    ) -> Pagamento:
        # Trava a compra para que dois pagamentos simultâneos não estourem o saldo.
        compra = self.compras.obter(usuario_id, compra_id, bloquear=True)
        if not compra:
            raise NaoEncontradoError("Compra não encontrada.")

        pagamento = Pagamento(
            compra_id=compra.id,
            valor_pago=valor_pago,
            data_pagamento=data_pagamento or datetime.now(),
            observacao=(observacao or "").strip() or None,
        )
        compra.validar_pagamento(pagamento.valor_pago)  # RN10
        return self.pagamentos.adicionar(pagamento)
