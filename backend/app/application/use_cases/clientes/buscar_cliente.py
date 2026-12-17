from app.domain.entities import Cliente
from app.domain.exceptions import NaoEncontradoError
from app.domain.repositories import ClienteRepository


class BuscarCliente:
    """RF07/RF19: dados cadastrais e saldo devedor de um cliente."""

    def __init__(self, clientes: ClienteRepository):
        self.clientes = clientes

    def execute(self, usuario_id: int, cliente_id: int) -> Cliente:
        cliente = self.clientes.obter(usuario_id, cliente_id)
        if not cliente:
            raise NaoEncontradoError("Cliente não encontrado.")
        return cliente
