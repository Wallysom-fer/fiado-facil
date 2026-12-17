from app.domain.entities import Compra
from app.domain.exceptions import NaoEncontradoError
from app.domain.repositories import ClienteRepository, CompraRepository


class ListarCompras:
    """RF11 e RF13: compras do comerciante, opcionalmente de um cliente."""

    def __init__(self, compras: CompraRepository, clientes: ClienteRepository):
        self.compras = compras
        self.clientes = clientes

    def execute(self, usuario_id: int, cliente_id: int | None = None) -> list[Compra]:
        if cliente_id is not None and not self.clientes.obter(usuario_id, cliente_id):
            raise NaoEncontradoError("Cliente não encontrado.")
        return self.compras.listar(usuario_id, cliente_id)
