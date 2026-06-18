import React, { useState, useEffect } from 'react';
import api from '../services/api';
import './Produtos.css';

// --- COMPONENTE DO MODAL ---
const ProductModal = ({ produto, onClose, onSave, categorias, isSaving }) => {
  const [formData, setFormData] = useState({
    nome: '',
    descricao: '',
    preco_venda: 0.0,
    preco_custo: 0.0,
    sku: '',
    unidade: 'un',
    estoque: 0,
    stock_minimo: 0,
    imagem_url: '',
    categoria_id: produto?.categoria_id || '',
    ...produto,
  });

  const unidades = ['un', 'kg', 'g', 'L', 'ml', 'dúzia'];

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({ ...prev, [name]: value }));
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    onSave(formData);
  };

  return (
    <div className="modal-backdrop">
      <div className="modal-content">
        <h2>{produto ? 'Editar Produto' : 'Adicionar Novo Produto'}</h2>
        <form onSubmit={handleSubmit} className="product-form">
          <div className="form-grid">
            <div className="input-group">
              <label>Nome do Produto</label>
              <input name="nome" value={formData.nome} onChange={handleChange} required disabled={isSaving} />
            </div>
            <div className="input-group">
              <label>SKU</label>
              <input name="sku" value={formData.sku || ''} onChange={handleChange} disabled={isSaving} />
            </div>
            <div className="input-group">
              <label>Preço de Venda</label>
              <input name="preco_venda" type="number" value={formData.preco_venda} onChange={handleChange} step="0.01" required disabled={isSaving} />
            </div>
            <div className="input-group">
              <label>Preço de Custo</label>
              <input name="preco_custo" type="number" value={formData.preco_custo} onChange={handleChange} step="0.01" disabled={isSaving} />
            </div>
            <div className="input-group">
              <label>Unidade de Venda</label>
              <select name="unidade" value={formData.unidade || 'un'} onChange={handleChange} disabled={isSaving}>
                {unidades.map(un => <option key={un} value={un}>{un}</option>)}
              </select>
            </div>
            <div className="input-group">
              <label>Estoque</label>
              <input name="estoque" type="number" value={formData.estoque} onChange={handleChange} step="0.001" required disabled={isSaving} />
            </div>
            <div className="input-group">
              <label>Estoque Mínimo</label>
              <input name="stock_minimo" type="number" value={formData.stock_minimo} onChange={handleChange} disabled={isSaving} />
            </div>
            <div className="input-group">
              <label>Categoria</label>
              <select name="categoria_id" value={formData.categoria_id || ''} onChange={handleChange} disabled={isSaving}>
                <option value="">Sem Categoria</option>
                {categorias.map(cat => <option key={cat.id} value={cat.id}>{cat.nome}</option>)}
              </select>
            </div>
            
            <div className="input-group full-width">
              <label>URL da Imagem</label>
              <input name="imagem_url" value={formData.imagem_url || ''} onChange={handleChange} disabled={isSaving} placeholder="https://exemplo.com/imagem.png" />
            </div>

            <div className="input-group full-width">
              <label>Descrição</label>
              <textarea name="descricao" value={formData.descricao || ''} onChange={handleChange} rows="3" disabled={isSaving}></textarea>
            </div>
          </div>
          <div className="modal-actions">
            <button type="button" onClick={onClose} disabled={isSaving}>Cancelar</button>
            <button type="submit" disabled={isSaving}>
              {isSaving ? 'A guardar...' : 'Salvar'}
            </button>
          </div>
        </form>
      </div>
    </div>
  );
};

