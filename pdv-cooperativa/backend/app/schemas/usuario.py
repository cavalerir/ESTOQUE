from pydantic import BaseModel

# --- Schemas Pydantic para Utilizadores ---

class UsuarioBase(BaseModel):
    """Schema base para utilizador, com os campos comuns."""
    nome_usuario: str
    nivel_acesso: str = 'vendedor'

class UsuarioCreate(UsuarioBase):
    """Schema para a criação de um novo utilizador. Recebe a senha em texto plano."""
    password: str

class Usuario(UsuarioBase):
    """Schema para retornar os dados de um utilizador da API (sem a senha)."""
    id: int
    senha_alterada: bool

    class Config:
        from_attributes = True
