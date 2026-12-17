from datetime import datetime
from decimal import Decimal
from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field, PlainSerializer

# Valores monetários trafegam como número no JSON, mas são Decimal internamente
# (RNF08), evitando erros de ponto flutuante nos cálculos.
Dinheiro = Annotated[
    Decimal, PlainSerializer(float, return_type=float, when_used="json")
]
ValorPositivo = Annotated[Decimal, Field(gt=0, max_digits=10, decimal_places=2)]


class SchemaBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)


def sem_fuso(valor: datetime | None) -> datetime | None:
    """O banco guarda datas sem fuso; descarta o fuso se vier no JSON."""
    return valor.replace(tzinfo=None) if valor and valor.tzinfo else valor
