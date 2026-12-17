from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.domain.entities import Pagamento
from app.domain.repositories import PagamentoRepository
from app.infrastructure.database.models import (
    ClienteModel,
    CompraModel,
    PagamentoModel,
)


def _para_entidade(m: PagamentoModel) -> Pagamento:
    cliente = m.compra.cliente if m.compra else None
    return Pagamento(
        id=m.id,
        compra_id=m.compra_id,
        valor_pago=m.valor_pago,
        data_pagamento=m.data_pagamento,
        observacao=m.observacao,
        criado_em=m.criado_em,
        cliente_id=cliente.id if cliente else None,
        cliente_nome=cliente.nome if cliente else None,
    )


class PagamentoRepositoryImpl(PagamentoRepository):
    def __init__(self, db: Session):
        self.db = db

    def adicionar(self, pagamento: Pagamento) -> Pagamento:
        m = PagamentoModel(
            compra_id=pagamento.compra_id,
            valor_pago=pagamento.valor_pago,
            data_pagamento=pagamento.data_pagamento,
            observacao=pagamento.observacao,
        )
        self.db.add(m)
        self.db.commit()
        self.db.refresh(m)
        return _para_entidade(m)

    def listar(
        self, usuario_id: int, cliente_id: int | None = None
    ) -> list[Pagamento]:
        consulta = (
            select(PagamentoModel)
            .options(
                selectinload(PagamentoModel.compra).selectinload(CompraModel.cliente)
            )
            .join(CompraModel, CompraModel.id == PagamentoModel.compra_id)
            .join(ClienteModel, ClienteModel.id == CompraModel.cliente_id)
            .where(ClienteModel.usuario_id == usuario_id)
            .order_by(PagamentoModel.data_pagamento.desc(), PagamentoModel.id.desc())
        )
        if cliente_id is not None:
            consulta = consulta.where(CompraModel.cliente_id == cliente_id)
        return [_para_entidade(m) for m in self.db.scalars(consulta)]
