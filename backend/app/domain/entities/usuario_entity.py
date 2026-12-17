from dataclasses import dataclass
from datetime import datetime


@dataclass
class Usuario:
    nome: str
    email: str
    senha_hash: str
    id: int | None = None
    criado_em: datetime | None = None
