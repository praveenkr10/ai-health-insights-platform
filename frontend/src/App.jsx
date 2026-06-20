import { useState } from "react";
import axios from "axios";
import "./App.css";

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || "http://127.0.0.1:8000";

function App() {
  const [backendStatus, setBackendStatus] = useState("Not checked yet");
  const [loading, setLoading] = useState(false);

  const checkBackendHealth = async () => {
    try {
      setLoading(true);

      const response = await axios.get(`${API_BASE_URL}/health`);

      if (response.data.status === "OK") {
        setBackendStatus("Backend is running successfully");
      } else {
        setBackendStatus("Backend responded, but status was unexpected");
      }
    } catch (error) {
      setBackendStatus("Could not connect to backend");
    } finally {
      setLoading(false);
    }
  };

  return (
    <main className="app-container">
      <section className="hero-card">
        <p className="badge">AI / ML Health Analytics Platform</p>

        <h1>AI Health Insights Platform</h1>

        <p className="subtitle">
          Track symptoms, sleep, food, lifestyle, medication, and activity patterns.
          Use machine learning to estimate possible symptom risk from lifestyle inputs.
        </p>

        <div className="button-row">
          <button onClick={checkBackendHealth} disabled={loading}>
            {loading ? "Checking..." : "Check Backend Health"}
          </button>
        </div>

        <div className="status-box">
          <span>Status:</span>
          <strong>{backendStatus}</strong>
        </div>

        <div className="feature-grid">
          <div>
            <h3>Health Logging</h3>
            <p>Symptoms, sleep, food, medication, lifestyle, and activity tracking.</p>
          </div>

          <div>
            <h3>Analytics</h3>
            <p>Pattern insights such as sleep vs symptoms and lifestyle risk factors.</p>
          </div>

          <div>
            <h3>Machine Learning</h3>
            <p>Symptom risk prediction, feature importance, and model metrics.</p>
          </div>
        </div>

        <p className="disclaimer">
          This project is for portfolio and educational purposes only. It does not provide medical diagnosis.
        </p>
      </section>
    </main>
  );
}

export default App;
