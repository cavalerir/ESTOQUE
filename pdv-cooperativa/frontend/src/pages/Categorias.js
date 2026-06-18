import React, { useState, useEffect } from 'react';
import api from '../services/api';
import './Categorias.css';

function Categorias() {
  const [categorias, setCategorias] = useState([]);
  const [categoriaAtual, setCategoriaAtual] = useState({ id: null, nome: '' });
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  
  // 1. NOVOS ESTADOS PARA CONTROLAR AS AÇÕES
  const [isSaving, setIsSaving] = useState(false);
  const [deletingId, setDeletingId] = useState(null);

  // Função para buscar as categorias da API
  const fetchCategorias = async () => {
    try {
      setLoading(true);
      const response = await api.get('/categorias');
      setCategorias(response.data);
      setError('');
    } catch (err) {
      setError('Erro ao carregar categorias.');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  // Executa a busca inicial quando o componente é montado
  useEffect(() => {
    fetchCategorias();
  }, []);

  const handleInputChange = (e) => {
    const { name, value } = e.target;
    setCategoriaAtual({ ...categoriaAtual, [name]: value });
  };

  // 2. MODIFICAR A FUNÇÃO 'handleSubmit'
  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!categoriaAtual.nome.trim()) {
      setError('O nome da categoria não pode estar vazio.');
      return;
    }

    setIsSaving(true); // Ativa o estado
    setError('');
    const { id, nome } = categoriaAtual;

    try {
      if (id) {
        await api.put(`/categorias/${id}`, { nome });
      } else {
        await api.post('/categorias/', { nome });
      }
      handleClear();
      fetchCategorias();
    } catch (err) {
      setError(err.response?.data?.detail || 'Erro ao salvar categoria.');
    } finally {
      setIsSaving(false); // Desativa o estado no final
    }
  };

  const handleEdit = (categoria) => {
    setCategoriaAtual(categoria);
  };

  // 3. MODIFICAR A FUNÇÃO 'handleDelete'
  const handleDelete = async (id) => {
    if (window.confirm('Tem a certeza que deseja apagar esta categoria?')) {
      setDeletingId(id); // Ativa o estado para este ID
      setError('');
      try {
        await api.delete(`/categorias/${id}`);
        fetchCategorias();
      } catch (err) {
        setError(err.response?.data?.detail || 'Erro ao apagar categoria. Verifique se não está a ser usada por um produto.');
      } finally {
        setDeletingId(null); // Desativa o estado no final
      }
    }
  };

  const handleClear = () => {
    setCategoriaAtual({ id: null, nome: '' });
    setError('');
  };

  if (loading) return <p>A carregar categorias...</p>;

  return (
    <div className="categorias-container">
      <h1>Gestão de Categorias</h1>

      {/* 4. ATUALIZAR O FORMULÁRIO */}
      <form onSubmit={handleSubmit} className="categoria-form">
        <input
          type="text"
          name="nome"
          placeholder="Nome da Categoria"
          value={categoriaAtual.nome}
          onChange={handleInputChange}
          disabled={isSaving} // Desativa durante o salvamento
        />
        <div className="form-actions">
          <button type="submit" disabled={isSaving}>
            {isSaving ? 'A guardar...' : (categoriaAtual.id ? 'Atualizar' : 'Adicionar')}
          </button>
          <button type="button" onClick={handleClear} disabled={isSaving}>Limpar</button>
        </div>
      </form>

      {error && <p className="error-message">{error}</p>}

      <table className="categorias-table">
        <thead>
          <tr>
            <th>ID</th>
            <th>Nome</th>
            <th>Ações</th>
          </tr>
        </thead>
        <tbody>
          {categorias.map(cat => (
            <tr key={cat.id}>
              <td>{cat.id}</td>
              <td>{cat.nome}</td>
              <td className="actions">
                {/* 5. ATUALIZAR OS BOTÕES DA TABELA */}
                <button onClick={() => handleEdit(cat)} disabled={deletingId !== null}>Editar</button>
                <button 
                  onClick={() => handleDelete(cat.id)} 
                  className="delete"
                  disabled={deletingId !== null}
                >
                  {deletingId === cat.id ? 'A apagar...' : 'Apagar'}
                </button>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

export default Categorias;

