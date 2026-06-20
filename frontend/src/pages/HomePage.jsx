import { useState } from "react";
import { Link } from "react-router-dom";
import { apiClient } from "../api/client";

function HomePage() {
  const [backendStatus, setBackendStatus] = useState("Not checked yet");

  const checkBackendHealth = async () => {
    try {
      const response = await apiClient.get("/health");

      if (response.data.status === "OK") {
        setBackendStatus("Backend is running successfully");
      } else {
        setBackendStatus("Backend responded unexpectedly");
      }
    } catch (error) {
      setBackendStatus("Could not connect to backend");
    }
  };

  return (
    <main className="app-container">
      <section className="hero-card">
        <p className="badge">AI / ML Health Analytics Platform</p>
        <h1>AI Health Insights Platform</h1>

        <p className="subtitle">
          Track symptoms, sleep, food, lifestyle, medication, and activity patterns.
          Use machine learning to estimate possible symptom risk.
        </p>

        <div className="button-row">
          <Link className="primary-link" to="/register">Get Started</Link>
          <Link className="secondary-link" to="/login">Login</Link>
          <button onClick={checkBackendHealth}>Check Backend</button>
        </div>

        <div className="status-box">
          <span>Status:</span>
          <strong>{backendStatus}</strong>
        </div>
      </section>
    </main>
  );
}

export default HomePage;
