from dataclasses import dataclass
from decimal import Decimal

from app.domain.entities import Compra
from app.domain.repositories import ClienteRepository, CompraRepository


@dataclass
class Dashboard:
    total_a_receber: Decimal
    total_clientes: int
    total_compras: int
    registros_recentes: list[Compra]


class ConsultarDashboard:
    """RF20, RF21 e RF22: indicadores e registros recentes."""

    LIMITE_RECENTES = 5

    def __init__(self, clientes: ClienteRepository, compras: CompraRepository):
        self.clientes = clientes
        self.compras = compras

    def execute(self, usuario_id: int) -> Dashboard:
        return Dashboard(
            total_a_receber=self.compras.total_a_receber(usuario_id),
            total_clientes=self.clientes.contar(usuario_id),
            total_compras=self.compras.contar(usuario_id),
            registros_recentes=self.compras.listar(
                usuario_id, limite=self.LIMITE_RECENTES
            ),
        )
