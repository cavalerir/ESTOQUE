import React, { useState, useEffect } from 'react';
import api from '../services/api';
import './Dashboard.css'; // Importa o nosso novo CSS

function Dashboard() {
  const [kpis, setKpis] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    const fetchKpis = async () => {
      try {
        const response = await api.get('/dashboard/');
        setKpis(response.data);
      } catch (err) {
        setError('Não foi possível carregar os dados do dashboard.');
        console.error(err);
      } finally {
        setLoading(false);
      }
    };

    fetchKpis();
  }, []);

  if (loading) {
    return <p>A carregar dados do dashboard...</p>;
  }

  if (error) {
    return <p style={{ color: 'red' }}>{error}</p>;
  }

  return (
    <div className="dashboard-container">
      <h1>Dashboard Principal</h1>
      
      <div className="kpi-grid">
        <div className="kpi-card">
          <h2>Vendas do Dia</h2>
          <p className="value">R$ {kpis.total_vendas_dia.toFixed(2)}</p>
        </div>
        
        <div className="kpi-card">
          <h2>Produtos com Baixo Stock</h2>
          <p className="value">{kpis.produtos_baixo_estoque}</p>
        </div>

        <div className="kpi-card">
          <h2>Novos Clientes (Mês)</h2>
          <p className="value">{kpis.novos_clientes_mes}</p>
        </div>
      </div>
    </div>
  );
}

export default Dashboard;
