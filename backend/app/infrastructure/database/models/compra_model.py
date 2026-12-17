from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.infrastructure.database.base import Base


class CompraModel(Base):
    __tablename__ = "compras"

    id: Mapped[int] = mapped_column(primary_key=True)
    # RESTRICT garante no banco a regra RN16/RN17 (histórico preservado).
    cliente_id: Mapped[int] = mapped_column(
        ForeignKey("clientes.id", ondelete="RESTRICT"), index=True
    )
    data_compra: Mapped[datetime] = mapped_column(DateTime)
    observacao: Mapped[str | None] = mapped_column(Text)
    criado_em: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)

    cliente = relationship("ClienteModel", back_populates="compras")
    itens = relationship(
        "ItemCompraModel",
        back_populates="compra",
        cascade="all, delete-orphan",
        order_by="ItemCompraModel.id",
    )
    pagamentos = relationship(
        "PagamentoModel",
        back_populates="compra",
        order_by="PagamentoModel.data_pagamento, PagamentoModel.id",
    )
