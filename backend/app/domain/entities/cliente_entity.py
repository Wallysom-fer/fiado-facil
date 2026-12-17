from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal


@dataclass
class Cliente:
    usuario_id: int
    nome: str
    telefone: str | None = None
    observacao: str | None = None
    id: int | None = None
    criado_em: datetime | None = None
    atualizado_em: datetime | None = None
    # Calculado pelo repositório (RN13): soma dos saldos das compras do cliente.
    saldo_devedor: Decimal = Decimal("0.00")
