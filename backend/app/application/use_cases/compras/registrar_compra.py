from datetime import datetime

from app.domain.entities import Compra, ItemCompra
from app.domain.exceptions import NaoEncontradoError
from app.domain.repositories import ClienteRepository, CompraRepository


class RegistrarCompra:
    """RF10: registra uma compra fiada com um ou mais itens (RN02-RN06)."""

    def __init__(self, compras: CompraRepository, clientes: ClienteRepository):
        self.compras = compras
        self.clientes = clientes

    def execute(
        self,
        usuario_id: int,
        cliente_id: int,
        itens: list[dict],
        data_compra: datetime | None = None,
        observacao: str | None = None,
    ) -> Compra:
        # RN15: só é possível lançar compra para cliente do próprio comerciante.
        if not self.clientes.obter(usuario_id, cliente_id):
            raise NaoEncontradoError("Cliente não encontrado.")
        compra = Compra(
            cliente_id=cliente_id,
            data_compra=data_compra or datetime.now(),
            observacao=(observacao or "").strip() or None,
            itens=[
                ItemCompra(
                    descricao=i["descricao"],
                    quantidade=i["quantidade"],
                    valor_unitario=i["valor_unitario"],
                )
                for i in itens
            ],
        )
        return self.compras.adicionar(compra)
