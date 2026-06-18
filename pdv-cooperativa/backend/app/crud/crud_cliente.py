# Em: backend/app/crud/crud_cliente.py

from sqlalchemy.orm import Session
from typing import Optional
from .. import models
from ..schemas import cliente as schemas_cliente
# --- IMPORTAR O CRUD DE LOG ---
from . import crud_log


def get_cliente(db: Session, cliente_id: int):
    """Busca um único cliente pelo seu ID."""
    return db.query(models.Cliente).filter(models.Cliente.id == cliente_id).first()

def get_cliente_by_email(db: Session, email: str):
    """Busca um cliente pelo seu email."""
    return db.query(models.Cliente).filter(models.Cliente.email == email).first()

def get_clientes(db: Session, skip: int = 0, limit: int = 100, nome: Optional[str] = None):
    """
    Busca uma lista de clientes com paginação e filtro opcional por nome.
    """
    query = db.query(models.Cliente)
    if nome:
        query = query.filter(models.Cliente.nome.ilike(f"%{nome}%"))
    return query.offset(skip).limit(limit).all()

def create_cliente(db: Session, cliente: schemas_cliente.ClienteCreate, usuario_id: int):
    """Cria um novo cliente no banco de dados e regista o log."""
    db_cliente = models.Cliente(
        nome=cliente.nome,
        email=cliente.email,
        telefone=cliente.telefone
    )
    db.add(db_cliente)
    db.commit()
    db.refresh(db_cliente)

    crud_log.create_log(
        db,
        usuario_id=usuario_id,
        acao="CRIAÇÃO DE CLIENTE",
        detalhes=f"Cliente '{db_cliente.nome}' (ID: {db_cliente.id}) foi criado."
    )

    return db_cliente

def update_cliente(db: Session, db_cliente: models.Cliente, cliente_update: schemas_cliente.ClienteUpdate, usuario_id: int):
    """Atualiza um cliente existente e regista o log."""
    detalhes_log = []
    update_data = cliente_update.dict(exclude_unset=True)

    for key, value in update_data.items():
        old_value = getattr(db_cliente, key)
        if old_value != value:
            detalhes_log.append(f"'{key}' de '{old_value}' para '{value}'")
            setattr(db_cliente, key, value)
    
    if detalhes_log:
        db.commit()
        db.refresh(db_cliente)
        crud_log.create_log(
            db,
            usuario_id=usuario_id,
            acao="ATUALIZAÇÃO DE CLIENTE",
            detalhes=f"Cliente '{db_cliente.nome}' (ID: {db_cliente.id}) teve alterações: {'; '.join(detalhes_log)}."
        )

    return db_cliente

def delete_cliente(db: Session, cliente_id: int, usuario_id: int):
    """Apaga um cliente do banco de dados e regista o log."""
    db_cliente = get_cliente(db, cliente_id=cliente_id)
    if db_cliente:
        nome_cliente = db_cliente.nome
        id_cliente = db_cliente.id

        db.delete(db_cliente)
        db.commit()

        crud_log.create_log(
            db,
            usuario_id=usuario_id,
            acao="EXCLUSÃO DE CLIENTE",
            detalhes=f"Cliente '{nome_cliente}' (ID: {id_cliente}) foi apagado."
        )

    return db_cliente