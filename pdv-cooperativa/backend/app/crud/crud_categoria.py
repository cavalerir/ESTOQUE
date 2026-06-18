# Em: backend/app/crud/crud_categoria.py
from sqlalchemy.orm import Session
from .. import models
from ..schemas import categoria as schemas_categoria

# --- 1. IMPORTAR O CRUD DE LOG ---
from . import crud_log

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

# --- 2. MODIFICAR ESTA FUNÇÃO ---
def create_categoria(db: Session, categoria: schemas_categoria.CategoriaCreate, usuario_id: int):
    """
    Cria uma nova categoria no banco de dados e regista o log.
    """
    db_categoria = models.Categoria(nome=categoria.nome)
    db.add(db_categoria)
    db.commit()
    db.refresh(db_categoria)
    
    crud_log.create_log(
        db,
        usuario_id=usuario_id,
        acao="CRIAÇÃO DE CATEGORIA",
        detalhes=f"Categoria '{db_categoria.nome}' (ID: {db_categoria.id}) foi criada."
    )
    
    return db_categoria

# --- 3. MODIFICAR ESTA FUNÇÃO ---
def update_categoria(db: Session, db_categoria: models.Categoria, categoria_update: schemas_categoria.CategoriaCreate, usuario_id: int):
    """
    Atualiza uma categoria existente e regista o log.
    """
    nome_antigo = db_categoria.nome
    
    if nome_antigo != categoria_update.nome:
        db_categoria.nome = categoria_update.nome
        db.commit()
        db.refresh(db_categoria)
        
        crud_log.create_log(
            db,
            usuario_id=usuario_id,
            acao="ATUALIZAÇÃO DE CATEGORIA",
            detalhes=f"Categoria ID {db_categoria.id} teve o nome alterado de '{nome_antigo}' para '{db_categoria.nome}'."
        )
        
    return db_categoria

# --- 4. MODIFICAR ESTA FUNÇÃO ---
def delete_categoria(db: Session, categoria_id: int, usuario_id: int):
    """
    Apaga uma categoria do banco de dados e regista o log.
    """
    db_categoria = get_categoria(db, categoria_id=categoria_id)
    if db_categoria:
        nome_categoria = db_categoria.nome
        id_categoria = db_categoria.id
        
        db.delete(db_categoria)
        db.commit()
        
        crud_log.create_log(
            db,
            usuario_id=usuario_id,
            acao="EXCLUSÃO DE CATEGORIA",
            detalhes=f"Categoria '{nome_categoria}' (ID: {id_categoria}) foi apagada."
        )
        
    return db_categoria
