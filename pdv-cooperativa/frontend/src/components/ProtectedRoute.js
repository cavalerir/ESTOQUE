import React from 'react';
import { Navigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';

/**
 * Um componente que serve como um "guardião" para as rotas.
 * Se o utilizador não estiver autenticado, ele é redirecionado para a página de login.
 * Caso contrário, a página solicitada é renderizada.
 */
function ProtectedRoute({ children }) {
  const auth = useAuth();

  if (!auth.isAuthenticated) {
    // Redireciona para a página de login, guardando a localização atual
    // para que o utilizador possa ser redirecionado de volta após o login.
    return <Navigate to="/login" replace />;
  }

  return children;
}

export default ProtectedRoute;
