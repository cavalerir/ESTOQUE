from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from datetime import timedelta

from ..crud import crud_usuario
from ..schemas import usuario as schemas_usuario, token as schemas_token
from ..security import create_access_token, verify_password, ACCESS_TOKEN_EXPIRE_MINUTES, get_current_user
from ..database import get_db

router = APIRouter(
    tags=["Autenticação"]
)

@router.post("/token", response_model=schemas_token.Token, summary="Obter token de acesso")
def login_for_access_token(db: Session = Depends(get_db), form_data: OAuth2PasswordRequestForm = Depends()):
    """
    Autentica um utilizador e retorna um token de acesso JWT.
    """
    user = crud_usuario.get_usuario_by_nome(db, nome=form_data.username)
    if not user or not verify_password(form_data.password, user.senha_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Nome de utilizador ou palavra-passe incorretos",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.nome_usuario}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}

@router.post("/usuarios/", response_model=schemas_usuario.Usuario, status_code=201, summary="Criar um novo utilizador")
def criar_novo_usuario(usuario: schemas_usuario.UsuarioCreate, db: Session = Depends(get_db)):
    """
    Endpoint público para criar um novo utilizador.
    """
    db_user = crud_usuario.get_usuario_by_nome(db, nome=usuario.nome_usuario)
    if db_user:
        raise HTTPException(status_code=400, detail="Nome de utilizador já registado")
    return crud_usuario.create_usuario(db=db, usuario=usuario)

@router.get("/usuarios/me", response_model=schemas_usuario.Usuario, summary="Obter dados do utilizador atual")
def read_users_me(current_user: schemas_usuario.Usuario = Depends(get_current_user)):
    """
    Retorna os dados do utilizador atualmente autenticado.
    - **Requer token de autenticação.**
    """
    return current_user
