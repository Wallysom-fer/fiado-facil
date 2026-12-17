from fastapi.testclient import TestClient
from sqlalchemy import text

from app.database import engine
from app.main import app

api = TestClient(app)


def entrar(email):
    api.post("/auth/cadastro", json={"nome": "Teste", "email": email, "senha": "segredo123"})
    token = api.post("/auth/login", json={"email": email, "senha": "segredo123"}).json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


def test_fluxo_completo():
    # apaga os dados: use somente um banco de testes
    assert engine.url.database.endswith("_teste")
    with engine.begin() as c:
        c.execute(text("TRUNCATE usuarios RESTART IDENTITY CASCADE"))
    h, outro = entrar("a@teste.com"), entrar("b@teste.com")
    with engine.connect() as c:
        assert c.scalar(text("SELECT senha_hash FROM usuarios LIMIT 1")).startswith("$2b$")
    assert api.post("/auth/login", json={"email": "a@teste.com", "senha": "errada"}).status_code == 401

    for rota in ("/clientes", "/compras", "/pagamentos"):
        assert api.post(rota, json={}).status_code == 401
        assert api.put(f"{rota}/1", json={}).status_code == 401
        assert api.delete(f"{rota}/1").status_code == 401
    assert api.get("/clientes", headers={"Authorization": "Bearer falso"}).status_code == 401

    cli = api.post("/clientes", headers=h, json={"nome": "Maria Silva"}).json()
    assert api.put(f"/clientes/{cli['id']}", headers=h, json={"nome": "Maria S."}).status_code == 200
    assert len(api.get("/clientes?busca=mar", headers=h).json()) == 1
    assert api.get(f"/clientes/{cli['id']}", headers=outro).status_code == 404

    dados = {"cliente_id": cli["id"], "data_compra": "2026-12-01",
             "itens": [{"descricao": "Leite", "quantidade": 2, "valor_unitario": "40.00"}]}
    compra = api.post("/compras", headers=h, json=dados).json()
    assert compra["total"] == "80.00"
    assert api.put(f"/compras/{compra['id']}", headers=h, json=dados).status_code == 200
    assert api.get(f"/compras/{compra['id']}", headers=h).status_code == 200
    assert len(api.get("/compras?busca=leite&situacao=aberta", headers=h).json()) == 1

    pag = {"compra_id": compra["id"], "valor_pago": "30.00", "data_pagamento": "2026-12-02"}
    p = api.post("/pagamentos", headers=h, json=pag).json()
    assert api.post("/pagamentos", headers=h, json={**pag, "valor_pago": "51.00"}).status_code == 409
    assert api.put(f"/pagamentos/{p['id']}", headers=h, json={**pag, "valor_pago": "80.00"}).status_code == 200
    assert api.get(f"/pagamentos/{p['id']}", headers=h).json()["valor_pago"] == "80.00"
    assert len(api.get("/pagamentos?inicio=2026-12-02", headers=h).json()) == 1
    assert api.get("/dashboard", headers=h).json()["total_a_receber"] == "0.00"

    assert api.delete(f"/compras/{compra['id']}", headers=h).status_code == 409
    assert api.delete(f"/clientes/{cli['id']}", headers=h).status_code == 409
    for rota, i in (("pagamentos", p["id"]), ("compras", compra["id"]), ("clientes", cli["id"])):
        assert api.delete(f"/{rota}/{i}", headers=h).status_code == 204
        assert api.get(f"/{rota}/{i}", headers=h).status_code == 404
    assert api.get("/docs").status_code == 200
