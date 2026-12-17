from abc import ABC, abstractmethod

from app.domain.entities import Cliente


class ClienteRepository(ABC):
    """Todas as consultas são filtradas pelo comerciante (RN15)."""

    @abstractmethod
    def adicionar(self, cliente: Cliente) -> Cliente: ...

    @abstractmethod
    def obter(self, usuario_id: int, cliente_id: int) -> Cliente | None:
        """Retorna o cliente já com o saldo devedor calculado."""

    @abstractmethod
    def listar(self, usuario_id: int, busca: str | None = None) -> list[Cliente]:
        """Lista clientes (com saldo devedor), opcionalmente filtrando por nome."""

    @abstractmethod
    def atualizar(self, cliente: Cliente) -> Cliente: ...

    @abstractmethod
    def excluir(self, cliente: Cliente) -> None: ...

    @abstractmethod
    def possui_movimentacoes(self, cliente_id: int) -> bool: ...

    @abstractmethod
    def contar(self, usuario_id: int) -> int: ...
