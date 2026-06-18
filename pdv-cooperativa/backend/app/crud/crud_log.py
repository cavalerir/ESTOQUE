# Em: backend/app/crud/crud_log.py
from sqlalchemy.orm import Session, joinedload
from .. import models
from ..schemas import log as schemas_log

def create_log(db: Session, usuario_id: int, acao: str, detalhes: str = None):
    """
    Cria um novo registo de log no banco de dados.
    """
    db_log = models.Log(
        usuario_id=usuario_id,
        acao=acao,
        detalhes=detalhes
    )
    db.add(db_log)
    db.commit()
    db.refresh(db_log)
    return db_log

def get_logs(db: Session, skip: int = 0, limit: int = 100):
    """
    Busca uma lista de logs, já incluindo os dados do utilizador associado
    para evitar consultas N+1.
    """
    return db.query(models.Log).options(joinedload(models.Log.usuario)).order_by(models.Log.id.desc()).offset(skip).limit(limit).all()
