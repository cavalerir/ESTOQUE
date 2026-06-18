// Em: src/components/MainLayout.js
import React from 'react';
import { Outlet, Link, useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import './MainLayout.css';

function MainLayout() {
  const auth = useAuth();
  const navigate = useNavigate();

  const handleLogout = () => {
    auth.logout();
    navigate('/login');
  };

  return (
    <div className="main-layout">
      <header className="main-header">
        <div className="header-content">
          <Link to="/" className="logo">PDV Cooperativa</Link>
          <nav className="main-nav">
            <Link to="/">Dashboard</Link>
            <Link to="/vendas">Vendas</Link>
            <Link to="/produtos">Produtos</Link>
            <Link to="/categorias">Categorias</Link>
            <Link to="/clientes">Clientes</Link>
            
            {auth.user && ['dono', 'supervisor'].includes(auth.user.nivel_acesso) && (
              <>
                <Link to="/utilizadores">Utilizadores</Link>
                <Link to="/logs">Logs</Link>
                <Link to="/relatorios">Relatórios</Link> {/* <-- ADICIONA ESTE LINK */}
              </>
            )}
            
          </nav>
          <div className="user-info">
            <span>Bem-vindo, {auth.user?.nome_usuario || 'Utilizador'}!</span>
            <button onClick={handleLogout} className="logout-button">
              Logout
            </button>
          </div>
        </div>
      </header>

      <main className="main-content">
        <Outlet />
      </main>

      <footer className="main-footer">
        <p>&copy; 2024 Cooperativa - Sistema de Gestão</p>
      </footer>
    </div>
  );
}
export default MainLayout;

