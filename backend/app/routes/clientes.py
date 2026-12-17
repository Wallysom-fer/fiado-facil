from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import Cliente, Usuario
from ..schemas import ClienteIn, ClienteOut
from ..security import usuario_logado

router = APIRouter(prefix="/clientes", tags=["Clientes"])


def obter_cliente(db: Session, id: int, usuario: Usuario) -> Cliente:
    cliente = db.get(Cliente, id)
    if not cliente or cliente.usuario_id != usuario.id:
        raise HTTPException(404, "Cliente não encontrado")
    return cliente


@router.get("", response_model=list[ClienteOut])
def listar(busca: str = "", com_divida: bool = False,
           db: Session = Depends(get_db), usuario: Usuario = Depends(usuario_logado)):
    consulta = select(Cliente).where(
        Cliente.usuario_id == usuario.id, Cliente.nome.icontains(busca, autoescape=True)
    ).order_by(Cliente.nome)
    clientes = db.scalars(consulta).all()
    return [c for c in clientes if c.saldo_devedor > 0] if com_divida else clientes


@router.get("/{id}", response_model=ClienteOut)
def buscar(id: int, db: Session = Depends(get_db), usuario: Usuario = Depends(usuario_logado)):
    return obter_cliente(db, id, usuario)


@router.post("", response_model=ClienteOut, status_code=201)
def cadastrar(dados: ClienteIn, db: Session = Depends(get_db), usuario: Usuario = Depends(usuario_logado)):
    cliente = Cliente(**dados.model_dump(), usuario_id=usuario.id)
    db.add(cliente)
    db.commit()
    return cliente


@router.put("/{id}", response_model=ClienteOut)
def editar(id: int, dados: ClienteIn, db: Session = Depends(get_db), usuario: Usuario = Depends(usuario_logado)):
    cliente = obter_cliente(db, id, usuario)
    for campo, valor in dados.model_dump().items():
        setattr(cliente, campo, valor)
    db.commit()
    return cliente


@router.delete("/{id}", status_code=204)
def excluir(id: int, db: Session = Depends(get_db), usuario: Usuario = Depends(usuario_logado)):
    cliente = obter_cliente(db, id, usuario)
    if cliente.compras:
        raise HTTPException(409, "Cliente com compras registradas não pode ser excluído")
    db.delete(cliente)
    db.commit()
