# Em: backend/app/routers/relatorios.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from datetime import date, datetime, time
# --- 1. AJUSTAR A IMPORTAÇÃO DO CRUD ---
from ..crud import crud_relatorio
from ..schemas import relatorio as schemas_relatorio
from ..database import get_db
from .utilizadores import get_admin_supervisor

router = APIRouter(
    prefix="/relatorios",
    tags=["Relatórios"],
    dependencies=[Depends(get_admin_supervisor)],
    responses={403: {"description": "Acesso negado"}},
)

@router.get("/vendas", response_model=schemas_relatorio.RelatorioVendas, summary="Gerar relatório de vendas")
def gerar_relatorio_vendas(
    data_inicio: date, 
    data_fim: date, 
    db: Session = Depends(get_db)):
    """
    Retorna um relatório de vendas detalhado para um intervalo de datas.
    - **Requer permissão de 'dono' ou 'supervisor'.**
    """
    datetime_inicio = datetime.combine(data_inicio, time.min)
    datetime_fim = datetime.combine(data_fim, time.max)
    
    # --- 2. AJUSTAR A CHAMADA DA FUNÇÃO ---
    relatorio = crud_relatorio.get_relatorio_vendas(db, data_inicio=datetime_inicio, data_fim=datetime_fim)
    return relatorio

