from fastapi import APIRouter, Depends, Query, Response, status

from app.domain.entities import Usuario
from app.presentation.api import dependencies as deps
from app.presentation.api.schemas.cliente_schema import (
    ClienteRequest,
    ClienteResposta,
    MovimentoResposta,
)
from app.presentation.api.schemas.compra_schema import CompraResposta
from app.presentation.api.schemas.pagamento_schema import PagamentoResposta

router = APIRouter(prefix="/clientes", tags=["Clientes"])


@router.post("", response_model=ClienteResposta, status_code=status.HTTP_201_CREATED)
def cadastrar(
    dados: ClienteRequest,
    usuario: Usuario = Depends(deps.get_usuario_atual),
    caso_de_uso=Depends(deps.cadastrar_cliente),
):
    """RF04: cadastra um cliente."""
    cliente = caso_de_uso.execute(
        usuario.id, dados.nome, dados.telefone, dados.observacao
    )
    return ClienteResposta.model_validate(cliente)


@router.get("", response_model=list[ClienteResposta])
def listar(
    busca: str | None = Query(None, description="Pesquisa pelo nome (RF06)"),
    usuario: Usuario = Depends(deps.get_usuario_atual),
    caso_de_uso=Depends(deps.listar_clientes),
):
    """RF05/RF06: lista e pesquisa clientes."""
    return [ClienteResposta.model_validate(c) for c in caso_de_uso.execute(usuario.id, busca)]


@router.get("/{cliente_id}", response_model=ClienteResposta)
def consultar(
    cliente_id: int,
    usuario: Usuario = Depends(deps.get_usuario_atual),
    caso_de_uso=Depends(deps.buscar_cliente),
):
    """RF07/RF19: dados cadastrais e saldo devedor."""
    return ClienteResposta.model_validate(caso_de_uso.execute(usuario.id, cliente_id))


@router.put("/{cliente_id}", response_model=ClienteResposta)
def atualizar(
    cliente_id: int,
    dados: ClienteRequest,
    usuario: Usuario = Depends(deps.get_usuario_atual),
    caso_de_uso=Depends(deps.atualizar_cliente),
):
    """RF08: atualiza os dados do cliente."""
    cliente = caso_de_uso.execute(
        usuario.id, cliente_id, dados.nome, dados.telefone, dados.observacao
    )
    return ClienteResposta.model_validate(cliente)


@router.delete("/{cliente_id}", status_code=status.HTTP_204_NO_CONTENT)
def excluir(
    cliente_id: int,
    usuario: Usuario = Depends(deps.get_usuario_atual),
    caso_de_uso=Depends(deps.excluir_cliente),
):
    """RF09/RN16: exclui cliente sem movimentações."""
    caso_de_uso.execute(usuario.id, cliente_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.get("/{cliente_id}/historico", response_model=list[MovimentoResposta])
def historico(
    cliente_id: int,
    usuario: Usuario = Depends(deps.get_usuario_atual),
    caso_de_uso=Depends(deps.consultar_historico_cliente),
):
    """RF18: compras e pagamentos do cliente, por data."""
    movimentos = caso_de_uso.execute(usuario.id, cliente_id)
    return [MovimentoResposta.model_validate(m) for m in movimentos]


@router.get("/{cliente_id}/compras", response_model=list[CompraResposta])
def compras_do_cliente(
    cliente_id: int,
    usuario: Usuario = Depends(deps.get_usuario_atual),
    caso_de_uso=Depends(deps.listar_compras),
):
    """RF13: compras do cliente."""
    compras = caso_de_uso.execute(usuario.id, cliente_id)
    return [CompraResposta.model_validate(c) for c in compras]


@router.get("/{cliente_id}/pagamentos", response_model=list[PagamentoResposta])
def pagamentos_do_cliente(
    cliente_id: int,
    usuario: Usuario = Depends(deps.get_usuario_atual),
    caso_de_uso=Depends(deps.listar_pagamentos),
):
    """RF16: pagamentos do cliente."""
    pagamentos = caso_de_uso.execute(usuario.id, cliente_id)
    return [PagamentoResposta.model_validate(p) for p in pagamentos]
