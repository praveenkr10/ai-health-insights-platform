import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { apiClient } from "../api/client";

function LoginPage() {
  const navigate = useNavigate();

  const [formData, setFormData] = useState({
    email: "",
    password: "",
  });

  const [error, setError] = useState("");

  const updateField = (event) => {
    setFormData({
      ...formData,
      [event.target.name]: event.target.value,
    });
  };

  const handleLogin = async (event) => {
    event.preventDefault();
    setError("");

    try {
      const response = await apiClient.post("/users/login", formData);
      localStorage.setItem("accessToken", response.data.access_token);
      navigate("/dashboard");
    } catch (error) {
      setError("Login failed. Check your email and password.");
    }
  };

  return (
    <main className="auth-container">
      <section className="auth-card">
        <p className="badge">Welcome Back</p>
        <h1>Login</h1>

        <form onSubmit={handleLogin} className="auth-form">
          <label>
            Email
            <input name="email" type="email" value={formData.email} onChange={updateField} required />
          </label>

          <label>
            Password
            <input name="password" type="password" value={formData.password} onChange={updateField} required />
          </label>

          {error && <p className="error-message">{error}</p>}

          <button type="submit">Login</button>
        </form>

        <p className="auth-footer">
          New user? <Link to="/register">Create account</Link>
        </p>
      </section>
    </main>
  );
}

export default LoginPage;
