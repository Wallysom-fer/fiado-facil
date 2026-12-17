from abc import ABC, abstractmethod

from app.domain.entities import Pagamento


class PagamentoRepository(ABC):
    @abstractmethod
    def adicionar(self, pagamento: Pagamento) -> Pagamento: ...

    @abstractmethod
    def listar(
        self, usuario_id: int, cliente_id: int | None = None
    ) -> list[Pagamento]:
        """Lista pagamentos do mais recente para o mais antigo."""
