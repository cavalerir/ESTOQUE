# Em: backend/app/schemas/log.py
from pydantic import BaseModel
from typing import Optional
from datetime import datetime

# --- Schemas Pydantic para Logs ---

class LogBase(BaseModel):
    acao: str
    detalhes: Optional[str] = None

class LogCreate(LogBase):
    usuario_id: int

# Schema para retornar os dados de um log, incluindo o nome do utilizador
class Log(LogBase):
    id: int
    timestamp: datetime
    
    # Para podermos mostrar o nome do utilizador que fez a ação
    nome_usuario: str 

    class Config:
        from_attributes = True
