from pydantic import BaseModel
from typing import Optional

# --- Schemas Pydantic para Tokens JWT ---

class Token(BaseModel):
    """Schema para o token de acesso retornado no login."""
    access_token: str
    token_type: str

class TokenData(BaseModel):
    """Schema para os dados contidos dentro do token JWT."""
    username: Optional[str] = None
