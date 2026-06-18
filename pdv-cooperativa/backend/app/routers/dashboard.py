# Em: backend/app/routers/dashboard.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import get_db
from ..schemas import dashboard as schemas_dashboard, usuario as schemas_usuario
from ..crud import crud_dashboard
from ..security import get_current_user

router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard"],
    dependencies=[Depends(get_current_user)], # Protege todas as rotas neste router
    responses={404: {"description": "Not found"}},
)

@router.get("/", response_model=schemas_dashboard.DashboardKPIs, summary="Obter KPIs do Dashboard")
def get_kpis(db: Session = Depends(get_db)):
    """
    Retorna os principais indicadores de desempenho (KPIs) para o dashboard.
    - **Requer token de autenticação.**
    """
    return crud_dashboard.get_dashboard_kpis(db)
