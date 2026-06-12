import pytest


def test_listar_clientes_banco_vazio(client):
    response = client.get("/clientes")
    assert response.status_code == 200
    assert response.json() == []


def test_criar_cliente_retorna_dados(client):
    response = client.post(
        "/clientes",
        json={"nome": "Maria Souza", "email": "maria@email.com", "telefone": "11988880000"}
    )
    assert response.status_code == 201
    data = response.json()
    assert data["nome"] == "Maria Souza"
    assert data["email"] == "maria@email.com"
    assert "id" in data


def test_cliente_criado_aparece_na_listagem(client):
    client.post("/clientes", json={"nome": "Carlos Lima", "email": "carlos@email.com"})
    response = client.get("/clientes")
    assert response.status_code == 200
    assert len(response.json()) == 1


def test_buscar_cliente_por_id(client, cliente_existente):
    cliente_id = cliente_existente["id"]
    response = client.get(f"/clientes/{cliente_id}")
    assert response.status_code == 200
    assert response.json()["nome"] == "João Silva"


def test_buscar_cliente_inexistente_retorna_404(client):
    response = client.get("/clientes/9999")
    assert response.status_code == 404


def test_atualizar_cliente(client, cliente_existente):
    cliente_id = cliente_existente["id"]
    response = client.put(
        f"/clientes/{cliente_id}",
        json={"nome": "João Atualizado", "email": "joao@email.com", "telefone": "21999990000"}
    )
    assert response.status_code == 200
    assert response.json()["nome"] == "João Atualizado"


def test_atualizar_cliente_inexistente_retorna_404(client):
    response = client.put(
        "/clientes/9999",
        json={"nome": "Ninguém", "email": "ningem@email.com"}
    )
    assert response.status_code == 404


def test_deletar_cliente_retorna_204(client, cliente_existente):
    cliente_id = cliente_existente["id"]
    response = client.delete(f"/clientes/{cliente_id}")
    assert response.status_code == 204


def test_deletar_cliente_confirma_remocao(client, cliente_existente):
    cliente_id = cliente_existente["id"]
    client.delete(f"/clientes/{cliente_id}")
    response = client.get(f"/clientes/{cliente_id}")
    assert response.status_code == 404


def test_deletar_cliente_inexistente_retorna_404(client):
    response = client.delete("/clientes/9999")
    assert response.status_code == 404


@pytest.mark.parametrize("payload", [
    {"email": "semNome@email.com"},
    {"nome": "Sem Email"},
    {"nome": 123, "email": True},
    {"nome": "", "email": 999},
])
def test_payload_invalido_retorna_422(client, payload):
    response = client.post("/clientes", json=payload)
    assert response.status_code == 422


def test_banco_isolado_entre_testes(client):
    client.post("/clientes", json={"nome": "Teste Isolado", "email": "isolado@email.com"})
    response = client.get("/clientes")
    assert len(response.json()) == 1
