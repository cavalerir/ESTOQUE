// Em: src/pages/Logs.js
import React, { useState, useEffect } from 'react';
import api from '../services/api';
import './Logs.css';

function Logs() {
  const [logs, setLogs] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    const fetchLogs = async () => {
      try {
        setLoading(true);
        const response = await api.get('/logs/?limit=200'); // Busca os últimos 200 logs
        setLogs(response.data);
      } catch (err) {
        setError('Não foi possível carregar os logs. Apenas administradores têm acesso.');
        console.error(err);
      } finally {
        setLoading(false);
      }
    };

    fetchLogs();
  }, []);

  const formatTimestamp = (timestamp) => {
    const date = new Date(timestamp);
    return date.toLocaleString('pt-PT');
  };

  if (loading) return <p>A carregar logs...</p>;

  return (
    <div className="logs-container">
      <h1>Registos de Atividade (Logs)</h1>

      {error && <p className="error-message">{error}</p>}

      <table className="logs-table">
        <thead>
          <tr>
            <th className="col-data">Data e Hora</th>
            <th className="col-utilizador">Utilizador</th>
            <th className="col-acao">Ação</th>
            <th className="col-detalhes">Detalhes</th>
          </tr>
        </thead>
        <tbody>
          {logs.map(log => (
            <tr key={log.id}>
              <td>{formatTimestamp(log.timestamp)}</td>
              <td>{log.nome_usuario}</td>
              <td><span className="acao-tag">{log.acao}</span></td>
              <td>{log.detalhes}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
export default Logs;
