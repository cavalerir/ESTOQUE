# Em: backend/app/crud/crud_usuario.py
from sqlalchemy.orm import Session
from .. import models
from ..schemas import usuario as schemas_usuario
from ..security import get_password_hash

# --- 1. IMPORTAR O CRUD DE LOG ---
from . import crud_log

def get_usuario_by_nome(db: Session, nome: str):
    """Busca um utilizador pelo seu nome de utilizador."""
    return db.query(models.Usuario).filter(models.Usuario.nome_usuario == nome).first()

def get_usuario(db: Session, usuario_id: int):
    """Busca um utilizador pelo seu ID."""
    return db.query(models.Usuario).filter(models.Usuario.id == usuario_id).first()

def get_utilizadores(db: Session, skip: int = 0, limit: int = 100):
    """Busca uma lista de utilizadores."""
    return db.query(models.Usuario).offset(skip).limit(limit).all()

# --- 2. MODIFICAR ESTA FUNÇÃO ---
# Nota: O endpoint público de criação de utilizador em `auth.py` não gera log.
# Apenas a criação feita por um admin na página de gestão irá gerar.
def create_usuario(db: Session, usuario: schemas_usuario.UsuarioCreate, current_user_id: int = None):
    """
    Cria um novo utilizador no banco de dados.
    Regista um log se a ação for feita por um utilizador autenticado.
    """
    hashed_password = get_password_hash(usuario.password)
    db_usuario = models.Usuario(
        nome_usuario=usuario.nome_usuario,
        senha_hash=hashed_password,
        nivel_acesso=usuario.nivel_acesso
    )
    db.add(db_usuario)
    db.commit()
    db.refresh(db_usuario)

    if current_user_id:
        crud_log.create_log(
            db,
            usuario_id=current_user_id,
            acao="CRIAÇÃO DE UTILIZADOR",
            detalhes=f"Utilizador '{db_usuario.nome_usuario}' (ID: {db_usuario.id}) foi criado com nível de acesso '{db_usuario.nivel_acesso}'."
        )

    return db_usuario

# --- 3. MODIFICAR ESTA FUNÇÃO ---
def update_usuario(db: Session, db_usuario: models.Usuario, usuario_in: schemas_usuario.UsuarioCreate, current_user_id: int):
    """Atualiza os dados de um utilizador e regista o log."""
    update_data = usuario_in.dict(exclude_unset=True)
    detalhes_log = []

    if "password" in update_data and update_data["password"]:
        hashed_password = get_password_hash(update_data["password"])
        db_usuario.senha_hash = hashed_password
        detalhes_log.append("senha foi alterada")
    
    if "nome_usuario" in update_data and db_usuario.nome_usuario != update_data["nome_usuario"]:
        detalhes_log.append(f"'nome_usuario' de '{db_usuario.nome_usuario}' para '{update_data['nome_usuario']}'")
        db_usuario.nome_usuario = update_data["nome_usuario"]
    
    if "nivel_acesso" in update_data and db_usuario.nivel_acesso != update_data["nivel_acesso"]:
        detalhes_log.append(f"'nivel_acesso' de '{db_usuario.nivel_acesso}' para '{update_data['nivel_acesso']}'")
        db_usuario.nivel_acesso = update_data["nivel_acesso"]

    if detalhes_log:
        db.commit()
        db.refresh(db_usuario)
        crud_log.create_log(
            db,
            usuario_id=current_user_id,
            acao="ATUALIZAÇÃO DE UTILIZADOR",
            detalhes=f"Utilizador '{db_usuario.nome_usuario}' (ID: {db_usuario.id}) teve alterações: {'; '.join(detalhes_log)}."
        )

    return db_usuario

# --- 4. MODIFICAR ESTA FUNÇÃO ---
def delete_usuario(db: Session, usuario_id: int, current_user_id: int):
    """Apaga um utilizador e regista o log."""
    db_usuario = get_usuario(db, usuario_id=usuario_id)
    if db_usuario:
        nome_utilizador = db_usuario.nome_usuario
        id_utilizador = db_usuario.id
        
        db.delete(db_usuario)
        db.commit()

        crud_log.create_log(
            db,
            usuario_id=current_user_id,
            acao="EXCLUSÃO DE UTILIZADOR",
            detalhes=f"Utilizador '{nome_utilizador}' (ID: {id_utilizador}) foi apagado."
        )

    return db_usuario

