from fastapi import APIRouter, Depends, Query, status

from app.domain.entities import Usuario
from app.presentation.api import dependencies as deps
from app.presentation.api.schemas.pagamento_schema import (
    PagamentoRequest,
    PagamentoResposta,
)

router = APIRouter(prefix="/pagamentos", tags=["Pagamentos"])


@router.post(
    "", response_model=PagamentoResposta, status_code=status.HTTP_201_CREATED
)
def registrar(
    dados: PagamentoRequest,
    usuario: Usuario = Depends(deps.get_usuario_atual),
    caso_de_uso=Depends(deps.registrar_pagamento),
):
    """RF14/RF17: registra um pagamento de uma compra (201 = sucesso)."""
    pagamento = caso_de_uso.execute(
        usuario.id,
        dados.compra_id,
        dados.valor_pago,
        dados.data_pagamento,
        dados.observacao,
    )
    return PagamentoResposta.model_validate(pagamento)


@router.get("", response_model=list[PagamentoResposta])
def listar(
    cliente_id: int | None = Query(None),
    usuario: Usuario = Depends(deps.get_usuario_atual),
    caso_de_uso=Depends(deps.listar_pagamentos),
):
    """RF15: lista os pagamentos (opcionalmente de um cliente)."""
    pagamentos = caso_de_uso.execute(usuario.id, cliente_id)
    return [PagamentoResposta.model_validate(p) for p in pagamentos]
