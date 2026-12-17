from datetime import datetime
from decimal import Decimal

from sqlalchemy import CheckConstraint, DateTime, ForeignKey, Numeric, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.infrastructure.database.base import Base


class PagamentoModel(Base):
    __tablename__ = "pagamentos"
    __table_args__ = (
        CheckConstraint("valor_pago > 0", name="ck_pagamentos_valor"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    compra_id: Mapped[int] = mapped_column(
        ForeignKey("compras.id", ondelete="RESTRICT"), index=True
    )
    valor_pago: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    data_pagamento: Mapped[datetime] = mapped_column(DateTime)
    observacao: Mapped[str | None] = mapped_column(Text)
    criado_em: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)

    compra = relationship("CompraModel", back_populates="pagamentos")
