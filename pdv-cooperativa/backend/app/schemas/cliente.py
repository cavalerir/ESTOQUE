# Em: backend/app/schemas/cliente.py
from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

# --- Schemas Pydantic para Clientes ---

# Schema base com os campos comuns que podem ser partilhados
class ClienteBase(BaseModel):
    nome: str
    email: Optional[EmailStr] = None
    telefone: Optional[str] = None

# Schema para a criação de um novo cliente (o que a API vai receber)
class ClienteCreate(ClienteBase):
    pass

# Schema para a atualização (pode ser o mesmo que o base por agora)
class ClienteUpdate(ClienteBase):
    pass

# Schema para retornar os dados de um cliente da API (inclui campos gerados pela DB)
class Cliente(ClienteBase):
    id: int
    data_registo: datetime

    class Config:
        from_attributes = True
