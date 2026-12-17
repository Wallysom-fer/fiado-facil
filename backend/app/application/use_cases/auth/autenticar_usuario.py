from app.domain.entities import Usuario
from app.domain.exceptions import CredenciaisInvalidasError
from app.domain.repositories import UsuarioRepository
from app.infrastructure.security.jwt_service import criar_token_acesso
from app.infrastructure.security.password_hasher import verificar_senha


class AutenticarUsuario:
    """RF02: valida e-mail e senha e emite o token JWT (RNF04)."""

    def __init__(self, usuarios: UsuarioRepository):
        self.usuarios = usuarios

    def execute(self, email: str, senha: str) -> tuple[Usuario, str]:
        usuario = self.usuarios.obter_por_email(email.strip().lower())
        if not usuario or not verificar_senha(senha, usuario.senha_hash):
            raise CredenciaisInvalidasError("E-mail ou senha incorretos.")
        return usuario, criar_token_acesso(usuario.id)
