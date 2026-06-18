from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from .. import models
from ..schemas import venda as schemas_venda
from . import crud_produto

def create_venda(db: Session, venda: schemas_venda.VendaCreate, usuario_id: int):
    """
    Cria um registo de uma nova venda, validando o stock e atualizando o inventário.
    A operação é transacional: ou tudo é bem-sucedido, ou nada é alterado.
    """
    total_calculado = 0
    produtos_para_atualizar = []

    # Inicia uma transação (garantida pelo try/except e o commit/rollback)
    try:
        # 1. Validar stock e calcular o total
        for item in venda.itens:
            produto_db = crud_produto.get_produto(db, produto_id=item.produto_id)
            
            if not produto_db:
                raise HTTPException(status_code=404, detail=f"Produto com ID {item.produto_id} não encontrado.")
            
            if produto_db.estoque < item.quantidade:
                raise HTTPException(
                    status_code=400, 
                    detail=f"Stock insuficiente para '{produto_db.nome}'. Disponível: {produto_db.estoque}, Pedido: {item.quantidade}."
                )
            
            subtotal_item = (produto_db.preco_venda * item.quantidade) - item.desconto_item
            total_calculado += subtotal_item
            
            # Guarda a referência para atualizar o stock depois
            produtos_para_atualizar.append({'db_obj': produto_db, 'quantidade_vendida': item.quantidade})

        total_final = total_calculado - venda.desconto_total
        if total_final < 0:
            total_final = 0

        # 2. Criar a entrada da Venda
        db_venda = models.Venda(
            usuario_id=usuario_id,
            total_venda=total_final,
            metodo_pagamento=venda.metodo_pagamento,
            desconto_total=venda.desconto_total
        )
        db.add(db_venda)
        db.flush() # Atribui um ID à db_venda para ser usado nos itens

        # 3. Criar os Itens da Venda e atualizar o stock
        for item_venda, info_produto in zip(venda.itens, produtos_para_atualizar):
            db_item = models.ItemVenda(
                venda_id=db_venda.id,
                produto_id=item_venda.produto_id,
                quantidade=item_venda.quantidade,
                preco_unitario=info_produto['db_obj'].preco_venda, # Preço do produto no momento da venda
                desconto_item=item_venda.desconto_item
            )
            db.add(db_item)
            
            # Atualiza o stock do produto
            info_produto['db_obj'].estoque -= info_produto['quantidade_vendida']

        # 4. Confirmar a transação
        db.commit()
        db.refresh(db_venda)
        return db_venda

    except HTTPException as e:
        db.rollback() # Desfaz todas as alterações
        raise e
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Ocorreu um erro interno ao processar a venda: {str(e)}")
