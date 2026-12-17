from app.domain.entities import Cliente
from app.domain.exceptions import DadosInvalidosError, NaoEncontradoError
from app.domain.repositories import ClienteRepository


class AtualizarCliente:
    """RF08: altera os dados cadastrais de um cliente."""

    def __init__(self, clientes: ClienteRepository):
        self.clientes = clientes

    def execute(
        self,
        usuario_id: int,
        cliente_id: int,
        nome: str,
        telefone: str,
        observacao: str | None = None,
    ) -> Cliente:
        cliente = self.clientes.obter(usuario_id, cliente_id)
        if not cliente:
            raise NaoEncontradoError("Cliente não encontrado.")
        nome, telefone = nome.strip(), telefone.strip()
        if not nome:
            raise DadosInvalidosError("Informe o nome do cliente.")
        if not telefone:
            raise DadosInvalidosError("Informe o telefone do cliente.")
        cliente.nome = nome
        cliente.telefone = telefone
        cliente.observacao = (observacao or "").strip() or None
        return self.clientes.atualizar(cliente)
