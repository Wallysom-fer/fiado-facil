from datetime import date
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field

Dinheiro = Field(gt=0, max_digits=10, decimal_places=2)


class Entrada(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)


class Saida(BaseModel):
    model_config = ConfigDict(from_attributes=True)


class UsuarioIn(Entrada):
    nome: str = Field(min_length=1, max_length=100)
    email: str = Field(max_length=150, pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
    senha: str = Field(min_length=6, max_length=72)


class LoginIn(Entrada):
    email: str
    senha: str = Field(max_length=72)


class UsuarioOut(Saida):
    id: int
    nome: str
    email: str


class ClienteIn(Entrada):
    nome: str = Field(min_length=1, max_length=100)
    telefone: str | None = Field(None, max_length=20)
    cpf: str | None = Field(None, max_length=14)
    endereco: str | None = Field(None, max_length=200)
    observacao: str | None = None


class ClienteOut(Saida, ClienteIn):
    id: int
    saldo_devedor: Decimal


class ItemIn(Entrada):
    descricao: str = Field(min_length=1, max_length=150)
    quantidade: int = Field(gt=0, le=100000)
    valor_unitario: Decimal = Dinheiro


class ItemOut(Saida, ItemIn):
    id: int


class CompraIn(Entrada):
    cliente_id: int
    data_compra: date
    observacao: str | None = None
    itens: list[ItemIn] = Field(min_length=1)


class PagamentoIn(Entrada):
    compra_id: int
    valor_pago: Decimal = Dinheiro
    data_pagamento: date
    observacao: str | None = None


class PagamentoOut(Saida, PagamentoIn):
    id: int
    cliente_id: int
    cliente_nome: str


class CompraOut(Saida):
    id: int
    cliente_id: int
    cliente_nome: str
    data_compra: date
    observacao: str | None
    itens: list[ItemOut]
    pagamentos: list[PagamentoOut]
    total: Decimal
    total_pago: Decimal
    saldo: Decimal
