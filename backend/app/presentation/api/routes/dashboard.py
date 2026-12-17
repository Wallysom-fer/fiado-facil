from fastapi import APIRouter, Depends

from app.domain.entities import Usuario
from app.presentation.api import dependencies as deps
from app.presentation.api.schemas.dashboard_schema import DashboardResposta

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])


@router.get("", response_model=DashboardResposta)
def consultar(
    usuario: Usuario = Depends(deps.get_usuario_atual),
    caso_de_uso=Depends(deps.consultar_dashboard),
):
    """RF20-RF22: total a receber, contadores e registros recentes."""
    return DashboardResposta.model_validate(caso_de_uso.execute(usuario.id))
