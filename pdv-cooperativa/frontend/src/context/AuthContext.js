import React, { createContext, useState, useContext, useEffect } from 'react';
import api from '../services/api';

const AuthContext = createContext(null);

export const useAuth = () => {
  return useContext(AuthContext);
};

export const AuthProvider = ({ children }) => {
  const [user, setUser] = useState(null);
  const [token, setToken] = useState(localStorage.getItem('token') || null);
  const [loading, setLoading] = useState(true); // Estado de carregamento para a verificação inicial

  useEffect(() => {
    const verifyAuth = async () => {
      const storedToken = localStorage.getItem('token');
      if (storedToken) {
        api.defaults.headers.common['Authorization'] = `Bearer ${storedToken}`;
        try {
          const response = await api.get('/usuarios/me');
          setUser(response.data); // Guarda os dados reais do utilizador
        } catch (error) {
          console.error("Token inválido, a fazer logout.", error);
          logout(); // Se o token for inválido, limpa tudo
        }
      }
      setLoading(false);
    };

    verifyAuth();
  }, []); // Executa apenas uma vez quando o componente monta

  const login = async (username, password) => {
    const formData = new URLSearchParams();
    formData.append('username', username);
    formData.append('password', password);

    try {
      const response = await api.post('/token', formData);
      const { access_token } = response.data;
      
      localStorage.setItem('token', access_token);
      api.defaults.headers.common['Authorization'] = `Bearer ${access_token}`;
      setToken(access_token);
      
      // Após o login, busca os dados do utilizador
      const userResponse = await api.get('/usuarios/me');
      setUser(userResponse.data);

      return true;
    } catch (error) {
      console.error("Falha no login via contexto", error);
      logout();
      throw error;
    }
  };

  const logout = () => {
    setUser(null);
    setToken(null);
    localStorage.removeItem('token');
    delete api.defaults.headers.common['Authorization'];
  };

  const value = {
    isAuthenticated: !!user, // A autenticação agora depende da existência do objeto 'user'
    user,
    token,
    loading, // Exporta o estado de loading
    login,
    logout,
  };

  // Enquanto verifica o token, não renderiza nada para evitar piscar de ecrã
  if (loading) {
    return null; // Ou um spinner de carregamento global
  }

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
};

