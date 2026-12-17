from app.domain.exceptions import ClienteComMovimentacoesError, NaoEncontradoError
from app.domain.repositories import ClienteRepository


class ExcluirCliente:
    """RF09 / RN16: só exclui clientes sem movimentações financeiras."""

    def __init__(self, clientes: ClienteRepository):
        self.clientes = clientes

    def execute(self, usuario_id: int, cliente_id: int) -> None:
        cliente = self.clientes.obter(usuario_id, cliente_id)
        if not cliente:
            raise NaoEncontradoError("Cliente não encontrado.")
        if self.clientes.possui_movimentacoes(cliente.id):
            raise ClienteComMovimentacoesError(
                "Não é possível excluir um cliente que possui compras registradas."
            )
        self.clientes.excluir(cliente)
