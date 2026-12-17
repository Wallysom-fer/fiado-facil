from app.domain.entities import Compra
from app.domain.exceptions import NaoEncontradoError
from app.domain.repositories import CompraRepository


class ConsultarCompra:
    """RF12: itens, valor total, pagamentos e saldo restante da compra."""

    def __init__(self, compras: CompraRepository):
        self.compras = compras

    def execute(self, usuario_id: int, compra_id: int) -> Compra:
        compra = self.compras.obter(usuario_id, compra_id)
        if not compra:
            raise NaoEncontradoError("Compra não encontrada.")
        return compra
