# Em: backend/app/crud/crud_dashboard.py
from sqlalchemy.orm import Session
from sqlalchemy import func
from datetime import date
from .. import models

def get_dashboard_kpis(db: Session):
    # Data de hoje
    today = date.today()

    # 1. Total de vendas do dia
    total_vendas_dia = db.query(func.sum(models.Venda.total_venda)).filter(
        func.date(models.Venda.data_venda) == today
    ).scalar() or 0.0

    # 2. Produtos com baixo stock
    produtos_baixo_estoque = db.query(models.Produto).filter(
        models.Produto.estoque <= models.Produto.stock_minimo
    ).count()

    # 3. Novos clientes no mês (funcionalidade futura, por agora retorna 0)
    novos_clientes_mes = 0

    return {
        "total_vendas_dia": total_vendas_dia,
        "produtos_baixo_estoque": produtos_baixo_estoque,
        "novos_clientes_mes": novos_clientes_mes
    }
