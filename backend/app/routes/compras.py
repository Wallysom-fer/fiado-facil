from typing import Literal

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import Cliente, Compra, ItemCompra, Usuario
from ..schemas import CompraIn, CompraOut
from ..security import usuario_logado
from .clientes import obter_cliente

router = APIRouter(prefix="/compras", tags=["Compras"])


def obter_compra(db: Session, id: int, usuario: Usuario, travar: bool = False) -> Compra:
    # "travar" impede que dois pagamentos simultâneos ultrapassem o total
    compra = db.get(Compra, id, with_for_update=travar)
    if not compra or compra.cliente.usuario_id != usuario.id:
        raise HTTPException(404, "Compra não encontrada")
    return compra


@router.get("", response_model=list[CompraOut])
def listar(busca: str = "", cliente_id: int | None = None,
           situacao: Literal["aberta", "paga"] | None = None,
           db: Session = Depends(get_db), usuario: Usuario = Depends(usuario_logado)):
    consulta = select(Compra).join(Cliente).where(Cliente.usuario_id == usuario.id)
    if cliente_id:
        consulta = consulta.where(Compra.cliente_id == cliente_id)
    if busca:
        consulta = consulta.where(
            Cliente.nome.icontains(busca, autoescape=True)
            | Compra.itens.any(ItemCompra.descricao.icontains(busca, autoescape=True)))
    compras = db.scalars(consulta.order_by(Compra.data_compra.desc(), Compra.id.desc())).all()
    if situacao:
        compras = [c for c in compras if (c.saldo > 0) == (situacao == "aberta")]
    return compras


@router.get("/{id}", response_model=CompraOut)
def buscar(id: int, db: Session = Depends(get_db), usuario: Usuario = Depends(usuario_logado)):
    return obter_compra(db, id, usuario)


@router.post("", response_model=CompraOut, status_code=201)
def cadastrar(dados: CompraIn, db: Session = Depends(get_db), usuario: Usuario = Depends(usuario_logado)):
    cliente = obter_cliente(db, dados.cliente_id, usuario)
    compra = Compra(cliente=cliente, data_compra=dados.data_compra, observacao=dados.observacao,
                    itens=[ItemCompra(**i.model_dump()) for i in dados.itens])
    db.add(compra)
    db.commit()
    return compra


@router.put("/{id}", response_model=CompraOut)
def editar(id: int, dados: CompraIn, db: Session = Depends(get_db), usuario: Usuario = Depends(usuario_logado)):
    compra = obter_compra(db, id, usuario, travar=True)
    cliente = obter_cliente(db, dados.cliente_id, usuario)
    if compra.pagamentos and cliente.id != compra.cliente_id:
        raise HTTPException(409, "Não é possível trocar o cliente de uma compra com pagamentos")
    if sum(i.quantidade * i.valor_unitario for i in dados.itens) < compra.total_pago:
        raise HTTPException(409, "O total não pode ser menor que o valor já pago")
    compra.cliente = cliente
    compra.data_compra = dados.data_compra
    compra.observacao = dados.observacao
    compra.itens = [ItemCompra(**i.model_dump()) for i in dados.itens]
    db.commit()
    return compra


@router.delete("/{id}", status_code=204)
def excluir(id: int, db: Session = Depends(get_db), usuario: Usuario = Depends(usuario_logado)):
    compra = obter_compra(db, id, usuario, travar=True)
    if compra.pagamentos:
        raise HTTPException(409, "Exclua os pagamentos antes de excluir a compra")
    db.delete(compra)
    db.commit()
