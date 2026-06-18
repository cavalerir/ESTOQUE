# Em: backend/app/routers/logs.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from .. import crud, models
from ..schemas import log as schemas_log
from ..database import get_db
from ..security import get_current_user
from .utilizadores import get_admin_supervisor # Reutiliza a nossa função de permissão

router = APIRouter(
    prefix="/logs",
    tags=["Logs"],
    dependencies=[Depends(get_admin_supervisor)], # Protege todas as rotas neste router
    responses={403: {"description": "Acesso negado"}},
)

@router.get("/", response_model=List[schemas_log.Log], summary="Listar todos os registos de log")
def ler_logs(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """
    Retorna uma lista de logs do sistema.
    - **Requer permissão de 'dono' ou 'supervisor'.**
    """
    logs = crud.crud_log.get_logs(db, skip=skip, limit=limit)
    
    # Prepara a resposta para incluir o nome do utilizador
    response_logs = []
    for log in logs:
        log_data = schemas_log.Log(
            id=log.id,
            timestamp=log.timestamp,
            acao=log.acao,
            detalhes=log.detalhes,
            nome_usuario=log.usuario.nome_usuario 
        )
        response_logs.append(log_data)
        
    return response_logs
