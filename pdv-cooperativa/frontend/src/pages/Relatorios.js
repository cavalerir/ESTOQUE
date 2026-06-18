// Em: src/pages/Relatorios.js
import React, { useState } from 'react';
import api from '../services/api';
import './Relatorios.css';

function Relatorios() {
  const [dataInicio, setDataInicio] = useState(new Date().toISOString().split('T')[0]);
  const [dataFim, setDataFim] = useState(new Date().toISOString().split('T')[0]);
  const [relatorio, setRelatorio] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleGerarRelatorio = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError('');
    setRelatorio(null);

    try {
      const response = await api.get('/relatorios/vendas', {
        params: {
          data_inicio: dataInicio,
          data_fim: dataFim,
        },
      });
      setRelatorio(response.data);
    } catch (err) {
      setError('Erro ao gerar relatório. Verifique as datas e tente novamente.');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };
  
  const formatTimestamp = (timestamp) => {
    const date = new Date(timestamp);
    return date.toLocaleString('pt-PT');
  };

  return (
    <div className="relatorios-container">
      <h1>Relatório de Vendas</h1>

      <form onSubmit={handleGerarRelatorio} className="filtro-relatorio">
        <div className="input-group">
          <label htmlFor="dataInicio">Data de Início</label>
          <input
            type="date"
            id="dataInicio"
            value={dataInicio}
            onChange={(e) => setDataInicio(e.target.value)}
            required
          />
        </div>
        <div className="input-group">
          <label htmlFor="dataFim">Data de Fim</label>
          <input
            type="date"
            id="dataFim"
            value={dataFim}
            onChange={(e) => setDataFim(e.target.value)}
            required
          />
        </div>
        <button type="submit" disabled={loading}>
          {loading ? 'A gerar...' : 'Gerar Relatório'}
        </button>
      </form>

      {error && <p className="error-message">{error}</p>}

      {relatorio && (
        <div className="resultado-relatorio">
          <h2>Resultados para o Período</h2>
          
          <div className="sumario-relatorio">
            <div className="card-sumario">
              <h3>Total Bruto</h3>
              <p>R$ {relatorio.total_bruto.toFixed(2)}</p>
            </div>
            <div className="card-sumario">
              <h3>Total Descontos</h3>
              <p>R$ {relatorio.total_descontos.toFixed(2)}</p>
            </div>
            <div className="card-sumario">
              <h3>Total Líquido</h3>
              <p>R$ {relatorio.total_liquido.toFixed(2)}</p>
            </div>
             <div className="card-sumario">
              <h3>Nº de Vendas</h3>
              <p>{relatorio.numero_vendas}</p>
            </div>
          </div>

          <h3>Vendas Detalhadas</h3>
          <table className="tabela-vendas-detalhadas">
            <thead>
              <tr>
                <th>ID Venda</th>
                <th>Data</th>
                <th>Operador</th>
                <th>Nº Itens</th>
                <th>Total</th>
              </tr>
            </thead>
            <tbody>
              {relatorio.vendas.map((venda) => (
                <tr key={venda.id}>
                  <td>{venda.id}</td>
                  <td>{formatTimestamp(venda.data_venda)}</td>
                  <td>{venda.usuario.nome_usuario}</td>
                  <td>{venda.itens.length}</td>
                  <td>R$ {venda.total_venda.toFixed(2)}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}
export default Relatorios;
