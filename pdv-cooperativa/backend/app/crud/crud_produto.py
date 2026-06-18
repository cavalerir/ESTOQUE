# Em: backend/app/crud/crud_produto.py
from sqlalchemy.orm import Session
from typing import Optional
from .. import models
from ..schemas import produto as schemas_produto

# --- 1. IMPORTAR O CRUD DE LOG ---
from . import crud_log

def get_produto(db: Session, produto_id: int):
    """
    Busca um único produto pelo seu ID.
    """
    return db.query(models.Produto).filter(models.Produto.id == produto_id).first()

def get_produtos(db: Session, skip: int = 0, limit: int = 100, categoria_id: Optional[int] = None, nome: Optional[str] = None):
    """
    Busca uma lista de produtos com paginação e filtros opcionais.
    """
    query = db.query(models.Produto)
    
    if categoria_id:
        query = query.filter(models.Produto.categoria_id == categoria_id)
        
    if nome:
        query = query.filter(models.Produto.nome.ilike(f"%{nome}%"))

    return query.offset(skip).limit(limit).all()

# --- 2. MODIFICAR ESTA FUNÇÃO ---
def create_produto(db: Session, produto: schemas_produto.ProdutoCreate, usuario_id: int):
    """
    Cria um novo produto no banco de dados e regista o log.
    """
    db_produto = models.Produto(**produto.dict())
    db.add(db_produto)
    db.commit()
    db.refresh(db_produto)
    
    # Registar a ação no log
    crud_log.create_log(
        db, 
        usuario_id=usuario_id, 
        acao="CRIAÇÃO DE PRODUTO", 
        detalhes=f"Produto '{db_produto.nome}' (ID: {db_produto.id}) foi criado."
    )
    
    return db_produto

# --- 3. MODIFICAR ESTA FUNÇÃO ---
def update_produto(db: Session, db_produto: models.Produto, produto_update: schemas_produto.ProdutoUpdate, usuario_id: int):
    """
    Atualiza um produto existente no banco de dados e regista o log.
    """
    # Guarda os valores antigos para o log
    detalhes_log = []
    update_data = produto_update.dict(exclude_unset=True)
    
    for key, value in update_data.items():
        old_value = getattr(db_produto, key)
        if old_value != value:
            detalhes_log.append(f"'{key}' de '{old_value}' para '{value}'")
            setattr(db_produto, key, value)
            
    if detalhes_log:
        db.commit()
        db.refresh(db_produto)
        crud_log.create_log(
            db,
            usuario_id=usuario_id,
            acao="ATUALIZAÇÃO DE PRODUTO",
            detalhes=f"Produto '{db_produto.nome}' (ID: {db_produto.id}) teve alterações: {'; '.join(detalhes_log)}."
        )
        
    return db_produto

# --- 4. MODIFICAR ESTA FUNÇÃO ---
def delete_produto(db: Session, produto_id: int, usuario_id: int):
    """
    Deleta um produto do banco de dados e regista o log.
    """
    db_produto = get_produto(db, produto_id)
    if db_produto:
        nome_produto = db_produto.nome
        id_produto = db_produto.id
        
        db.delete(db_produto)
        db.commit()
        
        crud_log.create_log(
            db,
            usuario_id=usuario_id,
            acao="EXCLUSÃO DE PRODUTO",
            detalhes=f"Produto '{nome_produto}' (ID: {id_produto}) foi apagado."
        )
    return db_produto
