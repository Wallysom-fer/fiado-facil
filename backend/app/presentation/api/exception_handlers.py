from fastapi import FastAPI, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.domain.exceptions import (
    ClienteComMovimentacoesError,
    CredenciaisInvalidasError,
    DadosInvalidosError,
    DominioError,
    EmailJaCadastradoError,
    NaoEncontradoError,
    PagamentoExcedeSaldoError,
)

STATUS_POR_ERRO: dict[type[DominioError], int] = {
    DadosInvalidosError: status.HTTP_422_UNPROCESSABLE_ENTITY,
    PagamentoExcedeSaldoError: status.HTTP_422_UNPROCESSABLE_ENTITY,
    NaoEncontradoError: status.HTTP_404_NOT_FOUND,
    EmailJaCadastradoError: status.HTTP_409_CONFLICT,
    ClienteComMovimentacoesError: status.HTTP_409_CONFLICT,
    CredenciaisInvalidasError: status.HTTP_401_UNAUTHORIZED,
}

NOMES_CAMPOS = {
    "nome": "nome",
    "email": "e-mail",
    "senha": "senha",
    "telefone": "telefone",
    "itens": "itens",
    "descricao": "descrição",
    "quantidade": "quantidade",
    "valor_unitario": "valor unitário",
    "valor_pago": "valor pago",
    "cliente_id": "cliente",
    "compra_id": "compra",
    "data_compra": "data da compra",
    "data_pagamento": "data do pagamento",
}


def _mensagem_validacao(erro: dict) -> str:
    campos = [str(p) for p in erro.get("loc", ()) if p not in ("body", "query", "path")]
    ultimo = next((c for c in reversed(campos) if not c.isdigit()), "")
    campo = NOMES_CAMPOS.get(ultimo, ultimo)
    return f"Campo '{campo}' inválido." if campo else "Dados inválidos."


def registrar_handlers(app: FastAPI) -> None:
    @app.exception_handler(DominioError)
    async def tratar_dominio(request: Request, exc: DominioError):
        codigo = next(
            (c for tipo, c in STATUS_POR_ERRO.items() if isinstance(exc, tipo)),
            status.HTTP_400_BAD_REQUEST,
        )
        headers = {"WWW-Authenticate": "Bearer"} if codigo == 401 else None
        return JSONResponse(
            status_code=codigo, content={"detail": exc.mensagem}, headers=headers
        )

    @app.exception_handler(RequestValidationError)
    async def tratar_validacao(request: Request, exc: RequestValidationError):
        erros = exc.errors()
        mensagens = list(dict.fromkeys(_mensagem_validacao(e) for e in erros))
        return JSONResponse(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            content={"detail": " ".join(mensagens), "erros": mensagens},
        )
