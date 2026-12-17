from app.domain.entities import Cliente
from app.domain.repositories import ClienteRepository


class ListarClientes:
    """RF05 e RF06: lista os clientes do comerciante, com busca por nome."""

    def __init__(self, clientes: ClienteRepository):
        self.clientes = clientes

    def execute(self, usuario_id: int, busca: str | None = None) -> list[Cliente]:
        return self.clientes.listar(usuario_id, busca)
