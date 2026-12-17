from sqlalchemy import select
from sqlalchemy.orm import Session

from app.domain.entities import Usuario
from app.domain.repositories import UsuarioRepository
from app.infrastructure.database.models import UsuarioModel


def _para_entidade(m: UsuarioModel) -> Usuario:
    return Usuario(
        id=m.id, nome=m.nome, email=m.email, senha_hash=m.senha_hash,
        criado_em=m.criado_em,
    )


class UsuarioRepositoryImpl(UsuarioRepository):
    def __init__(self, db: Session):
        self.db = db

    def adicionar(self, usuario: Usuario) -> Usuario:
        m = UsuarioModel(
            nome=usuario.nome, email=usuario.email, senha_hash=usuario.senha_hash
        )
        self.db.add(m)
        self.db.commit()
        return _para_entidade(m)

    def obter_por_id(self, usuario_id: int) -> Usuario | None:
        m = self.db.get(UsuarioModel, usuario_id)
        return _para_entidade(m) if m else None

    def obter_por_email(self, email: str) -> Usuario | None:
        m = self.db.scalar(select(UsuarioModel).where(UsuarioModel.email == email))
        return _para_entidade(m) if m else None
