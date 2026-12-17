from datetime import date, datetime
from decimal import Decimal

from sqlalchemy import ForeignKey, Numeric, String, func
from sqlalchemy.orm import Mapped, mapped_column as col, relationship

from .database import Base


class Usuario(Base):
    __tablename__ = "usuarios"
    id: Mapped[int] = col(primary_key=True)
    nome: Mapped[str] = col(String(100))
    email: Mapped[str] = col(String(150), unique=True)
    senha_hash: Mapped[str] = col(String(255))
    criado_em: Mapped[datetime] = col(server_default=func.now())


class Cliente(Base):
    __tablename__ = "clientes"
    id: Mapped[int] = col(primary_key=True)
    usuario_id: Mapped[int] = col(ForeignKey("usuarios.id"), index=True)
    nome: Mapped[str] = col(String(100))
    telefone: Mapped[str | None] = col(String(20))
    cpf: Mapped[str | None] = col(String(14))
    endereco: Mapped[str | None] = col(String(200))
    observacao: Mapped[str | None]
    criado_em: Mapped[datetime] = col(server_default=func.now())
    atualizado_em: Mapped[datetime | None] = col(onupdate=func.now())
    compras: Mapped[list["Compra"]] = relationship(back_populates="cliente")

    @property
    def saldo_devedor(self):
        return sum((c.saldo for c in self.compras), Decimal("0"))


class Compra(Base):
    __tablename__ = "compras"
    id: Mapped[int] = col(primary_key=True)
    cliente_id: Mapped[int] = col(ForeignKey("clientes.id"), index=True)
    data_compra: Mapped[date]
    observacao: Mapped[str | None]
    criado_em: Mapped[datetime] = col(server_default=func.now())
    cliente: Mapped[Cliente] = relationship(back_populates="compras")
    itens: Mapped[list["ItemCompra"]] = relationship(cascade="all, delete-orphan")
    pagamentos: Mapped[list["Pagamento"]] = relationship(back_populates="compra")

    @property
    def cliente_nome(self):
        return self.cliente.nome

    @property
    def total(self):
        return sum((i.quantidade * i.valor_unitario for i in self.itens), Decimal("0"))

    @property
    def total_pago(self):
        return sum((p.valor_pago for p in self.pagamentos), Decimal("0"))

    @property
    def saldo(self):
        return self.total - self.total_pago


class ItemCompra(Base):
    __tablename__ = "itens_compra"
    id: Mapped[int] = col(primary_key=True)
    compra_id: Mapped[int] = col(ForeignKey("compras.id"), index=True)
    descricao: Mapped[str] = col(String(150))
    quantidade: Mapped[int]
    valor_unitario: Mapped[Decimal] = col(Numeric(10, 2))


class Pagamento(Base):
    __tablename__ = "pagamentos"
    id: Mapped[int] = col(primary_key=True)
    compra_id: Mapped[int] = col(ForeignKey("compras.id"), index=True)
    valor_pago: Mapped[Decimal] = col(Numeric(10, 2))
    data_pagamento: Mapped[date]
    observacao: Mapped[str | None]
    criado_em: Mapped[datetime] = col(server_default=func.now())
    compra: Mapped[Compra] = relationship(back_populates="pagamentos")

    @property
    def cliente_id(self):
        return self.compra.cliente_id

    @property
    def cliente_nome(self):
        return self.compra.cliente.nome
