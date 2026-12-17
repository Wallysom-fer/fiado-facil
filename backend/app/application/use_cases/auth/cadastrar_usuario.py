from app.domain.entities import Usuario
from app.domain.exceptions import DadosInvalidosError, EmailJaCadastradoError
from app.domain.repositories import UsuarioRepository
from app.infrastructure.security.password_hasher import gerar_hash


class CadastrarUsuario:
    """RF01: cadastra um comerciante com nome, e-mail e senha."""

    def __init__(self, usuarios: UsuarioRepository):
        self.usuarios = usuarios

    def execute(self, nome: str, email: str, senha: str) -> Usuario:
        nome = nome.strip()
        email = email.strip().lower()
        if not nome:
            raise DadosInvalidosError("Informe o nome.")
        if len(senha) < 6:
            raise DadosInvalidosError("A senha deve ter pelo menos 6 caracteres.")
        if len(senha.encode("utf-8")) > 72:  # limite do bcrypt
            raise DadosInvalidosError("A senha deve ter no máximo 72 caracteres.")
        if self.usuarios.obter_por_email(email):
            raise EmailJaCadastradoError("Já existe uma conta com este e-mail.")
        return self.usuarios.adicionar(
            Usuario(nome=nome, email=email, senha_hash=gerar_hash(senha))
        )
