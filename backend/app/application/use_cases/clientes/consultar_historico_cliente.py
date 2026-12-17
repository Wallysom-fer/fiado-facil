from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal

from app.domain.exceptions import NaoEncontradoError
from app.domain.repositories import (
    ClienteRepository,
    CompraRepository,
    PagamentoRepository,
)


@dataclass
class Movimento:
    tipo: str  # "compra" ou "pagamento"
    data: datetime
    descricao: str
    valor: Decimal
    compra_id: int
    id: int


class ConsultarHistoricoCliente:
    """RF18: compras e pagamentos do cliente, da data mais recente à mais antiga."""

    def __init__(
        self,
        clientes: ClienteRepository,
        compras: CompraRepository,
        pagamentos: PagamentoRepository,
    ):
        self.clientes = clientes
        self.compras = compras
        self.pagamentos = pagamentos

    def execute(self, usuario_id: int, cliente_id: int) -> list[Movimento]:
        if not self.clientes.obter(usuario_id, cliente_id):
            raise NaoEncontradoError("Cliente não encontrado.")

        movimentos = [
            Movimento(
                "compra", c.data_compra, c.descricao_resumo, c.valor_total, c.id, c.id
            )
            for c in self.compras.listar(usuario_id, cliente_id)
        ] + [
            Movimento(
                "pagamento",
                p.data_pagamento,
                "Pagamento recebido",
                p.valor_pago,
                p.compra_id,
                p.id,
            )
            for p in self.pagamentos.listar(usuario_id, cliente_id)
        ]
        movimentos.sort(key=lambda m: (m.data, m.id), reverse=True)
        return movimentos
