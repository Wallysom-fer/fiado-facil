from abc import ABC, abstractmethod
from decimal import Decimal

from app.domain.entities import Compra


class CompraRepository(ABC):
    @abstractmethod
    def adicionar(self, compra: Compra) -> Compra: ...

    @abstractmethod
    def obter(
        self, usuario_id: int, compra_id: int, bloquear: bool = False
    ) -> Compra | None:
        """Retorna a compra com itens e pagamentos.

        Com ``bloquear=True`` a linha é travada até o fim da transação,
        evitando que pagamentos concorrentes ultrapassem o saldo (RN10).
        """

    @abstractmethod
    def listar(
        self,
        usuario_id: int,
        cliente_id: int | None = None,
        limite: int | None = None,
    ) -> list[Compra]:
        """Lista compras da mais recente para a mais antiga."""

    @abstractmethod
    def contar(self, usuario_id: int) -> int: ...

    @abstractmethod
    def total_a_receber(self, usuario_id: int) -> Decimal: ...
