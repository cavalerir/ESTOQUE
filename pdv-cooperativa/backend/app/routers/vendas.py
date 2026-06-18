from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from ..crud import crud_venda
from ..schemas import venda as schemas_venda, usuario as schemas_usuario
from ..database import get_db
from ..security import get_current_user

router = APIRouter(
    prefix="/vendas",
    tags=["Vendas"],
    responses={404: {"description": "Not found"}},
)

@router.post("/", response_model=schemas_venda.Venda, status_code=201, summary="Registar uma nova venda")
def registar_venda(
    venda: schemas_venda.VendaCreate, 
    db: Session = Depends(get_db), 
    current_user: schemas_usuario.Usuario = Depends(get_current_user)
):
    """
    Cria um novo registo de venda no sistema.

    - **Requer token de autenticação.**
    - O corpo da requisição deve conter os detalhes da venda, incluindo uma lista de itens.
    - O stock dos produtos é verificado e atualizado atomicamente.
    """
    return crud_venda.create_venda(db=db, venda=venda, usuario_id=current_user.id)
