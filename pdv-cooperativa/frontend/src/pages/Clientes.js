// Em: src/pages/Clientes.js
import React, { useState, useEffect } from 'react';
import api from '../services/api';
import './Clientes.css'; // Vamos criar este ficheiro a seguir

function Clientes() {
  const [clientes, setClientes] = useState([]);
  const [clienteAtual, setClienteAtual] = useState({ id: null, nome: '', email: '', telefone: '' });
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  
  // Estados para feedback visual
  const [isSaving, setIsSaving] = useState(false);
  const [deletingId, setDeletingId] = useState(null);

  // Função para buscar os clientes da API
  const fetchClientes = async () => {
    try {
      setLoading(true);
      const response = await api.get('/clientes');
      setClientes(response.data);
      setError('');
    } catch (err) {
      setError('Erro ao carregar clientes.');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  // Executa a busca inicial
  useEffect(() => {
    fetchClientes();
  }, []);

  const handleInputChange = (e) => {
    const { name, value } = e.target;
    setClienteAtual({ ...clienteAtual, [name]: value });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!clienteAtual.nome.trim()) {
      setError('O nome do cliente não pode estar vazio.');
      return;
    }

    setIsSaving(true);
    setError('');
    const { id, nome, email, telefone } = clienteAtual;
    const data = { nome, email, telefone };

    try {
      if (id) {
        await api.put(`/clientes/${id}`, data);
      } else {
        await api.post('/clientes/', data);
      }
      handleClear();
      fetchClientes();
    } catch (err) {
      setError(err.response?.data?.detail || 'Erro ao salvar cliente.');
    } finally {
      setIsSaving(false);
    }
  };

  const handleEdit = (cliente) => {
    setClienteAtual(cliente);
  };

  const handleDelete = async (id) => {
    if (window.confirm('Tem a certeza que deseja apagar este cliente?')) {
      setDeletingId(id);
      setError('');
      try {
        await api.delete(`/clientes/${id}`);
        fetchClientes();
      } catch (err) {
        setError(err.response?.data?.detail || 'Erro ao apagar cliente.');
      } finally {
        setDeletingId(null);
      }
    }
  };

  const handleClear = () => {
    setClienteAtual({ id: null, nome: '', email: '', telefone: '' });
    setError('');
  };

  if (loading) return <p>A carregar clientes...</p>;

  return (
    <div className="clientes-container">
      <h1>Gestão de Clientes</h1>

      <form onSubmit={handleSubmit} className="cliente-form">
        <input
          type="text"
          name="nome"
          placeholder="Nome do Cliente"
          value={clienteAtual.nome}
          onChange={handleInputChange}
          disabled={isSaving}
          required
        />
        <input
          type="email"
          name="email"
          placeholder="Email do Cliente"
          value={clienteAtual.email || ''}
          onChange={handleInputChange}
          disabled={isSaving}
        />
        <input
          type="text"
          name="telefone"
          placeholder="Telefone"
          value={clienteAtual.telefone || ''}
          onChange={handleInputChange}
          disabled={isSaving}
        />
        <div className="form-actions">
          <button type="submit" disabled={isSaving}>
            {isSaving ? 'A guardar...' : (clienteAtual.id ? 'Atualizar' : 'Adicionar')}
          </button>
          <button type="button" onClick={handleClear} disabled={isSaving}>Limpar</button>
        </div>
      </form>

      {error && <p className="error-message">{error}</p>}

      <table className="clientes-table">
        <thead>
          <tr>
            <th>ID</th>
            <th>Nome</th>
            <th>Email</th>
            <th>Telefone</th>
            <th>Ações</th>
          </tr>
        </thead>
        <tbody>
          {clientes.map(cli => (
            <tr key={cli.id}>
              <td>{cli.id}</td>
              <td>{cli.nome}</td>
              <td>{cli.email}</td>
              <td>{cli.telefone}</td>
              <td className="actions">
                <button onClick={() => handleEdit(cli)} disabled={deletingId !== null}>Editar</button>
                <button 
                  onClick={() => handleDelete(cli.id)} 
                  className="delete"
                  disabled={deletingId !== null}
                >
                  {deletingId === cli.id ? 'A apagar...' : 'Apagar'}
                </button>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
export default Clientes;