// --- COMPONENTE PRINCIPAL DA PÁGINA ---
function Produtos() {
  const [produtos, setProdutos] = useState([]);
  const [categorias, setCategorias] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  
  const [isModalOpen, setIsModalOpen] = useState(false);
  const [produtoSelecionado, setProdutoSelecionado] = useState(null);
  
  const [isSaving, setIsSaving] = useState(false);
  const [deletingId, setDeletingId] = useState(null);

  const fetchProdutos = async () => {
    try {
      setLoading(true);
      const [produtosRes, categoriasRes] = await Promise.all([
        api.get('/produtos?limit=500'),
        api.get('/categorias?limit=500')
      ]);
      setProdutos(produtosRes.data);
      setCategorias(categoriasRes.data);
    } catch (err) {
      setError('Erro ao carregar dados.');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchProdutos();
  }, []);

  const handleOpenModal = (produto = null) => {
    setProdutoSelecionado(produto);
    setIsModalOpen(true);
  };

  const handleCloseModal = () => {
    setIsModalOpen(false);
    setProdutoSelecionado(null);
    setError('');
  };

  const handleSaveProduto = async (data) => {
    const produtoData = {
      ...data,
      preco_venda: parseFloat(data.preco_venda),
      preco_custo: parseFloat(data.preco_custo),
      estoque: parseFloat(data.estoque),
      stock_minimo: parseInt(data.stock_minimo, 10),
      categoria_id: data.categoria_id ? parseInt(data.categoria_id, 10) : null,
    };
    
    setIsSaving(true);
    setError('');
    try {
      if (produtoSelecionado?.id) {
        await api.put(`/produtos/${produtoSelecionado.id}`, produtoData);
      } else {
        await api.post('/produtos/', produtoData);
      }
      handleCloseModal();
      fetchProdutos();
    } catch (err) {
        setError(err.response?.data?.detail || 'Erro ao salvar produto.');
    } finally {
      setIsSaving(false);
    }
  };

  const handleDeleteProduto = async (produtoId) => {
    if (window.confirm('Tem a certeza que deseja apagar este produto?')) {
        setDeletingId(produtoId);
        setError('');
        try {
            await api.delete(`/produtos/${produtoId}`);
            fetchProdutos();
        } catch (err) {
            setError(err.response?.data?.detail || 'Erro ao apagar produto.');
        } finally {
            setDeletingId(null);
        }
    }
  };

  if (loading) return <p>A carregar produtos...</p>;
  
  return (
    <div className="produtos-container">
      <div className="produtos-header">
        <h1>Gestão de Produtos</h1>
        <button onClick={() => handleOpenModal()}>Adicionar Novo Produto</button>
      </div>

      {error && <p className="error-message">{error}</p>}

      <table>
        <thead>
          <tr>
            <th className="col-imagem">Imagem</th>
            <th>ID</th>
            <th>SKU</th>
            <th>Nome</th>
            <th>Preço Venda</th>
            <th>Unidade</th>
            <th>Stock</th>
            <th className="col-acoes">Ações</th>
          </tr>
        </thead>
        <tbody>
          {produtos.map(produto => (
            <tr key={produto.id}>
              <td className="col-imagem">
                <img 
                  src={produto.imagem_url || 'https://via.placeholder.com/60x60/f0f0f0/666?text=Sem+Imagem'}
                  alt={produto.nome} 
                  className="produto-thumbnail"
                  onError={(e) => {
                    e.target.src = 'https://via.placeholder.com/60x60/f0f0f0/666?text=Erro';
                  }}
                />
              </td>
              <td>{produto.id}</td>
              <td>{produto.sku}</td>
              <td>{produto.nome}</td>
              <td>R$ {produto.preco_venda.toFixed(2)}</td>
              <td>{produto.unidade}</td>
              <td>{produto.estoque}</td>
              <td className="col-acoes actions">
                <button 
                  className="edit" 
                  onClick={() => handleOpenModal(produto)} 
                  disabled={deletingId !== null}
                  type="button"
                >
                  Editar
                </button>
                <button 
                  onClick={() => handleDeleteProduto(produto.id)} 
                  className="delete"
                  disabled={deletingId !== null}
                  type="button"
                >
                  {deletingId === produto.id ? 'A apagar...' : 'Apagar'}
                </button>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
      
      {isModalOpen && (
        <ProductModal 
          produto={produtoSelecionado} 
          onClose={handleCloseModal} 
          onSave={handleSaveProduto}
          categorias={categorias}
          isSaving={isSaving}
        />
      )}
    </div>
  );
}

export default Produtos;