from decimal import Decimal

from sqlalchemy import CheckConstraint, ForeignKey, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.infrastructure.database.base import Base


class ItemCompraModel(Base):
    __tablename__ = "itens_compra"
    __table_args__ = (
        CheckConstraint("quantidade > 0", name="ck_itens_compra_quantidade"),
        CheckConstraint("valor_unitario > 0", name="ck_itens_compra_valor"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    compra_id: Mapped[int] = mapped_column(
        ForeignKey("compras.id", ondelete="CASCADE"), index=True
    )
    descricao: Mapped[str] = mapped_column(String(150))
    quantidade: Mapped[int]
    valor_unitario: Mapped[Decimal] = mapped_column(Numeric(10, 2))

    compra = relationship("CompraModel", back_populates="itens")
