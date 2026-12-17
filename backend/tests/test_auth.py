from tests.conftest import criar_usuario_e_token


def test_cadastro_retorna_usuario_sem_senha(client):
    resp = client.post(
        "/auth/cadastro",
        json={"nome": "Ana", "email": "Ana@Loja.com", "senha": "segredo123"},
    )
    assert resp.status_code == 201
    corpo = resp.json()
    assert corpo["email"] == "ana@loja.com"
    assert "senha" not in corpo and "senha_hash" not in corpo


def test_cadastro_com_email_repetido_retorna_409(client):
    dados = {"nome": "Ana", "email": "ana@loja.com", "senha": "segredo123"}
    client.post("/auth/cadastro", json=dados)
    assert client.post("/auth/cadastro", json=dados).status_code == 409


def test_cadastro_valida_email_e_senha(client):
    r1 = client.post("/auth/cadastro", json={"nome": "A", "email": "x", "senha": "123456"})
    r2 = client.post(
        "/auth/cadastro", json={"nome": "A", "email": "a@b.com", "senha": "123"}
    )
    assert r1.status_code == 422 and r2.status_code == 422


def test_login_correto_devolve_token(client):
    client.post(
        "/auth/cadastro",
        json={"nome": "Ana", "email": "ana@loja.com", "senha": "segredo123"},
    )
    resp = client.post(
        "/auth/login", json={"email": "ana@loja.com", "senha": "segredo123"}
    )
    assert resp.status_code == 200
    assert resp.json()["token_type"] == "bearer"
    assert resp.json()["access_token"]


def test_login_com_senha_errada_retorna_401(client):
    client.post(
        "/auth/cadastro",
        json={"nome": "Ana", "email": "ana@loja.com", "senha": "segredo123"},
    )
    resp = client.post("/auth/login", json={"email": "ana@loja.com", "senha": "errada"})
    assert resp.status_code == 401


def test_rotas_protegidas_exigem_token(client):
    for caminho in ("/clientes", "/compras", "/pagamentos", "/dashboard", "/auth/me"):
        assert client.get(caminho).status_code == 401, caminho
    assert client.get("/clientes", headers={"Authorization": "Bearer lixo"}).status_code == 401


def test_me_retorna_usuario_autenticado(client):
    headers = criar_usuario_e_token(client)
    resp = client.get("/auth/me", headers=headers)
    assert resp.status_code == 200
    assert resp.json()["email"] == "ana@loja.com"
