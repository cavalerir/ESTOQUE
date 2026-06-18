// Em: src/App.js
import React from 'react';
import { Routes, Route } from 'react-router-dom';
import Login from './pages/Login';
import Dashboard from './pages/Dashboard';
import Vendas from './pages/Vendas';
import Produtos from './pages/Produtos';
import Categorias from './pages/Categorias';
import Clientes from './pages/Clientes';
import Utilizadores from './pages/Utilizadores';
import Logs from './pages/Logs'; // <-- 1. IMPORTA A NOVA PÁGINA
import Relatorios from './pages/Relatorios'; // <-- 1. IMPORTA A NOVA PÁGINA
import { AuthProvider } from './context/AuthContext';
import ProtectedRoute from './components/ProtectedRoute';
import MainLayout from './components/MainLayout';
import './App.css';

function App() {
  return (
    <AuthProvider>
      <Routes>
        <Route path="/login" element={<Login />} />
        
        <Route 
          path="/" 
          element={
            <ProtectedRoute>
              <MainLayout />
            </ProtectedRoute>
          }
        >
          <Route index element={<Dashboard />} />
          <Route path="vendas" element={<Vendas />} />
          <Route path="produtos" element={<Produtos />} />
          <Route path="categorias" element={<Categorias />} />
          <Route path="clientes" element={<Clientes />} />
          <Route path="utilizadores" element={<Utilizadores />} />
          <Route path="logs" element={<Logs />} />
          <Route path="relatorios" element={<Relatorios />} /> {/* <-- 2. ADICIONA A NOVA ROTA */}
        </Route>

      </Routes>
    </AuthProvider>
  );
}

export default App;

