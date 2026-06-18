# Em: backend/app/schemas/dashboard.py
from pydantic import BaseModel

class DashboardKPIs(BaseModel):
    total_vendas_dia: float
    novos_clientes_mes: int # Vamos adicionar este no futuro, por agora será 0
    produtos_baixo_estoque: int

    class Config:
        from_attributes = True
