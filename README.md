# API de Clientes

API REST para gerenciamento de clientes, desenvolvida com FastAPI e PostgreSQL.

## Como executar a aplicação

### 1. Subir os bancos de dados

```bash
docker-compose up -d db db_test
```

### 2. Criar e ativar o ambiente virtual

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Instalar dependências

```bash
pip install -r requirements.txt
```

### 4. Rodar a aplicação

```bash
uvicorn main:app --reload
```

Acesse a interface do CRUD em: http://localhost:8000/docs

## Como executar os testes

```bash
python -m pytest --cov=main -v
```

## Como o isolamento funciona

A fixture `client` no `conftest.py` cria as tabelas no banco de teste com `create_all` antes de cada teste e destrói tudo com `drop_all` no final. Isso garante que cada teste começa com o banco limpo, sem dados de testes anteriores.
