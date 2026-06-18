# Em: backend/app/schemas/venda.py
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
from .usuario import Usuario  # <-- 1. ADICIONAR ESTA IMPORTAÇÃO

# --- Schemas para Itens de Venda ---

class ItemVendaBase(BaseModel):
    produto_id: int
    quantidade: float # Mudar de int para float

class ItemVendaCreate(ItemVendaBase):
    desconto_item: float = 0

class ItemVenda(ItemVendaBase):
    id: int
    venda_id: int
    preco_unitario: float
    desconto_item: float

    class Config:
        from_attributes = True

# --- Schemas para Vendas ---

class VendaBase(BaseModel):
    metodo_pagamento: str
    desconto_total: float = 0
    # cliente_id: Optional[int] = None

class VendaCreate(VendaBase):
    itens: List[ItemVendaCreate]

class Venda(VendaBase):
    id: int
    usuario_id: int
    data_venda: datetime
    total_venda: float
    itens: List[ItemVenda] = []
    usuario: Usuario  # <-- 2. ADICIONAR ESTE CAMPO

    class Config:
        from_attributes = True
