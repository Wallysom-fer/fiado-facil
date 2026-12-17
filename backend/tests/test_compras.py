from tests.conftest import criar_cliente, criar_compra


def test_registrar_compra_calcula_total_rn06(client, auth):
    c = criar_cliente(client, auth)
    compra = criar_compra(client, auth, c["id"])
    assert compra["valor_total"] == 20
    assert compra["total_pago"] == 0
    assert compra["saldo_restante"] == 20
    assert len(compra["itens"]) == 2
    assert compra["itens"][0]["subtotal"] == 10


def test_compra_exige_ao_menos_um_item_rn03(client, auth):
    c = criar_cliente(client, auth)
    resp = client.post(
        "/compras", json={"cliente_id": c["id"], "itens": []}, headers=auth
    )
    assert resp.status_code == 422


def test_item_com_quantidade_ou_valor_invalido_rn05(client, auth):
    c = criar_cliente(client, auth)
    for item in (
        {"descricao": "X", "quantidade": 0, "valor_unitario": 5},
        {"descricao": "X", "quantidade": 1, "valor_unitario": 0},
        {"descricao": "X", "quantidade": 1, "valor_unitario": -3},
        {"descricao": "", "quantidade": 1, "valor_unitario": 3},
    ):
        resp = client.post(
            "/compras", json={"cliente_id": c["id"], "itens": [item]}, headers=auth
        )
        assert resp.status_code == 422, item


def test_valores_monetarios_sem_erro_de_ponto_flutuante_rnf08(client, auth):
    c = criar_cliente(client, auth)
    compra = criar_compra(
        client,
        auth,
        c["id"],
        itens=[{"descricao": "Bala", "quantidade": 3, "valor_unitario": 0.1}],
    )
    assert compra["valor_total"] == 0.3


def test_compra_para_cliente_de_outro_comerciante_retorna_404(client, auth, outro_auth):
    c = criar_cliente(client, auth)
    resp = client.post(
        "/compras",
        json={
            "cliente_id": c["id"],
            "itens": [{"descricao": "X", "quantidade": 1, "valor_unitario": 1}],
        },
        headers=outro_auth,
    )
    assert resp.status_code == 404


def test_listar_e_consultar_compras(client, auth):
    c1 = criar_cliente(client, auth, "Maria")
    c2 = criar_cliente(client, auth, "João")
    a = criar_compra(client, auth, c1["id"], data="2026-11-01")
    b = criar_compra(client, auth, c2["id"], data="2026-11-02")
    todas = client.get("/compras", headers=auth).json()
    assert [x["id"] for x in todas] == [b["id"], a["id"]]
    do_cliente = client.get(f"/clientes/{c1['id']}/compras", headers=auth).json()
    assert [x["id"] for x in do_cliente] == [a["id"]]
    detalhe = client.get(f"/compras/{a['id']}", headers=auth).json()
    assert detalhe["cliente_nome"] == "Maria"


def test_compra_de_outro_comerciante_nao_e_visivel_rn15(client, auth, outro_auth):
    c = criar_cliente(client, auth)
    compra = criar_compra(client, auth, c["id"])
    assert client.get(f"/compras/{compra['id']}", headers=outro_auth).status_code == 404
    assert client.get("/compras", headers=outro_auth).json() == []
