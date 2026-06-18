// Em: src/pages/Utilizadores.js
import React, { useState, useEffect } from 'react';
import api from '../services/api';
import { useAuth } from '../context/AuthContext'; // <-- 1. IMPORTAR useAuth
import './Utilizadores.css';

function Utilizadores() {
  const { user: currentUser } = useAuth(); // <-- 2. OBTER O UTILIZADOR LOGADO
  const [utilizadores, setUtilizadores] = useState([]);
  const [utilizadorAtual, setUtilizadorAtual] = useState({ id: null, nome_usuario: '', nivel_acesso: 'vendedor', password: '' });
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  
  const [isSaving, setIsSaving] = useState(false);
  const [deletingId, setDeletingId] = useState(null);

  // Apenas o 'dono' pode criar outros donos
  const niveisAcesso = currentUser?.nivel_acesso === 'dono' ? ['vendedor', 'supervisor', 'dono'] : ['vendedor', 'supervisor'];

  const fetchUtilizadores = async () => {
    try {
      setLoading(true);
      const response = await api.get('/utilizadores/');
      setUtilizadores(response.data);
    } catch (err) {
      setError('Acesso negado. Apenas administradores podem ver esta página.');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchUtilizadores();
  }, []);

  const handleInputChange = (e) => {
    const { name, value } = e.target;
    setUtilizadorAtual({ ...utilizadorAtual, [name]: value });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!utilizadorAtual.nome_usuario.trim()) {
      setError('O nome de utilizador não pode estar vazio.');
      return;
    }
    if (!utilizadorAtual.id && !utilizadorAtual.password) {
        setError('A senha é obrigatória para novos utilizadores.');
        return;
    }

    setIsSaving(true);
    setError('');

    const userData = {
        nome_usuario: utilizadorAtual.nome_usuario,
        nivel_acesso: utilizadorAtual.nivel_acesso,
        password: utilizadorAtual.password,
    };
    if (utilizadorAtual.id && !userData.password) {
        delete userData.password;
    }

    try {
      if (utilizadorAtual.id) {
        await api.put(`/utilizadores/${utilizadorAtual.id}`, userData);
      } else {
        // --- 3. CORRIGIR O ENDPOINT DE CRIAÇÃO ---
        await api.post('/utilizadores/', userData);
      }
      handleClear();
      fetchUtilizadores();
    } catch (err) {
      setError(err.response?.data?.detail || 'Erro ao salvar utilizador.');
    } finally {
      setIsSaving(false);
    }
  };

  const handleEdit = (utilizador) => {
    setUtilizadorAtual({ ...utilizador, password: '' });
  };

  const handleDelete = async (id) => {
    if (window.confirm('Tem a certeza que deseja apagar este utilizador?')) {
      setDeletingId(id);
      setError('');
      try {
        await api.delete(`/utilizadores/${id}`);
        fetchUtilizadores();
      } catch (err) {
        setError(err.response?.data?.detail || 'Erro ao apagar utilizador.');
      } finally {
        setDeletingId(null);
      }
    }
  };

  const handleClear = () => {
    setUtilizadorAtual({ id: null, nome_usuario: '', nivel_acesso: 'vendedor', password: '' });
    setError('');
  };

  // --- 4. BLOQUEIO DE ACESSO ---
  // Verifica se o utilizador tem permissão. Se não, mostra uma mensagem e pára o render.
  if (!loading && !['dono', 'supervisor'].includes(currentUser?.nivel_acesso)) {
    return (
      <div className="utilizadores-container">
        <h1>Acesso Negado</h1>
        <p>Você não tem permissão para aceder a esta página.</p>
      </div>
    );
  }

  if (loading) return <p>A carregar utilizadores...</p>;

  return (
    <div className="utilizadores-container">
      <h1>Gestão de Utilizadores</h1>

      <form onSubmit={handleSubmit} className="utilizador-form">
        <input
          type="text"
          name="nome_usuario"
          placeholder="Nome de Utilizador"
          value={utilizadorAtual.nome_usuario}
          onChange={handleInputChange}
          disabled={isSaving}
          required
        />
        <select
          name="nivel_acesso"
          value={utilizadorAtual.nivel_acesso}
          onChange={handleInputChange}
          disabled={isSaving}
        >
          {niveisAcesso.map(nivel => (
            <option key={nivel} value={nivel}>{nivel.charAt(0).toUpperCase() + nivel.slice(1)}</option>
          ))}
        </select>
        <input
          type="password"
          name="password"
          placeholder={utilizadorAtual.id ? "Nova Senha (não alterar)" : "Senha"}
          value={utilizadorAtual.password}
          onChange={handleInputChange}
          disabled={isSaving}
        />
        <div className="form-actions">
          <button type="submit" disabled={isSaving}>
            {isSaving ? 'A guardar...' : (utilizadorAtual.id ? 'Atualizar' : 'Adicionar')}
          </button>
          <button type="button" onClick={handleClear} disabled={isSaving}>Limpar</button>
        </div>
      </form>

      {error && <p className="error-message">{error}</p>}

      <table className="utilizadores-table">
        <thead>
          <tr>
            <th>ID</th>
            <th>Nome de Utilizador</th>
            <th>Nível de Acesso</th>
            <th>Ações</th>
          </tr>
        </thead>
        <tbody>
          {utilizadores.map(user => {
            // --- 5. LÓGICA PARA DESATIVAR BOTÕES ---
            const isSelf = user.id === currentUser.id;
            const canEdit = currentUser.nivel_acesso === 'dono' || user.nivel_acesso === 'vendedor';
            
            return (
              <tr key={user.id}>
                <td>{user.id}</td>
                <td>{user.nome_usuario}</td>
                <td>{user.nivel_acesso}</td>
                <td className="actions">
                  <button onClick={() => handleEdit(user)} disabled={deletingId || isSelf || !canEdit}>Editar</button>
                  <button 
                    onClick={() => handleDelete(user.id)} 
                    className="delete"
                    disabled={deletingId || isSelf || !canEdit}
                  >
                    {deletingId === user.id ? 'A apagar...' : 'Apagar'}
                  </button>
                </td>
              </tr>
            );
          })}
        </tbody>
      </table>
    </div>
  );
}
export default Utilizadores;

