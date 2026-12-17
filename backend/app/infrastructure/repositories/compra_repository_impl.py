from decimal import Decimal

from sqlalchemy import func, select
from sqlalchemy.orm import Session, selectinload

from app.domain.entities import Compra, ItemCompra, Pagamento
from app.domain.repositories import CompraRepository
from app.infrastructure.database.models import (
    ClienteModel,
    CompraModel,
    ItemCompraModel,
    PagamentoModel,
)

ZERO = Decimal("0.00")


def _para_entidade(m: CompraModel) -> Compra:
    return Compra(
        id=m.id,
        cliente_id=m.cliente_id,
        cliente_nome=m.cliente.nome if m.cliente else None,
        data_compra=m.data_compra,
        observacao=m.observacao,
        criado_em=m.criado_em,
        itens=[
            ItemCompra(
                id=i.id,
                compra_id=i.compra_id,
                descricao=i.descricao,
                quantidade=i.quantidade,
                valor_unitario=i.valor_unitario,
            )
            for i in m.itens
        ],
        pagamentos=[
            Pagamento(
                id=p.id,
                compra_id=p.compra_id,
                valor_pago=p.valor_pago,
                data_pagamento=p.data_pagamento,
                observacao=p.observacao,
                criado_em=p.criado_em,
                cliente_id=m.cliente_id,
                cliente_nome=m.cliente.nome if m.cliente else None,
            )
            for p in m.pagamentos
        ],
    )


class CompraRepositoryImpl(CompraRepository):
    def __init__(self, db: Session):
        self.db = db

    def _base(self):
        return select(CompraModel).options(
            selectinload(CompraModel.itens),
            selectinload(CompraModel.pagamentos),
            selectinload(CompraModel.cliente),
        )

    def adicionar(self, compra: Compra) -> Compra:
        m = CompraModel(
            cliente_id=compra.cliente_id,
            data_compra=compra.data_compra,
            observacao=compra.observacao,
            itens=[
                ItemCompraModel(
                    descricao=i.descricao,
                    quantidade=i.quantidade,
                    valor_unitario=i.valor_unitario,
                )
                for i in compra.itens
            ],
        )
        self.db.add(m)
        self.db.commit()
        self.db.refresh(m)
        return _para_entidade(m)

    def obter(
        self, usuario_id: int, compra_id: int, bloquear: bool = False
    ) -> Compra | None:
        consulta = (
            self._base()
            .join(ClienteModel, ClienteModel.id == CompraModel.cliente_id)
            .where(CompraModel.id == compra_id, ClienteModel.usuario_id == usuario_id)
        )
        if bloquear:
            # Trava apenas a linha da compra; ignorado por bancos sem suporte.
            consulta = consulta.with_for_update(of=CompraModel)
        m = self.db.scalar(consulta)
        return _para_entidade(m) if m else None

    def listar(
        self,
        usuario_id: int,
        cliente_id: int | None = None,
        limite: int | None = None,
    ) -> list[Compra]:
        consulta = (
            self._base()
            .join(ClienteModel, ClienteModel.id == CompraModel.cliente_id)
            .where(ClienteModel.usuario_id == usuario_id)
            .order_by(CompraModel.data_compra.desc(), CompraModel.id.desc())
        )
        if cliente_id is not None:
            consulta = consulta.where(CompraModel.cliente_id == cliente_id)
        if limite:
            consulta = consulta.limit(limite)
        return [_para_entidade(m) for m in self.db.scalars(consulta)]

    def contar(self, usuario_id: int) -> int:
        return (
            self.db.scalar(
                select(func.count(CompraModel.id))
                .join(ClienteModel, ClienteModel.id == CompraModel.cliente_id)
                .where(ClienteModel.usuario_id == usuario_id)
            )
            or 0
        )

    def total_a_receber(self, usuario_id: int) -> Decimal:
        """RN14: total comprado menos total pago, calculado no banco."""
        comprado = self.db.scalar(
            select(func.sum(ItemCompraModel.quantidade * ItemCompraModel.valor_unitario))
            .join(CompraModel, CompraModel.id == ItemCompraModel.compra_id)
            .join(ClienteModel, ClienteModel.id == CompraModel.cliente_id)
            .where(ClienteModel.usuario_id == usuario_id)
        )
        pago = self.db.scalar(
            select(func.sum(PagamentoModel.valor_pago))
            .join(CompraModel, CompraModel.id == PagamentoModel.compra_id)
            .join(ClienteModel, ClienteModel.id == CompraModel.cliente_id)
            .where(ClienteModel.usuario_id == usuario_id)
        )
        return (
            Decimal(str(comprado or 0)).quantize(ZERO)
            - Decimal(str(pago or 0)).quantize(ZERO)
        )
