from tests.conftest import criar_cliente, criar_compra


def _pagar(client, auth, compra_id, valor, **extra):
    return client.post(
        "/pagamentos",
        json={"compra_id": compra_id, "valor_pago": valor, **extra},
        headers=auth,
    )


def test_pagamento_parcial_reduz_saldo_da_compra_e_do_cliente(client, auth):
    c = criar_cliente(client, auth)
    compra = criar_compra(client, auth, c["id"])  # R$ 20,00
    resp = _pagar(client, auth, compra["id"], 7.5, data_pagamento="2026-11-06")
    assert resp.status_code == 201
    assert resp.json()["valor_pago"] == 7.5

    detalhe = client.get(f"/compras/{compra['id']}", headers=auth).json()
    assert detalhe["total_pago"] == 7.5
    assert detalhe["saldo_restante"] == 12.5
    assert len(detalhe["pagamentos"]) == 1
    assert client.get(f"/clientes/{c['id']}", headers=auth).json()["saldo_devedor"] == 12.5


def test_varios_pagamentos_quitam_a_compra_rn09(client, auth):
    c = criar_cliente(client, auth)
    compra = criar_compra(client, auth, c["id"])
    assert _pagar(client, auth, compra["id"], 10).status_code == 201
    assert _pagar(client, auth, compra["id"], 10).status_code == 201
    detalhe = client.get(f"/compras/{compra['id']}", headers=auth).json()
    assert detalhe["saldo_restante"] == 0


def test_pagamento_acima_do_saldo_e_recusado_rn10(client, auth):
    c = criar_cliente(client, auth)
    compra = criar_compra(client, auth, c["id"])
    assert _pagar(client, auth, compra["id"], 15).status_code == 201
    resp = _pagar(client, auth, compra["id"], 5.01)
    assert resp.status_code == 422
    assert "saldo" in resp.json()["detail"]
    assert client.get(f"/compras/{compra['id']}", headers=auth).json()["total_pago"] == 15


def test_pagamento_com_valor_nao_positivo_e_recusado_rn08(client, auth):
    c = criar_cliente(client, auth)
    compra = criar_compra(client, auth, c["id"])
    assert _pagar(client, auth, compra["id"], 0).status_code == 422
    assert _pagar(client, auth, compra["id"], -5).status_code == 422


def test_pagamento_em_compra_de_outro_comerciante_retorna_404_rn15(
    client, auth, outro_auth
):
    c = criar_cliente(client, auth)
    compra = criar_compra(client, auth, c["id"])
    assert _pagar(client, outro_auth, compra["id"], 5).status_code == 404


def test_listar_pagamentos_do_comerciante_e_do_cliente(client, auth):
    c1 = criar_cliente(client, auth, "Maria")
    c2 = criar_cliente(client, auth, "João")
    a = criar_compra(client, auth, c1["id"])
    b = criar_compra(client, auth, c2["id"])
    _pagar(client, auth, a["id"], 5, data_pagamento="2026-11-02")
    _pagar(client, auth, b["id"], 3, data_pagamento="2026-11-03")

    todos = client.get("/pagamentos", headers=auth).json()
    assert [p["cliente_nome"] for p in todos] == ["João", "Maria"]
    do_cliente = client.get(f"/clientes/{c1['id']}/pagamentos", headers=auth).json()
    assert [p["valor_pago"] for p in do_cliente] == [5]
