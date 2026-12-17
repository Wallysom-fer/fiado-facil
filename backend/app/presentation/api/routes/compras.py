from fastapi import APIRouter, Depends, Query, status

from app.domain.entities import Usuario
from app.presentation.api import dependencies as deps
from app.presentation.api.schemas.compra_schema import CompraRequest, CompraResposta

router = APIRouter(prefix="/compras", tags=["Compras"])


@router.post("", response_model=CompraResposta, status_code=status.HTTP_201_CREATED)
def registrar(
    dados: CompraRequest,
    usuario: Usuario = Depends(deps.get_usuario_atual),
    caso_de_uso=Depends(deps.registrar_compra),
):
    """RF10: registra uma compra fiada com um ou mais itens."""
    compra = caso_de_uso.execute(
        usuario.id,
        dados.cliente_id,
        [i.model_dump() for i in dados.itens],
        dados.data_compra,
        dados.observacao,
    )
    return CompraResposta.model_validate(compra)


@router.get("", response_model=list[CompraResposta])
def listar(
    cliente_id: int | None = Query(None),
    usuario: Usuario = Depends(deps.get_usuario_atual),
    caso_de_uso=Depends(deps.listar_compras),
):
    """RF11: lista as compras (opcionalmente de um cliente)."""
    compras = caso_de_uso.execute(usuario.id, cliente_id)
    return [CompraResposta.model_validate(c) for c in compras]


@router.get("/{compra_id}", response_model=CompraResposta)
def consultar(
    compra_id: int,
    usuario: Usuario = Depends(deps.get_usuario_atual),
    caso_de_uso=Depends(deps.consultar_compra),
):
    """RF12: detalhes, pagamentos e saldo restante da compra."""
    return CompraResposta.model_validate(caso_de_uso.execute(usuario.id, compra_id))
