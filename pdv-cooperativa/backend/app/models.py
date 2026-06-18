# Em: backend/app/models.py
from sqlalchemy import Boolean, Column, ForeignKey, Integer, String, Float, Text, DateTime
from sqlalchemy.orm import relationship
from .database import Base
from datetime import datetime

class Categoria(Base):
    __tablename__ = "categorias"
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, unique=True, index=True, nullable=False)
    produtos = relationship("Produto", back_populates="categoria")

class Produto(Base):
    __tablename__ = "produtos"
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, index=True, nullable=False)
    descricao = Column(Text, nullable=True)
    preco_venda = Column(Float, nullable=False)
    preco_custo = Column(Float, nullable=False, default=0)
    sku = Column(String, unique=True, index=True, nullable=True)
    unidade = Column(String, nullable=False, default='un')
    estoque = Column(Float, nullable=False)
    stock_minimo = Column(Integer, nullable=False, default=0)
    imagem_url = Column(String, nullable=True)
    categoria_id = Column(Integer, ForeignKey("categorias.id"), nullable=True)
    
    categoria = relationship("Categoria", back_populates="produtos")
    itens_venda = relationship("ItemVenda", back_populates="produto")

class Usuario(Base):
    __tablename__ = "usuarios"
    id = Column(Integer, primary_key=True, index=True)
    nome_usuario = Column(String, unique=True, index=True, nullable=False)
    senha_hash = Column(String, nullable=False)
    nivel_acesso = Column(String, default='vendedor')
    senha_alterada = Column(Boolean, default=False)
    vendas = relationship("Venda", back_populates="usuario")
    
    # Relação com os logs
    logs = relationship("Log", back_populates="usuario")

class Venda(Base):
    __tablename__ = "vendas"
    id = Column(Integer, primary_key=True, index=True)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"), nullable=False)
    cliente_id = Column(Integer, ForeignKey("clientes.id"), nullable=True)
    data_venda = Column(DateTime, default=datetime.now)
    total_venda = Column(Float, nullable=False)
    metodo_pagamento = Column(String)
    desconto_total = Column(Float)
    
    usuario = relationship("Usuario", back_populates="vendas")
    cliente = relationship("Cliente", back_populates="vendas")
    itens = relationship("ItemVenda", back_populates="venda")

class ItemVenda(Base):
    __tablename__ = "itens_venda"
    id = Column(Integer, primary_key=True, index=True)
    venda_id = Column(Integer, ForeignKey("vendas.id"), nullable=False)
    produto_id = Column(Integer, ForeignKey("produtos.id"), nullable=False)
    quantidade = Column(Float, nullable=False)
    preco_unitario = Column(Float, nullable=False)
    desconto_item = Column(Float, default=0)

    venda = relationship("Venda", back_populates="itens")
    produto = relationship("Produto", back_populates="itens_venda")

class Cliente(Base):
    __tablename__ = "clientes"
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, index=True, nullable=False)
    email = Column(String, unique=True, index=True, nullable=True)
    telefone = Column(String, nullable=True)
    data_registo = Column(DateTime, default=datetime.now)

    vendas = relationship("Venda", back_populates="cliente")

class Log(Base):
    __tablename__ = "logs"
    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime, default=datetime.now)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"), nullable=False)
    acao = Column(String, nullable=False)
    detalhes = Column(Text, nullable=True)

    usuario = relationship("Usuario", back_populates="logs")

