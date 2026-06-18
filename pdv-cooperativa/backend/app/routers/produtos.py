# Em: backend/app/routers/produtos.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional

# --- 1. IMPORTAR 'models' e 'crud_log' ---
from ..crud import crud_produto, crud_log
from .. import models 
from ..schemas import produto as schemas_produto, usuario as schemas_usuario
from ..database import get_db
from ..security import get_current_user

router = APIRouter(
    prefix="/produtos",
    tags=["Produtos"],
    responses={404: {"description": "Not found"}},
)

@router.post("/", response_model=schemas_produto.Produto, status_code=201, summary="Criar um novo produto (Requer Autenticação)")
def criar_produto(
    produto: schemas_produto.ProdutoCreate, 
    db: Session = Depends(get_db),
    current_user: models.Usuario = Depends(get_current_user) # <-- Alterado para 'models.Usuario'
):
    """
    Cria um novo produto no inventário.
    - **Requer token de autenticação.**
    """
    # --- 2. CHAMAR A FUNÇÃO CRUD COM O UTILIZADOR ---
    return crud_produto.create_produto(db=db, produto=produto, usuario_id=current_user.id)

@router.get("/", response_model=List[schemas_produto.Produto], summary="Listar produtos")
def ler_produtos(
    skip: int = 0, 
    limit: int = 100, 
    categoria_id: Optional[int] = None,
    nome: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """
    Retorna uma lista de produtos. Permite paginação e filtros. (Público)
    """
    produtos = crud_produto.get_produtos(db, skip=skip, limit=limit, categoria_id=categoria_id, nome=nome)
    return produtos

@router.get("/{produto_id}", response_model=schemas_produto.Produto, summary="Buscar um produto por ID")
def ler_produto(produto_id: int, db: Session = Depends(get_db)):
    """
    Busca os detalhes de um produto específico pelo seu ID. (Público)
    """
    db_produto = crud_produto.get_produto(db, produto_id=produto_id)
    if db_produto is None:
        raise HTTPException(status_code=404, detail="Produto não encontrado")
    return db_produto

@router.put("/{produto_id}", response_model=schemas_produto.Produto, summary="Atualizar um produto (Requer Autenticação)")
def atualizar_produto(
    produto_id: int, 
    produto: schemas_produto.ProdutoUpdate, 
    db: Session = Depends(get_db),
    current_user: models.Usuario = Depends(get_current_user) # <-- Alterado para 'models.Usuario'
):
    """
    Atualiza os detalhes de um produto existente.
    - **Requer token de autenticação.**
    """
    db_produto = crud_produto.get_produto(db, produto_id=produto_id)
    if db_produto is None:
        raise HTTPException(status_code=404, detail="Produto não encontrado")
    # --- 3. CHAMAR A FUNÇÃO CRUD COM O UTILIZADOR ---
    return crud_produto.update_produto(db=db, db_produto=db_produto, produto_update=produto, usuario_id=current_user.id)

@router.delete("/{produto_id}", response_model=schemas_produto.Produto, summary="Apagar um produto (Requer Autenticação)")
def apagar_produto(
    produto_id: int, 
    db: Session = Depends(get_db),
    current_user: models.Usuario = Depends(get_current_user) # <-- Alterado para 'models.Usuario'
):
    """
    Remove um produto do banco de dados pelo seu ID.
    - **Requer token de autenticação.**
    """
    db_produto = crud_produto.get_produto(db, produto_id=produto_id)
    if db_produto is None:
        raise HTTPException(status_code=404, detail="Produto não encontrado")
    # --- 4. CHAMAR A FUNÇÃO CRUD COM O UTILIZADOR ---
    return crud_produto.delete_produto(db=db, produto_id=produto_id, usuario_id=current_user.id)
