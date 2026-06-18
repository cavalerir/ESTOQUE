# Em: backend/app/crud/crud_relatorio.py
from sqlalchemy.orm import Session, joinedload
from sqlalchemy import func, and_
from datetime import datetime
from .. import models

def get_relatorio_vendas(db: Session, data_inicio: datetime, data_fim: datetime):
    """
    Busca dados de vendas dentro de um intervalo de datas para gerar um relatório.
    """
    query = db.query(models.Venda).filter(
        and_(
            models.Venda.data_venda >= data_inicio,
            models.Venda.data_venda <= data_fim
        )
    ).options(
        joinedload(models.Venda.itens).joinedload(models.ItemVenda.produto),
        joinedload(models.Venda.usuario)
    ).order_by(models.Venda.data_venda.desc())

    vendas_periodo = query.all()

    # Cálculos para o sumário
    total_liquido = sum(v.total_venda for v in vendas_periodo)
    total_descontos = sum(v.desconto_total for v in vendas_periodo)
    
    # O total bruto é a soma do total líquido com todos os descontos aplicados (total da venda + desconto total da venda)
    # E também a soma dos descontos por item
    descontos_itens = sum(item.desconto_item for venda in vendas_periodo for item in venda.itens)
    total_bruto = total_liquido + total_descontos + descontos_itens
    
    numero_vendas = len(vendas_periodo)

    return {
        "total_bruto": total_bruto,
        "total_descontos": total_descontos + descontos_itens,
        "total_liquido": total_liquido,
        "numero_vendas": numero_vendas,
        "vendas": vendas_periodo
    }
