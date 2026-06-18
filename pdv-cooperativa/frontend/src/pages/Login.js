import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext'; // Importar o hook useAuth
import './Login.css';

function Login() {
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');
  const navigate = useNavigate();
  const auth = useAuth(); // Usar o contexto de autenticação

  const handleLogin = async (e) => {
    e.preventDefault();
    setError('');

    try {
      // Usar a função de login do contexto
      const success = await auth.login(username, password);
      if (success) {
        navigate('/'); // Redirecionar para o Dashboard em caso de sucesso
      }
    } catch (err) {
      if (err.response && err.response.status === 401) {
        setError('Nome de utilizador ou palavra-passe incorretos.');
      } else {
        setError('Ocorreu um erro ao tentar fazer o login. Tente novamente.');
      }
    }
  };

  return (
    <div className="login-container">
      <form className="login-form" onSubmit={handleLogin}>
        <h2>Login do Sistema</h2>
        <div className="input-group">
          <label htmlFor="username">Utilizador</label>
          <input
            id="username"
            type="text"
            value={username}
            onChange={(e) => setUsername(e.target.value)}
            required
            autoFocus
          />
        </div>
        <div className="input-group">
          <label htmlFor="password">Palavra-passe</label>
          <input
            id="password"
            type="password"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
            required
          />
        </div>
        {error && <p className="error-message">{error}</p>}
        <button type="submit">Entrar</button>
      </form>
    </div>
  );
}

export default Login;

