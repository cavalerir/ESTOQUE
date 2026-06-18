# Em: backend/app/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
# --- ADICIONA 'relatorios' À LINHA DE IMPORTAÇÃO ---
from .routers import categorias, produtos, auth, vendas, dashboard, clientes, utilizadores, logs, relatorios
from .database import engine
from . import models


# Cria as tabelas no banco de dados (se não existirem)
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="API de Gestão da Cooperativa",
    description="API para o sistema de Ponto de Venda e gestão da cooperativa.",
    version="0.1.0",
    contact={
        "name": "Equipa de Desenvolvimento",
        "email": "dev@cooperativa.example",
    },
    license_info={
        "name": "MIT",
    },
)

# Adicione este bloco para configurar o CORS
origins = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
    # Adicione outros endereços, se necessário
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir os routers dos módulos
app.include_router(auth.router)
app.include_router(dashboard.router)
app.include_router(categorias.router)
app.include_router(produtos.router)
app.include_router(vendas.router)
app.include_router(clientes.router)
app.include_router(utilizadores.router)
app.include_router(logs.router)
# --- ADICIONAR ESTA LINHA ---
app.include_router(relatorios.router)

@app.get("/", tags=["Root"], summary="Endpoint de Boas-Vindas")
def read_root():
    """
    Retorna uma mensagem de boas-vindas para verificar se a API está online.
    """
    return {"message": "Bem-vindo à API da Cooperativa"}

