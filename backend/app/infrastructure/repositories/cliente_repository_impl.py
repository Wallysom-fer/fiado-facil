from decimal import Decimal

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.domain.entities import Cliente
from app.domain.repositories import ClienteRepository
from app.infrastructure.database.models import (
    ClienteModel,
    CompraModel,
    ItemCompraModel,
    PagamentoModel,
)

ZERO = Decimal("0.00")


def _dec(valor) -> Decimal:
    """Converte o resultado de SUM() (Decimal, ou float no SQLite) em centavos."""
    return Decimal(str(valor or 0)).quantize(ZERO)


def _para_entidade(m: ClienteModel, saldo: Decimal = ZERO) -> Cliente:
    return Cliente(
        id=m.id,
        usuario_id=m.usuario_id,
        nome=m.nome,
        telefone=m.telefone,
        observacao=m.observacao,
        criado_em=m.criado_em,
        atualizado_em=m.atualizado_em,
        saldo_devedor=saldo,
    )


class ClienteRepositoryImpl(ClienteRepository):
    def __init__(self, db: Session):
        self.db = db

    def _saldos(self, usuario_id: int) -> dict[int, Decimal]:
        """Saldo devedor por cliente (RN13) calculado no banco."""
        comprado = dict(
            self.db.execute(
                select(
                    CompraModel.cliente_id,
                    func.sum(ItemCompraModel.quantidade * ItemCompraModel.valor_unitario),
                )
                .join(ItemCompraModel, ItemCompraModel.compra_id == CompraModel.id)
                .join(ClienteModel, ClienteModel.id == CompraModel.cliente_id)
                .where(ClienteModel.usuario_id == usuario_id)
                .group_by(CompraModel.cliente_id)
            ).all()
        )
        pago = dict(
            self.db.execute(
                select(CompraModel.cliente_id, func.sum(PagamentoModel.valor_pago))
                .join(PagamentoModel, PagamentoModel.compra_id == CompraModel.id)
                .join(ClienteModel, ClienteModel.id == CompraModel.cliente_id)
                .where(ClienteModel.usuario_id == usuario_id)
                .group_by(CompraModel.cliente_id)
            ).all()
        )
        return {
            cid: _dec(total) - _dec(pago.get(cid))
            for cid, total in comprado.items()
        }

    def adicionar(self, cliente: Cliente) -> Cliente:
        m = ClienteModel(
            usuario_id=cliente.usuario_id,
            nome=cliente.nome,
            telefone=cliente.telefone,
            observacao=cliente.observacao,
        )
        self.db.add(m)
        self.db.commit()
        return _para_entidade(m)

    def obter(self, usuario_id: int, cliente_id: int) -> Cliente | None:
        m = self.db.scalar(
            select(ClienteModel).where(
                ClienteModel.id == cliente_id, ClienteModel.usuario_id == usuario_id
            )
        )
        if not m:
            return None
        return _para_entidade(m, self._saldos(usuario_id).get(m.id, ZERO))

    def listar(self, usuario_id: int, busca: str | None = None) -> list[Cliente]:
        consulta = select(ClienteModel).where(ClienteModel.usuario_id == usuario_id)
        if busca and busca.strip():
            consulta = consulta.where(
                func.lower(ClienteModel.nome).like(f"%{busca.strip().lower()}%")
            )
        modelos = self.db.scalars(consulta.order_by(func.lower(ClienteModel.nome)))
        saldos = self._saldos(usuario_id)
        return [_para_entidade(m, saldos.get(m.id, ZERO)) for m in modelos]

    def atualizar(self, cliente: Cliente) -> Cliente:
        m = self.db.get(ClienteModel, cliente.id)
        m.nome = cliente.nome
        m.telefone = cliente.telefone
        m.observacao = cliente.observacao
        self.db.commit()
        return _para_entidade(m, cliente.saldo_devedor)

    def excluir(self, cliente: Cliente) -> None:
        m = self.db.get(ClienteModel, cliente.id)
        self.db.delete(m)
        self.db.commit()

    def possui_movimentacoes(self, cliente_id: int) -> bool:
        return (
            self.db.scalar(
                select(func.count(CompraModel.id)).where(
                    CompraModel.cliente_id == cliente_id
                )
            )
            or 0
        ) > 0

    def contar(self, usuario_id: int) -> int:
        return (
            self.db.scalar(
                select(func.count(ClienteModel.id)).where(
                    ClienteModel.usuario_id == usuario_id
                )
            )
            or 0
        )
