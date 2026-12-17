from datetime import datetime

from app.presentation.api.schemas import Dinheiro, SchemaBase


class RegistroRecente(SchemaBase):
    id: int
    cliente_id: int
    cliente_nome: str | None
    descricao_resumo: str
    data_compra: datetime
    valor_total: Dinheiro


class DashboardResposta(SchemaBase):
    total_a_receber: Dinheiro
    total_clientes: int
    total_compras: int
    registros_recentes: list[RegistroRecente]
