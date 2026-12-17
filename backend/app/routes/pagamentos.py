from datetime import date

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import Cliente, Compra, Pagamento, Usuario
from ..schemas import PagamentoIn, PagamentoOut
from ..security import usuario_logado
from .compras import obter_compra

router = APIRouter(prefix="/pagamentos", tags=["Pagamentos"])


def obter_pagamento(db: Session, id: int, usuario: Usuario) -> Pagamento:
    pagamento = db.get(Pagamento, id)
    if not pagamento or pagamento.compra.cliente.usuario_id != usuario.id:
        raise HTTPException(404, "Pagamento não encontrado")
    return pagamento


def validar_saldo(compra: Compra, valor, anterior=0):
    if valor > compra.saldo + anterior:
        raise HTTPException(409, f"Valor maior que o saldo da compra (R$ {compra.saldo + anterior:.2f})")


@router.get("", response_model=list[PagamentoOut])
def listar(busca: str = "", cliente_id: int | None = None,
           inicio: date | None = None, fim: date | None = None,
           db: Session = Depends(get_db), usuario: Usuario = Depends(usuario_logado)):
    consulta = select(Pagamento).join(Compra).join(Cliente).where(
        Cliente.usuario_id == usuario.id, Cliente.nome.icontains(busca, autoescape=True))
    if cliente_id:
        consulta = consulta.where(Cliente.id == cliente_id)
    if inicio:
        consulta = consulta.where(Pagamento.data_pagamento >= inicio)
    if fim:
        consulta = consulta.where(Pagamento.data_pagamento <= fim)
    return db.scalars(consulta.order_by(Pagamento.data_pagamento.desc(), Pagamento.id.desc())).all()


@router.get("/{id}", response_model=PagamentoOut)
def buscar(id: int, db: Session = Depends(get_db), usuario: Usuario = Depends(usuario_logado)):
    return obter_pagamento(db, id, usuario)


@router.post("", response_model=PagamentoOut, status_code=201)
def cadastrar(dados: PagamentoIn, db: Session = Depends(get_db), usuario: Usuario = Depends(usuario_logado)):
    compra = obter_compra(db, dados.compra_id, usuario, travar=True)
    validar_saldo(compra, dados.valor_pago)
    pagamento = Pagamento(**dados.model_dump(exclude={"compra_id"}), compra=compra)
    db.add(pagamento)
    db.commit()
    return pagamento


@router.put("/{id}", response_model=PagamentoOut)
def editar(id: int, dados: PagamentoIn, db: Session = Depends(get_db), usuario: Usuario = Depends(usuario_logado)):
    pagamento = obter_pagamento(db, id, usuario)
    compra = obter_compra(db, dados.compra_id, usuario, travar=True)
    validar_saldo(compra, dados.valor_pago, pagamento.valor_pago if compra.id == pagamento.compra_id else 0)
    for campo, valor in dados.model_dump(exclude={"compra_id"}).items():
        setattr(pagamento, campo, valor)
    pagamento.compra = compra
    db.commit()
    return pagamento


@router.delete("/{id}", status_code=204)
def excluir(id: int, db: Session = Depends(get_db), usuario: Usuario = Depends(usuario_logado)):
    db.delete(obter_pagamento(db, id, usuario))
    db.commit()
