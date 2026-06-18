// Em: src/pages/Vendas.js
import React, { useState, useEffect, useMemo } from 'react';
import api from '../services/api';
import './Vendas.css';

function Vendas() {
  const [produtos, setProdutos] = useState([]);
  const [termoPesquisa, setTermoPesquisa] = useState('');
  const [carrinho, setCarrinho] = useState([]);
  const [erro, setErro] = useState('');
  const [sucesso, setSucesso] = useState('');
  const [registando, setRegistando] = useState(false);
  
  // --- 1. ADICIONAR NOVO ESTADO PARA O DESCONTO TOTAL ---
  const [descontoTotal, setDescontoTotal] = useState(0);


  // ... (função fetchProdutos e useEffect existentes) ...
  const fetchProdutos = async () => {
    try {
      const response = await api.get('/produtos?limit=500');
      setProdutos(response.data);
    } catch (error) {
      console.error("Erro ao buscar produtos:", error);
      setErro("Não foi possível carregar os produtos.");
    }
  };

  useEffect(() => {
    fetchProdutos();
  }, []);


  const produtosFiltrados = useMemo(() => {
    if (!termoPesquisa) {
      return produtos;
    }
    return produtos.filter(p =>
      p.nome.toLowerCase().includes(termoPesquisa.toLowerCase()) ||
      (p.sku && p.sku.toLowerCase().includes(termoPesquisa.toLowerCase()))
    );
  }, [produtos, termoPesquisa]);

  // Calcula o subtotal (antes do desconto total)
  const subTotalCarrinho = useMemo(() => {
    return carrinho.reduce((total, item) => {
      const subtotalItem = item.quantidade * item.preco_venda;
      const subtotalComDesconto = subtotalItem - (item.desconto_item || 0);
      return total + subtotalComDesconto;
    }, 0);
  }, [carrinho]);

  // --- 2. MODIFICAR O CÁLCULO DO TOTAL PARA INCLUIR O DESCONTO ---
  const totalCarrinho = useMemo(() => {
      const total = subTotalCarrinho - descontoTotal;
      return total > 0 ? total : 0;
  }, [subTotalCarrinho, descontoTotal]);


  // ... (funções adicionarAoCarrinho, removerDoCarrinho existentes) ...
  const adicionarAoCarrinho = (produto, quantidade) => {
    setSucesso('');
    setErro('');
    if (quantidade <= 0) return;

    const itemExistente = carrinho.find(item => item.id === produto.id);

    if (quantidade > produto.estoque) {
        setErro(`Estoque disponível para ${produto.nome}: ${produto.estoque}`);
        return;
    }

    if (itemExistente) {
      const novaQuantidade = itemExistente.quantidade + quantidade;
      if (novaQuantidade > produto.estoque) {
        setErro(`Estoque disponível para ${produto.nome}: ${produto.estoque}`);
        return;
      }
      setCarrinho(carrinho.map(item =>
        item.id === produto.id ? { ...item, quantidade: novaQuantidade } : item
      ));
    } else {
      setCarrinho([...carrinho, { ...produto, quantidade: quantidade, desconto_item: 0 }]);
    }
  };

  const removerDoCarrinho = (produtoId) => {
    setCarrinho(carrinho.filter(item => item.id !== produtoId));
  };


  const limparCarrinho = () => {
    setCarrinho([]);
    setDescontoTotal(0); // Limpa também o desconto
    setSucesso('');
    setErro('');
  };

  const ajustarQuantidade = (produtoId, delta) => {
    setCarrinho(carrinho.map(item => {
      if (item.id === produtoId) {
        const novaQuantidade = item.quantidade + delta;
        
        if (novaQuantidade > item.estoque) {
          setErro(`Estoque máximo atingido para ${item.nome}: ${item.estoque}`);
          return item;
        }
        
        return novaQuantidade > 0 ? { ...item, quantidade: novaQuantidade } : null;
      }
      return item;
    }).filter(Boolean));
  };

    // --- 1. SUBSTITUIR ESTA FUNÇÃO PELA VERSÃO CORRIGIDA ---
    const aplicarDesconto = (produtoId) => {
        const item = carrinho.find(p => p.id === produtoId);
        if (!item) return;

        const subtotal = item.quantidade * item.preco_venda;
        const descontoStr = prompt(`Aplicar desconto para "${item.nome}" (Subtotal: R$ ${subtotal.toFixed(2)}).\nUse '%' para percentagem (ex: 15%) ou apenas o número para um valor fixo (ex: 10).`);
        
        if (descontoStr === null || descontoStr.trim() === '') return;

        let descontoCalculado = 0;
        const valorLimpo = descontoStr.replace(',', '.');

        if (valorLimpo.includes('%')) {
            const percentagem = parseFloat(valorLimpo.replace('%', ''));
            if (isNaN(percentagem) || percentagem < 0) {
                setErro("Percentagem de desconto inválida.");
                return;
            }
            // LÓGICA CORRIGIDA: Usa Math.floor para arredondar o desconto para baixo
            descontoCalculado = Math.floor(((subtotal * percentagem) / 100) * 100) / 100;
        } else {
            const valorFixo = parseFloat(valorLimpo);
            if (isNaN(valorFixo) || valorFixo < 0) {
                setErro("Valor de desconto inválido.");
                return;
            }
            descontoCalculado = valorFixo;
        }
        
        if (descontoCalculado > subtotal) {
          setErro(`O desconto (R$ ${descontoCalculado.toFixed(2)}) não pode ser maior que o subtotal do item (R$ ${subtotal.toFixed(2)}).`);
          return;
        }

        setCarrinho(carrinho.map(p => 
          p.id === produtoId ? { ...p, desconto_item: descontoCalculado } : p
        ));
        setErro('');
    };

    // --- 2. SUBSTITUIR ESTA FUNÇÃO PELA VERSÃO CORRIGIDA ---
    const handleAplicarDescontoTotal = () => {
        if (carrinho.length === 0) return;

        const descontoStr = prompt(`Aplicar desconto sobre o subtotal de R$ ${subTotalCarrinho.toFixed(2)}.\nUse '%' para percentagem (ex: 15%) ou apenas o número para um valor fixo (ex: 10).`);
        if (descontoStr === null || descontoStr.trim() === '') return;
        
        let descontoCalculado = 0;
        const valorLimpo = descontoStr.replace(',', '.');

        if (valorLimpo.includes('%')) {
            const percentagem = parseFloat(valorLimpo.replace('%', ''));
            if (isNaN(percentagem) || percentagem < 0) {
                setErro("Percentagem de desconto inválida.");
                return;
            }
            // LÓGICA CORRIGIDA: Usa Math.floor para arredondar o desconto para baixo
            descontoCalculado = Math.floor(((subTotalCarrinho * percentagem) / 100) * 100) / 100;
        } else {
            const valorFixo = parseFloat(valorLimpo);
            if (isNaN(valorFixo) || valorFixo < 0) {
                setErro("Valor de desconto inválido.");
                return;
            }
            descontoCalculado = valorFixo;
        }

        if (descontoCalculado > subTotalCarrinho) {
          setErro(`O desconto (R$ ${descontoCalculado.toFixed(2)}) não pode ser maior que o subtotal da venda (R$ ${subTotalCarrinho.toFixed(2)}).`);
          return;
        }

        setDescontoTotal(descontoCalculado);
        setErro('');
    };

  const registarVenda = async () => {
    if (carrinho.length === 0) {
      setErro("O carrinho está vazio.");
      return;
    }

    if (descontoTotal > 0) {
        if (!window.confirm(`Confirma a venda com um desconto total de R$ ${descontoTotal.toFixed(2)}?`)) {
            return;
        }
    }

    setRegistando(true);
    setErro('');
    setSucesso('');

    const vendaParaCriar = {
      metodo_pagamento: "Dinheiro",
      desconto_total: descontoTotal,
      itens: carrinho.map(item => ({
        produto_id: item.id,
        quantidade: item.quantidade,
        desconto_item: item.desconto_item || 0
      }))
    };

    try {
      const response = await api.post('/vendas/', vendaParaCriar);
      setSucesso(`Venda #${response.data.id} registada com sucesso!`);
      limparCarrinho();
      fetchProdutos();
    } catch (error) {
      console.error("Erro ao registar venda:", error);
      setErro(error.response?.data?.detail || "Ocorreu um erro ao finalizar a venda.");
    } finally {
      setRegistando(false);
    }
  };

  const handleAdicionarComQuantidade = (produto) => {
    const quantidadeStr = prompt(`Qual a quantidade de "${produto.nome}"? (Unidade: ${produto.unidade}, Estoque: ${produto.estoque})`);
    if (quantidadeStr) {
      const quantidade = parseFloat(quantidadeStr.replace(',', '.'));
      if (!isNaN(quantidade) && quantidade > 0) {
        adicionarAoCarrinho(produto, quantidade);
      }
    }
  };


  return (
    <div className="vendas-container">
      <div className="painel-produtos">
        <h3>Produtos</h3>
        <input
          type="text"
          placeholder="Pesquisar por nome ou SKU..."
          className="pesquisa-input"
          value={termoPesquisa}
          onChange={(e) => setTermoPesquisa(e.target.value)}
        />
        <div className="lista-produtos">
          <table>
            <thead>
              <tr>
                <th>Nome</th>
                <th>Preço</th>
                <th>Stock</th>
                <th>Unidade</th>
              </tr>
            </thead>
            <tbody>
              {produtosFiltrados.map(produto => (
                <tr key={produto.id} onDoubleClick={() => handleAdicionarComQuantidade(produto)} title="Clique duplo para adicionar ao carrinho">
                  <td>{produto.nome}</td>
                  <td>R$ {produto.preco_venda.toFixed(2)}</td>
                  <td>{produto.estoque}</td>
                  <td>{produto.unidade}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>


      <div className="painel-carrinho">
        <h3>Carrinho de Compras</h3>
        <div className="lista-carrinho-flex">
          <div className="cart-row header">
            <div className="cart-col col-produto">Produto</div>
            <div className="cart-col col-qtd">Qtd</div>
            <div className="cart-col col-preco">Preço Unit.</div>
            <div className="cart-col col-subtotal">Subtotal</div>
            <div className="cart-col col-acoes">Ações</div>
          </div>
          <div className="cart-body">
            {carrinho.map(item => (
              <div key={item.id} className="cart-row">
                <div className="cart-col col-produto">{item.nome}</div>
                <div className="cart-col col-qtd">
                  <div className="quantidade-controls">
                    <button onClick={() => ajustarQuantidade(item.id, -1)}>-</button>
                    <span>{item.quantidade}</span>
                    <button onClick={() => ajustarQuantidade(item.id, 1)}>+</button>
                  </div>
                </div>
                <div className="cart-col col-preco">R$ {item.preco_venda.toFixed(2)}</div>
                <div className="cart-col col-subtotal">
                  R$ {(item.quantidade * item.preco_venda - (item.desconto_item || 0)).toFixed(2)}
                  {item.desconto_item > 0 && (
                    <span className="desconto-info"> (desconto de R$ {item.desconto_item.toFixed(2)})</span>
                  )}
                </div>
                <div className="cart-col col-acoes">
                  <div className="actions-carrinho">
                    <button onClick={() => aplicarDesconto(item.id)} className="btn-desconto">Desconto</button>
                    <button onClick={() => removerDoCarrinho(item.id)} className="btn-remover">Remover</button>
                  </div>
                </div>
              </div>
            ))}
          </div>
        </div>
        
        <div className="rodape-carrinho">
          <div className="sumario-venda">
            <div className="linha-sumario">
              <span>Subtotal:</span>
              <span>R$ {subTotalCarrinho.toFixed(2)}</span>
            </div>
            {descontoTotal > 0 && (
              <div className="linha-sumario desconto">
                <span>Desconto Total:</span>
                <span>- R$ {descontoTotal.toFixed(2)}</span>
              </div>
            )}
            <div className="linha-sumario total">
              <span>Total:</span>
              <span>R$ {totalCarrinho.toFixed(2)}</span>
            </div>
          </div>

          {erro && <div className="mensagem erro">{erro}</div>}
          {sucesso && <div className="mensagem sucesso">{sucesso}</div>}

          <div className="botoes-acao">
            <button onClick={handleAplicarDescontoTotal} className="btn-desconto-total" disabled={registando || carrinho.length === 0}>
              Aplicar Desconto
            </button>
            <button onClick={limparCarrinho} className="btn-limpar" disabled={registando}>
              Limpar
            </button>
            <button onClick={registarVenda} className="btn-finalizar" disabled={registando || carrinho.length === 0}>
              {registando ? 'A registar...' : 'Finalizar Venda'}
            </button>
          </div>
        </div>
      </div>
    </div>
  );
}
export default Vendas;

