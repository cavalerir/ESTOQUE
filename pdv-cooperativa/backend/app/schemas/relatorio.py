# Em: backend/app/schemas/relatorio.py
from pydantic import BaseModel
from typing import List
from .venda import Venda # Reutiliza o schema de Venda que já temos

# --- Schemas Pydantic para Relatórios ---

class RelatorioVendas(BaseModel):
    total_bruto: float
    total_descontos: float
    total_liquido: float
    numero_vendas: int
    vendas: List[Venda] # Uma lista com os detalhes de cada venda

    class Config:
        from_attributes = True
