from fastapi import APIRouter, Depends, status

from app.application.use_cases.auth.autenticar_usuario import AutenticarUsuario
from app.application.use_cases.auth.cadastrar_usuario import CadastrarUsuario
from app.domain.entities import Usuario
from app.presentation.api import dependencies as deps
from app.presentation.api.schemas.auth_schema import (
    CadastroRequest,
    LoginRequest,
    TokenResposta,
    UsuarioResposta,
)

router = APIRouter(prefix="/auth", tags=["Autenticação"])


@router.post(
    "/cadastro", response_model=UsuarioResposta, status_code=status.HTTP_201_CREATED
)
def cadastrar(
    dados: CadastroRequest,
    caso_de_uso: CadastrarUsuario = Depends(deps.cadastrar_usuario),
):
    """RF01: cadastra um novo comerciante."""
    return UsuarioResposta.model_validate(
        caso_de_uso.execute(dados.nome, dados.email, dados.senha)
    )


@router.post("/login", response_model=TokenResposta)
def entrar(
    dados: LoginRequest,
    caso_de_uso: AutenticarUsuario = Depends(deps.autenticar_usuario),
):
    """RF02: autentica o comerciante e devolve o token JWT."""
    usuario, token = caso_de_uso.execute(dados.email, dados.senha)
    return TokenResposta(access_token=token, usuario=UsuarioResposta.model_validate(usuario))


@router.get("/me", response_model=UsuarioResposta)
def perfil(usuario: Usuario = Depends(deps.get_usuario_atual)):
    """Dados do comerciante autenticado."""
    return UsuarioResposta.model_validate(usuario)
