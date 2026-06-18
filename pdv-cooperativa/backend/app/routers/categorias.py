# Em: backend/app/routers/categorias.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

# --- 1. IMPORTAR 'models' ---
from .. import models
from ..crud import crud_categoria
from ..schemas import categoria as schemas_categoria, usuario as schemas_usuario
from ..database import get_db
from ..security import get_current_user

router = APIRouter(
    prefix="/categorias",
    tags=["Categorias"],
    responses={404: {"description": "Not found"}},
)

@router.post("/", response_model=schemas_categoria.Categoria, status_code=201, summary="Criar uma nova categoria (Requer Autenticação)")
def criar_categoria(
    categoria: schemas_categoria.CategoriaCreate, 
    db: Session = Depends(get_db), 
    current_user: models.Usuario = Depends(get_current_user) # <-- Alterado
):
    """
    Cria uma nova categoria no banco de dados.
    - **Requer token de autenticação.**
    - **nome**: Nome único para a categoria.
    """
    db_categoria = crud_categoria.get_categoria_by_name(db, nome=categoria.nome)
    if db_categoria:
        raise HTTPException(status_code=400, detail="Uma categoria com este nome já existe.")
    # --- 2. PASSAR O UTILIZADOR PARA O CRUD ---
    return crud_categoria.create_categoria(db=db, categoria=categoria, usuario_id=current_user.id)

@router.get("/", response_model=List[schemas_categoria.Categoria], summary="Listar todas as categorias")
def ler_categorias(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """
    Retorna uma lista de categorias com paginação. (Público)
    """
    categorias = crud_categoria.get_categorias(db, skip=skip, limit=limit)
    return categorias

@router.get("/{categoria_id}", response_model=schemas_categoria.Categoria, summary="Buscar uma categoria por ID")
def ler_categoria(categoria_id: int, db: Session = Depends(get_db)):
    """
    Busca os detalhes de uma categoria específica pelo seu ID. (Público)
    """
    db_categoria = crud_categoria.get_categoria(db, categoria_id=categoria_id)
    if db_categoria is None:
        raise HTTPException(status_code=404, detail="Categoria não encontrada")
    return db_categoria

@router.put("/{categoria_id}", response_model=schemas_categoria.Categoria, summary="Atualizar uma categoria")
def atualizar_categoria(
    categoria_id: int,
    categoria: schemas_categoria.CategoriaCreate,
    db: Session = Depends(get_db),
    current_user: models.Usuario = Depends(get_current_user)): # <-- Alterado
    """
    Atualiza o nome de uma categoria existente.
    - **Requer token de autenticação.**
    """
    db_categoria = crud_categoria.get_categoria(db, categoria_id=categoria_id)
    if db_categoria is None:
        raise HTTPException(status_code=404, detail="Categoria não encontrada")
    
    existing_categoria = crud_categoria.get_categoria_by_name(db, nome=categoria.nome)
    if existing_categoria and existing_categoria.id != categoria_id:
        raise HTTPException(status_code=400, detail="Uma categoria com este nome já existe.")

    # --- 3. PASSAR O UTILIZADOR PARA O CRUD ---
    return crud_categoria.update_categoria(db=db, db_categoria=db_categoria, categoria_update=categoria, usuario_id=current_user.id)

@router.delete("/{categoria_id}", response_model=schemas_categoria.Categoria, summary="Apagar uma categoria")
def apagar_categoria(
    categoria_id: int,
    db: Session = Depends(get_db),
    current_user: models.Usuario = Depends(get_current_user)): # <-- Alterado
    """
    Remove uma categoria do banco de dados.
    - **Requer token de autenticação.**
    """
    db_categoria = crud_categoria.get_categoria(db, categoria_id=categoria_id)
    if db_categoria is None:
        raise HTTPException(status_code=404, detail="Categoria não encontrada")
    
    # --- 4. PASSAR O UTILIZADOR PARA O CRUD ---
    return crud_categoria.delete_categoria(db=db, categoria_id=categoria_id, usuario_id=current_user.id)
