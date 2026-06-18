from sqlalchemy.orm import Session
from .. import models, schemas

def get_categoria(db: Session, categoria_id: int):
    """
    Busca uma única categoria pelo seu ID.
    """
    return db.query(models.Categoria).filter(models.Categoria.id == categoria_id).first()

def get_categoria_by_name(db: Session, nome: str):
    """
    Busca uma única categoria pelo seu nome.
    """
    return db.query(models.Categoria).filter(models.Categoria.nome == nome).first()

def get_categorias(db: Session, skip: int = 0, limit: int = 100):
    """
    Busca uma lista de categorias com paginação.
    """
    return db.query(models.Categoria).offset(skip).limit(limit).all()

def create_categoria(db: Session, categoria: schemas.CategoriaCreate):
    """
    Cria uma nova categoria no banco de dados.
    """
    db_categoria = models.Categoria(nome=categoria.nome)
    db.add(db_categoria)
    db.commit()
    db.refresh(db_categoria)
    return db_categoria
