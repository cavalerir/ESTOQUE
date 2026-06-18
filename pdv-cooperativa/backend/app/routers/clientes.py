# Em: backend/app/routers/clientes.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional

# --- 1. IMPORTAR 'models' ---
from .. import models
from ..crud import crud_cliente
from ..schemas import cliente as schemas_cliente, usuario as schemas_usuario
from ..database import get_db
from ..security import get_current_user

router = APIRouter(
    prefix="/clientes",
    tags=["Clientes"],
    dependencies=[Depends(get_current_user)],
    responses={404: {"description": "Not found"}},
)

@router.post("/", response_model=schemas_cliente.Cliente, status_code=201, summary="Criar um novo cliente")
def criar_cliente(
    cliente: schemas_cliente.ClienteCreate, 
    db: Session = Depends(get_db),
    current_user: models.Usuario = Depends(get_current_user) # <-- Alterado
):
    """
    Cria um novo cliente. Requer autenticação.
    """
    if cliente.email:
        db_cliente = crud_cliente.get_cliente_by_email(db, email=cliente.email)
        if db_cliente:
            raise HTTPException(status_code=400, detail="Este email já está registado.")
    # --- 2. PASSAR O UTILIZADOR PARA O CRUD ---
    return crud_cliente.create_cliente(db=db, cliente=cliente, usuario_id=current_user.id)

@router.get("/", response_model=List[schemas_cliente.Cliente], summary="Listar todos os clientes")
def ler_clientes(
    skip: int = 0, 
    limit: int = 100, 
    nome: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """
    Retorna uma lista de clientes. Permite paginação e filtro por nome.
    """
    clientes = crud_cliente.get_clientes(db, skip=skip, limit=limit, nome=nome)
    return clientes

@router.get("/{cliente_id}", response_model=schemas_cliente.Cliente, summary="Buscar um cliente por ID")
def ler_cliente(cliente_id: int, db: Session = Depends(get_db)):
    """
    Busca os detalhes de um cliente específico pelo seu ID.
    """
    db_cliente = crud_cliente.get_cliente(db, cliente_id=cliente_id)
    if db_cliente is None:
        raise HTTPException(status_code=404, detail="Cliente não encontrado")
    return db_cliente

@router.put("/{cliente_id}", response_model=schemas_cliente.Cliente, summary="Atualizar um cliente")
def atualizar_cliente(
    cliente_id: int, 
    cliente: schemas_cliente.ClienteUpdate, 
    db: Session = Depends(get_db),
    current_user: models.Usuario = Depends(get_current_user) # <-- Alterado
):
    """
    Atualiza os detalhes de um cliente existente.
    """
    db_cliente = crud_cliente.get_cliente(db, cliente_id=cliente_id)
    if db_cliente is None:
        raise HTTPException(status_code=404, detail="Cliente não encontrado")
    
    if cliente.email:
        existing_cliente = crud_cliente.get_cliente_by_email(db, email=cliente.email)
        if existing_cliente and existing_cliente.id != cliente_id:
            raise HTTPException(status_code=400, detail="Este email já está a ser utilizado por outro cliente.")
            
    # --- 3. PASSAR O UTILIZADOR PARA O CRUD ---
    return crud_cliente.update_cliente(db=db, db_cliente=db_cliente, cliente_update=cliente, usuario_id=current_user.id)

@router.delete("/{cliente_id}", response_model=schemas_cliente.Cliente, summary="Apagar um cliente")
def apagar_cliente(
    cliente_id: int, 
    db: Session = Depends(get_db),
    current_user: models.Usuario = Depends(get_current_user) # <-- Alterado
):
    """
    Remove um cliente do banco de dados pelo seu ID.
    """
    db_cliente = crud_cliente.get_cliente(db, cliente_id=cliente_id)
    if db_cliente is None:
        raise HTTPException(status_code=404, detail="Cliente não encontrado")
    # --- 4. PASSAR O UTILIZADOR PARA O CRUD ---
    return crud_cliente.delete_cliente(db=db, cliente_id=cliente_id, usuario_id=current_user.id)

