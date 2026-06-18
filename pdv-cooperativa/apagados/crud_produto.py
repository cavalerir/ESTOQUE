from sqlalchemy.orm import Session
from .. import models, schemas

def get_produto(db: Session, produto_id: int):
    """
    Busca um único produto pelo seu ID.
    """
    return db.query(models.Produto).filter(models.Produto.id == produto_id).first()

def get_produtos(db: Session, skip: int = 0, limit: int = 100, categoria_id: int = None, nome: str = None):
    """
    Busca uma lista de produtos com paginação e filtros opcionais.
    """
    query = db.query(models.Produto)
    
    if categoria_id:
        query = query.filter(models.Produto.categoria_id == categoria_id)
        
    if nome:
        query = query.filter(models.Produto.nome.ilike(f"%{nome}%"))

    return query.offset(skip).limit(limit).all()

def create_produto(db: Session, produto: schemas.ProdutoCreate):
    """
    Cria um novo produto no banco de dados.
    """
    db_produto = models.Produto(**produto.dict())
    db.add(db_produto)
    db.commit()
    db.refresh(db_produto)
    return db_produto

def update_produto(db: Session, produto_id: int, produto: schemas.ProdutoUpdate):
    """
    Atualiza um produto existente no banco de dados.
    """
    db_produto = get_produto(db, produto_id)
    if db_produto:
        update_data = produto.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_produto, key, value)
        db.commit()
        db.refresh(db_produto)
    return db_produto

def delete_produto(db: Session, produto_id: int):
    """
    Deleta um produto do banco de dados.
    """
    db_produto = get_produto(db, produto_id)
    if db_produto:
        db.delete(db_produto)
        db.commit()
    return db_produto
