# Em: backend/app/routers/utilizadores.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
# --- 1. AJUSTAR A IMPORTAÇÃO DO CRUD ---
from ..crud import crud_usuario, crud_log
from .. import models
from ..schemas import usuario as schemas_usuario
from ..database import get_db
from ..security import get_current_user

router = APIRouter(
    prefix="/utilizadores",
    tags=["Utilizadores"],
    dependencies=[Depends(get_current_user)],
    responses={404: {"description": "Not found"}},
)

def get_admin_supervisor(current_user: models.Usuario = Depends(get_current_user)):
    if current_user.nivel_acesso not in ['dono', 'supervisor']:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Acesso negado. Permissão de Dono ou Supervisor necessária."
        )
    return current_user

@router.post("/", response_model=schemas_usuario.Usuario, dependencies=[Depends(get_admin_supervisor)])
def criar_utilizador(
    user_in: schemas_usuario.UsuarioCreate,
    db: Session = Depends(get_db),
    current_user: models.Usuario = Depends(get_current_user)):
    db_user = crud_usuario.get_usuario_by_nome(db, nome=user_in.nome_usuario)
    if db_user:
        raise HTTPException(status_code=400, detail="Nome de utilizador já em uso.")
    
    if user_in.nivel_acesso == 'dono' and current_user.nivel_acesso != 'dono':
        raise HTTPException(status_code=403, detail="Apenas o 'dono' pode criar outros donos.")
    
    return crud_usuario.create_usuario(db=db, usuario=user_in, current_user_id=current_user.id)

@router.get("/", response_model=List[schemas_usuario.Usuario], dependencies=[Depends(get_admin_supervisor)])
def ler_utilizadores(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    users = crud_usuario.get_utilizadores(db, skip=skip, limit=limit)
    return users

@router.put("/{user_id}", response_model=schemas_usuario.Usuario, dependencies=[Depends(get_admin_supervisor)])
def atualizar_utilizador(
    user_id: int, 
    user_in: schemas_usuario.UsuarioCreate, 
    db: Session = Depends(get_db),
    current_user: models.Usuario = Depends(get_current_user)):
    db_user = crud_usuario.get_usuario(db, usuario_id=user_id)
    if not db_user:
        raise HTTPException(status_code=404, detail="Utilizador não encontrado")

    if current_user.nivel_acesso == 'supervisor' and db_user.nivel_acesso in ['dono', 'supervisor']:
        raise HTTPException(status_code=403, detail="Supervisor não pode editar contas de nível igual ou superior.")

    if db_user.nivel_acesso == 'dono' and user_in.nivel_acesso != 'dono':
        raise HTTPException(status_code=403, detail="O nível de acesso do 'dono' não pode ser alterado.")
    
    if user_in.nome_usuario != db_user.nome_usuario:
        existing_user = crud_usuario.get_usuario_by_nome(db, nome=user_in.nome_usuario)
        if existing_user:
            raise HTTPException(status_code=400, detail="Nome de utilizador já em uso.")

    return crud_usuario.update_usuario(db=db, db_usuario=db_user, usuario_in=user_in, current_user_id=current_user.id)

@router.delete("/{user_id}", response_model=schemas_usuario.Usuario, dependencies=[Depends(get_admin_supervisor)])
def apagar_utilizador(user_id: int, db: Session = Depends(get_db), current_user: models.Usuario = Depends(get_admin_supervisor)):
    db_user = crud_usuario.get_usuario(db, usuario_id=user_id)
    if not db_user:
        raise HTTPException(status_code=404, detail="Utilizador não encontrado")

    if current_user.id == user_id:
        raise HTTPException(status_code=400, detail="Não pode apagar a sua própria conta.")
    
    if current_user.nivel_acesso == 'supervisor' and db_user.nivel_acesso in ['dono', 'supervisor']:
        raise HTTPException(status_code=403, detail="Supervisor não pode apagar contas de nível igual ou superior.")
        
    return crud_usuario.delete_usuario(db=db, usuario_id=user_id, current_user_id=current_user.id)

