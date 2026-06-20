import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { apiClient } from "../api/client";

function RegisterPage() {
  const navigate = useNavigate();

  const [formData, setFormData] = useState({
    name: "",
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

  const handleRegister = async (event) => {
    event.preventDefault();
    setError("");

    try {
      await apiClient.post("/users/register", formData);
      navigate("/login");
    } catch (error) {
      setError("Registration failed. Try another email.");
    }
  };

  return (
    <main className="auth-container">
      <section className="auth-card">
        <p className="badge">Create Account</p>
        <h1>Register</h1>

        <form onSubmit={handleRegister} className="auth-form">
          <label>
            Name
            <input name="name" value={formData.name} onChange={updateField} required />
          </label>

          <label>
            Email
            <input name="email" type="email" value={formData.email} onChange={updateField} required />
          </label>

          <label>
            Password
            <input name="password" type="password" value={formData.password} onChange={updateField} required />
          </label>

          {error && <p className="error-message">{error}</p>}

          <button type="submit">Register</button>
        </form>

        <p className="auth-footer">
          Already have an account? <Link to="/login">Login</Link>
        </p>
      </section>
    </main>
  );
}

export default RegisterPage;
