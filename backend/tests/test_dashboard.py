from tests.conftest import criar_cliente, criar_compra


def test_dashboard_vazio(client, auth):
    corpo = client.get("/dashboard", headers=auth).json()
    assert corpo == {
        "total_a_receber": 0,
        "total_clientes": 0,
        "total_compras": 0,
        "registros_recentes": [],
    }


def test_dashboard_totais_rn14(client, auth):
    c1 = criar_cliente(client, auth, "Maria")
    c2 = criar_cliente(client, auth, "João")
    a = criar_compra(client, auth, c1["id"])  # 20
    criar_compra(client, auth, c2["id"])  # 20
    client.post(
        "/pagamentos", json={"compra_id": a["id"], "valor_pago": 5}, headers=auth
    )
    corpo = client.get("/dashboard", headers=auth).json()
    assert corpo["total_a_receber"] == 35
    assert corpo["total_clientes"] == 2
    assert corpo["total_compras"] == 2
    assert len(corpo["registros_recentes"]) == 2
    assert corpo["registros_recentes"][0]["descricao_resumo"] == "Leite, Pão"


def test_dashboard_limita_a_cinco_registros_e_isola_comerciantes(
    client, auth, outro_auth
):
    c = criar_cliente(client, auth)
    for dia in range(1, 8):
        criar_compra(client, auth, c["id"], data=f"2026-11-0{dia}")
    corpo = client.get("/dashboard", headers=auth).json()
    assert corpo["total_compras"] == 7
    assert len(corpo["registros_recentes"]) == 5
    assert corpo["registros_recentes"][0]["data_compra"].startswith("2026-11-07")

    vazio = client.get("/dashboard", headers=outro_auth).json()
    assert vazio["total_compras"] == 0 and vazio["total_a_receber"] == 0
