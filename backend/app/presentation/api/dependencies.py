from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app.application.use_cases.auth.autenticar_usuario import AutenticarUsuario
from app.application.use_cases.auth.cadastrar_usuario import CadastrarUsuario
from app.application.use_cases.clientes.atualizar_cliente import AtualizarCliente
from app.application.use_cases.clientes.buscar_cliente import BuscarCliente
from app.application.use_cases.clientes.cadastrar_cliente import CadastrarCliente
from app.application.use_cases.clientes.consultar_historico_cliente import (
    ConsultarHistoricoCliente,
)
from app.application.use_cases.clientes.excluir_cliente import ExcluirCliente
from app.application.use_cases.clientes.listar_clientes import ListarClientes
from app.application.use_cases.compras.consultar_compra import ConsultarCompra
from app.application.use_cases.compras.listar_compras import ListarCompras
from app.application.use_cases.compras.registrar_compra import RegistrarCompra
from app.application.use_cases.dashboard.consultar_dashboard import ConsultarDashboard
from app.application.use_cases.pagamentos.listar_pagamentos import ListarPagamentos
from app.application.use_cases.pagamentos.registrar_pagamento import (
    RegistrarPagamento,
)
from app.domain.entities import Usuario
from app.domain.exceptions import CredenciaisInvalidasError
from app.infrastructure.database.connection import get_db
from app.infrastructure.repositories.cliente_repository_impl import (
    ClienteRepositoryImpl,
)
from app.infrastructure.repositories.compra_repository_impl import (
    CompraRepositoryImpl,
)
from app.infrastructure.repositories.pagamento_repository_impl import (
    PagamentoRepositoryImpl,
)
from app.infrastructure.repositories.usuario_repository_impl import (
    UsuarioRepositoryImpl,
)
from app.infrastructure.security.jwt_service import decodificar_token

bearer = HTTPBearer(auto_error=False, description="Token JWT obtido em /auth/login")


def get_usuario_atual(
    credenciais: HTTPAuthorizationCredentials | None = Depends(bearer),
    db: Session = Depends(get_db),
) -> Usuario:
    """RNF04/RN15: identifica o comerciante a partir do token JWT."""
    usuario_id = decodificar_token(credenciais.credentials) if credenciais else None
    usuario = UsuarioRepositoryImpl(db).obter_por_id(usuario_id) if usuario_id else None
    if not usuario:
        raise CredenciaisInvalidasError("Sessão inválida ou expirada. Entre novamente.")
    return usuario


# ---- Fábricas de casos de uso -------------------------------------------------

def _repos(db: Session):
    return (
        UsuarioRepositoryImpl(db),
        ClienteRepositoryImpl(db),
        CompraRepositoryImpl(db),
        PagamentoRepositoryImpl(db),
    )


def cadastrar_usuario(db: Session = Depends(get_db)) -> CadastrarUsuario:
    return CadastrarUsuario(_repos(db)[0])


def autenticar_usuario(db: Session = Depends(get_db)) -> AutenticarUsuario:
    return AutenticarUsuario(_repos(db)[0])


def cadastrar_cliente(db: Session = Depends(get_db)) -> CadastrarCliente:
    return CadastrarCliente(_repos(db)[1])


def listar_clientes(db: Session = Depends(get_db)) -> ListarClientes:
    return ListarClientes(_repos(db)[1])


def buscar_cliente(db: Session = Depends(get_db)) -> BuscarCliente:
    return BuscarCliente(_repos(db)[1])


def atualizar_cliente(db: Session = Depends(get_db)) -> AtualizarCliente:
    return AtualizarCliente(_repos(db)[1])


def excluir_cliente(db: Session = Depends(get_db)) -> ExcluirCliente:
    return ExcluirCliente(_repos(db)[1])


def consultar_historico_cliente(
    db: Session = Depends(get_db),
) -> ConsultarHistoricoCliente:
    _, clientes, compras, pagamentos = _repos(db)
    return ConsultarHistoricoCliente(clientes, compras, pagamentos)


def registrar_compra(db: Session = Depends(get_db)) -> RegistrarCompra:
    _, clientes, compras, _ = _repos(db)
    return RegistrarCompra(compras, clientes)


def listar_compras(db: Session = Depends(get_db)) -> ListarCompras:
    _, clientes, compras, _ = _repos(db)
    return ListarCompras(compras, clientes)


def consultar_compra(db: Session = Depends(get_db)) -> ConsultarCompra:
    return ConsultarCompra(_repos(db)[2])


def registrar_pagamento(db: Session = Depends(get_db)) -> RegistrarPagamento:
    _, _, compras, pagamentos = _repos(db)
    return RegistrarPagamento(compras, pagamentos)


def listar_pagamentos(db: Session = Depends(get_db)) -> ListarPagamentos:
    _, clientes, _, pagamentos = _repos(db)
    return ListarPagamentos(pagamentos, clientes)


def consultar_dashboard(db: Session = Depends(get_db)) -> ConsultarDashboard:
    _, clientes, compras, _ = _repos(db)
    return ConsultarDashboard(clientes, compras)
