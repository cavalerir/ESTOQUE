from sqlalchemy.orm import Session
from .. import models
from ..schemas import usuario as schemas_usuario
from ..security import get_password_hash

def get_usuario_by_nome(db: Session, nome: str):
    """Busca um utilizador pelo seu nome de utilizador."""
    return db.query(models.Usuario).filter(models.Usuario.nome_usuario == nome).first()

def create_usuario(db: Session, usuario: schemas_usuario.UsuarioCreate):
    """
    Cria um novo utilizador no banco de dados.

    A senha é encriptada antes de ser guardada.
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
    return db_usuario
