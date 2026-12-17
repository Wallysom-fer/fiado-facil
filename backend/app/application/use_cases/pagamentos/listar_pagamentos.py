from app.domain.entities import Pagamento
from app.domain.exceptions import NaoEncontradoError
from app.domain.repositories import ClienteRepository, PagamentoRepository


class ListarPagamentos:
    """RF15 e RF16: pagamentos do comerciante, opcionalmente de um cliente."""

    def __init__(self, pagamentos: PagamentoRepository, clientes: ClienteRepository):
        self.pagamentos = pagamentos
        self.clientes = clientes

    def execute(
        self, usuario_id: int, cliente_id: int | None = None
    ) -> list[Pagamento]:
        if cliente_id is not None and not self.clientes.obter(usuario_id, cliente_id):
            raise NaoEncontradoError("Cliente não encontrado.")
        return self.pagamentos.listar(usuario_id, cliente_id)
