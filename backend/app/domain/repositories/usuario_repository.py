from abc import ABC, abstractmethod

from app.domain.entities import Usuario


class UsuarioRepository(ABC):
    @abstractmethod
    def adicionar(self, usuario: Usuario) -> Usuario: ...

    @abstractmethod
    def obter_por_id(self, usuario_id: int) -> Usuario | None: ...

    @abstractmethod
    def obter_por_email(self, email: str) -> Usuario | None: ...
