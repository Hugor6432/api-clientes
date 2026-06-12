from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Integer, String, Boolean
from sqlalchemy.orm import sessionmaker, DeclarativeBase, Session
import os

# Cria a instância do fastapi
app = FastAPI()

# Base declarativa do SQLAlchemy
class Base(DeclarativeBase):
    pass

# Modelo ORM - define como a tabela fica no banco
class Cliente(Base):
    __tablename__ = "clientes"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, nullable=False)
    email = Column(String, nullable=False)
    telefone = Column(String)
    ativo = Column(Boolean, default=True)

# Modelo pydantic: define a forma dos dados recebidos
class ClienteCreate(BaseModel):
    nome: str
    email: str
    telefone: str = ""
    ativo: bool = True

class ClienteUpdate(BaseModel):
    nome: str
    email: str
    telefone: str = ""
    ativo: bool = True

class ClienteResponse(BaseModel):
    id: int
    nome: str
    email: str
    telefone: str
    ativo: bool

    class Config:
        from_attributes = True

# Injeta a sessão do banco em cada rota
def get_db():
    DATABASE_URL = os.getenv("DATABASE_URL")
    engine = create_engine(DATABASE_URL)
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# GET /clientes - retorna todos os clientes
@app.get("/clientes")
def listar_clientes(db: Session = Depends(get_db)):
    return db.query(Cliente).all()

# POST /clientes - cria um novo cliente
@app.post("/clientes", status_code=201, response_model=ClienteResponse)
def criar_cliente(cliente: ClienteCreate, db: Session = Depends(get_db)):
    novo = Cliente(
        nome=cliente.nome,
        email=cliente.email,
        telefone=cliente.telefone,
        ativo=cliente.ativo
    )
    db.add(novo)
    db.commit()
    db.refresh(novo)
    return novo

# GET /clientes/{id} - busca cliente pelo id
@app.get("/clientes/{cliente_id}", response_model=ClienteResponse)
def obter_cliente(cliente_id: int, db: Session = Depends(get_db)):
    cliente = db.query(Cliente).filter(Cliente.id == cliente_id).first()
    if cliente is None:
        raise HTTPException(status_code=404, detail="Cliente não encontrado")
    return cliente

# PUT /clientes/{id} - atualiza um cliente
@app.put("/clientes/{cliente_id}", response_model=ClienteResponse)
def atualizar_cliente(cliente_id: int, dados: ClienteUpdate, db: Session = Depends(get_db)):
    cliente = db.query(Cliente).filter(Cliente.id == cliente_id).first()
    if cliente is None:
        raise HTTPException(status_code=404, detail="Cliente não encontrado")
    cliente.nome = dados.nome
    cliente.email = dados.email
    cliente.telefone = dados.telefone
    cliente.ativo = dados.ativo
    db.commit()
    db.refresh(cliente)
    return cliente

# DELETE /clientes/{id} - remove um cliente
@app.delete("/clientes/{cliente_id}", status_code=204)
def deletar_cliente(cliente_id: int, db: Session = Depends(get_db)):
    cliente = db.query(Cliente).filter(Cliente.id == cliente_id).first()
    if cliente is None:
        raise HTTPException(status_code=404, detail="Cliente não encontrado")
    db.delete(cliente)
    db.commit()
