from pydantic import BaseModel
from typing import Optional

class ProdutoBase(BaseModel):
    nome: str
    descricao: Optional[str] = None
    preco_venda: float
    preco_custo: float = 0
    sku: Optional[str] = None
    unidade: str = 'un'
    estoque: float
    stock_minimo: int = 0
    categoria_id: Optional[int] = None
    
    # --- ADICIONA O NOVO CAMPO AQUI ---
    imagem_url: Optional[str] = None

class ProdutoCreate(ProdutoBase):
    pass

class ProdutoUpdate(ProdutoBase):
    pass

class Produto(ProdutoBase):
    id: int

    class Config:
        orm_mode = True

