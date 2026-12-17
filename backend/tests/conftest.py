import os

# Deve ser definido antes de importar a aplicação: os testes usam SQLite em memória.
os.environ["DATABASE_URL"] = "sqlite://"
os.environ["JWT_SECRET_KEY"] = "chave-de-testes"

import pytest  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402

from app.infrastructure.database import models  # noqa: E402,F401
from app.infrastructure.database.base import Base  # noqa: E402
from app.infrastructure.database.connection import get_engine  # noqa: E402
from app.main import app  # noqa: E402


@pytest.fixture(autouse=True)
def banco_limpo():
    engine = get_engine()
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    yield


@pytest.fixture
def client() -> TestClient:
    return TestClient(app)


def criar_usuario_e_token(client: TestClient, email: str = "ana@loja.com") -> dict:
    client.post(
        "/auth/cadastro", json={"nome": "Ana", "email": email, "senha": "segredo123"}
    )
    resp = client.post("/auth/login", json={"email": email, "senha": "segredo123"})
    return {"Authorization": f"Bearer {resp.json()['access_token']}"}


@pytest.fixture
def auth(client) -> dict:
    return criar_usuario_e_token(client)


@pytest.fixture
def outro_auth(client) -> dict:
    return criar_usuario_e_token(client, "bia@loja.com")


def criar_cliente(client, auth, nome="Maria Silva", telefone="(84) 98765-4321") -> dict:
    resp = client.post(
        "/clientes", json={"nome": nome, "telefone": telefone}, headers=auth
    )
    assert resp.status_code == 201, resp.text
    return resp.json()


def criar_compra(client, auth, cliente_id, itens=None, data="2026-11-05") -> dict:
    itens = itens or [
        {"descricao": "Leite", "quantidade": 2, "valor_unitario": 5.0},
        {"descricao": "Pão", "quantidade": 1, "valor_unitario": 10.0},
    ]  # total R$ 20,00
    resp = client.post(
        "/compras",
        json={"cliente_id": cliente_id, "itens": itens, "data_compra": data},
        headers=auth,
    )
    assert resp.status_code == 201, resp.text
    return resp.json()
