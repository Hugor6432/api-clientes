# API de Clientes

API REST para gerenciamento de clientes, desenvolvida com FastAPI e PostgreSQL.

## Como executar os testes

### 1. Subir o banco de dados de teste

```bash
docker-compose up -d db_test
```

Aguarde alguns segundos para o banco iniciar.

### 2. Criar e ativar o ambiente virtual

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Instalar dependências

```bash
pip install -r requirements.txt
```

### 4. Rodar os testes

```bash
python -m pytest --cov=main -v
```

## Saída esperada

```
tests/test_clientes.py::test_listar_clientes_banco_vazio PASSED
tests/test_clientes.py::test_criar_cliente_retorna_dados PASSED
tests/test_clientes.py::test_cliente_criado_aparece_na_listagem PASSED
tests/test_clientes.py::test_buscar_cliente_por_id PASSED
tests/test_clientes.py::test_buscar_cliente_inexistente_retorna_404 PASSED
tests/test_clientes.py::test_atualizar_cliente PASSED
tests/test_clientes.py::test_atualizar_cliente_inexistente_retorna_404 PASSED
tests/test_clientes.py::test_deletar_cliente_retorna_204 PASSED
tests/test_clientes.py::test_deletar_cliente_confirma_remocao PASSED
tests/test_clientes.py::test_deletar_cliente_inexistente_retorna_404 PASSED
tests/test_clientes.py::test_payload_invalido_retorna_422[...] PASSED (x4)
tests/test_clientes.py::test_banco_isolado_entre_testes PASSED
```

## Como o isolamento funciona

A fixture `client` no `conftest.py` cria as tabelas no banco de teste com `create_all` antes de cada teste e destrói tudo com `drop_all` no final. Isso garante que cada teste começa com o banco limpo, sem dados de testes anteriores.
