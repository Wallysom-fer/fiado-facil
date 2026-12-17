from tests.conftest import criar_cliente, criar_compra


def test_cadastrar_e_consultar_cliente(client, auth):
    criado = criar_cliente(client, auth)
    resp = client.get(f"/clientes/{criado['id']}", headers=auth)
    assert resp.status_code == 200
    assert resp.json()["nome"] == "Maria Silva"
    assert resp.json()["saldo_devedor"] == 0


def test_telefone_e_nome_sao_obrigatorios(client, auth):
    assert client.post("/clientes", json={"nome": "X"}, headers=auth).status_code == 422
    assert (
        client.post("/clientes", json={"nome": " ", "telefone": " "}, headers=auth).status_code
        == 422
    )


def test_listar_e_pesquisar_por_nome(client, auth):
    criar_cliente(client, auth, "Maria Silva")
    criar_cliente(client, auth, "João Pereira")
    todos = client.get("/clientes", headers=auth).json()
    assert [c["nome"] for c in todos] == ["João Pereira", "Maria Silva"]
    busca = client.get("/clientes?busca=mari", headers=auth).json()
    assert [c["nome"] for c in busca] == ["Maria Silva"]


def test_atualizar_cliente(client, auth):
    c = criar_cliente(client, auth)
    resp = client.put(
        f"/clientes/{c['id']}",
        json={"nome": "Maria S.", "telefone": "(84) 90000-0000", "observacao": "VIP"},
        headers=auth,
    )
    assert resp.status_code == 200
    assert resp.json()["nome"] == "Maria S."
    assert resp.json()["observacao"] == "VIP"


def test_excluir_cliente_sem_movimentacoes(client, auth):
    c = criar_cliente(client, auth)
    assert client.delete(f"/clientes/{c['id']}", headers=auth).status_code == 204
    assert client.get(f"/clientes/{c['id']}", headers=auth).status_code == 404


def test_nao_exclui_cliente_com_compras_rn16(client, auth):
    c = criar_cliente(client, auth)
    criar_compra(client, auth, c["id"])
    assert client.delete(f"/clientes/{c['id']}", headers=auth).status_code == 409
    assert client.get(f"/clientes/{c['id']}", headers=auth).status_code == 200


def test_comerciante_nao_acessa_clientes_de_outro_rn15(client, auth, outro_auth):
    c = criar_cliente(client, auth)
    assert client.get(f"/clientes/{c['id']}", headers=outro_auth).status_code == 404
    assert (
        client.put(
            f"/clientes/{c['id']}",
            json={"nome": "Hack", "telefone": "1"},
            headers=outro_auth,
        ).status_code
        == 404
    )
    assert client.delete(f"/clientes/{c['id']}", headers=outro_auth).status_code == 404
    assert client.get("/clientes", headers=outro_auth).json() == []


def test_historico_ordenado_por_data_com_compras_e_pagamentos(client, auth):
    c = criar_cliente(client, auth)
    compra = criar_compra(client, auth, c["id"], data="2026-11-01")
    client.post(
        "/pagamentos",
        json={"compra_id": compra["id"], "valor_pago": 5, "data_pagamento": "2026-11-03"},
        headers=auth,
    )
    criar_compra(client, auth, c["id"], data="2026-11-05")
    historico = client.get(f"/clientes/{c['id']}/historico", headers=auth).json()
    assert [m["tipo"] for m in historico] == ["compra", "pagamento", "compra"]
    assert historico[1]["valor"] == 5
