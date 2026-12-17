from app.domain.entities import Cliente
from app.domain.exceptions import DadosInvalidosError
from app.domain.repositories import ClienteRepository


class CadastrarCliente:
    """RF04 / RN01: cliente sempre associado ao comerciante autenticado."""

    def __init__(self, clientes: ClienteRepository):
        self.clientes = clientes

    def execute(
        self,
        usuario_id: int,
        nome: str,
        telefone: str,
        observacao: str | None = None,
    ) -> Cliente:
        nome = nome.strip()
        telefone = telefone.strip()
        if not nome:
            raise DadosInvalidosError("Informe o nome do cliente.")
        if not telefone:
            raise DadosInvalidosError("Informe o telefone do cliente.")
        return self.clientes.adicionar(
            Cliente(
                usuario_id=usuario_id,
                nome=nome,
                telefone=telefone,
                observacao=(observacao or "").strip() or None,
            )
        )
