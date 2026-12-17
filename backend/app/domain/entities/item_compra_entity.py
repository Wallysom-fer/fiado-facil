from dataclasses import dataclass
from decimal import Decimal

from app.domain.exceptions import DadosInvalidosError

CENTAVOS = Decimal("0.01")


@dataclass
class ItemCompra:
    descricao: str
    quantidade: int
    valor_unitario: Decimal
    id: int | None = None
    compra_id: int | None = None

    def __post_init__(self) -> None:
        self.descricao = (self.descricao or "").strip()
        self.valor_unitario = Decimal(self.valor_unitario).quantize(CENTAVOS)
        if not self.descricao:  # RN04
            raise DadosInvalidosError("Cada item deve possuir uma descrição.")
        if self.quantidade <= 0:  # RN05
            raise DadosInvalidosError("A quantidade do item deve ser maior que zero.")
        if self.valor_unitario <= 0:  # RN05
            raise DadosInvalidosError(
                "O valor unitário do item deve ser maior que zero."
            )

    @property
    def subtotal(self) -> Decimal:
        return (self.valor_unitario * self.quantidade).quantize(CENTAVOS)
