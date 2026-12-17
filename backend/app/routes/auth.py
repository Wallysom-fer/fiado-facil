from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import Usuario
from ..schemas import LoginIn, UsuarioIn, UsuarioOut
from ..security import gerar_hash, gerar_token, senha_confere, usuario_logado

router = APIRouter(prefix="/auth", tags=["Autenticação"])


def por_email(db, email):
    return db.scalar(select(Usuario).where(Usuario.email == email.lower()))


@router.post("/cadastro", response_model=UsuarioOut, status_code=201)
def cadastrar(dados: UsuarioIn, db: Session = Depends(get_db)):
    if por_email(db, dados.email):
        raise HTTPException(409, "E-mail já cadastrado")
    usuario = Usuario(nome=dados.nome, email=dados.email.lower(), senha_hash=gerar_hash(dados.senha))
    db.add(usuario)
    db.commit()
    return usuario


@router.post("/login")
def login(dados: LoginIn, db: Session = Depends(get_db)):
    usuario = por_email(db, dados.email)
    if not usuario or not senha_confere(dados.senha, usuario.senha_hash):
        raise HTTPException(401, "E-mail ou senha inválidos")
    return {"access_token": gerar_token(usuario.id), "token_type": "bearer"}


@router.get("/eu", response_model=UsuarioOut)
def eu(usuario: Usuario = Depends(usuario_logado)):
    return usuario
