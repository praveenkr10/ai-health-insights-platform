import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import { apiClient } from "../api/client";

function DashboardPage() {
  const navigate = useNavigate();

  const [user, setUser] = useState(null);
  const [symptoms, setSymptoms] = useState([]);
  const [status, setStatus] = useState("Loading dashboard...");
  const [error, setError] = useState("");

  const [symptomForm, setSymptomForm] = useState({
    symptom_name: "",
    severity: 5,
    notes: "",
  });

  const logout = () => {
    localStorage.removeItem("accessToken");
    navigate("/login");
  };

  const updateSymptomField = (event) => {
    setSymptomForm({
      ...symptomForm,
      [event.target.name]: event.target.value,
    });
  };

  const fetchCurrentUser = async () => {
    const response = await apiClient.get("/users/me");
    setUser(response.data);
  };

  const fetchSymptoms = async () => {
    const response = await apiClient.get("/symptoms/");
    setSymptoms(response.data);
  };

  const loadDashboard = async () => {
    try {
      setError("");

      await fetchCurrentUser();
      await fetchSymptoms();

      setStatus("Dashboard loaded successfully");
    } catch (error) {
      localStorage.removeItem("accessToken");
      navigate("/login");
    }
  };

  const createSymptom = async (event) => {
    event.preventDefault();
    setError("");

    try {
      const payload = {
        symptom_name: symptomForm.symptom_name,
        severity: Number(symptomForm.severity),
        notes: symptomForm.notes,
      };

      await apiClient.post("/symptoms/", payload);

      setSymptomForm({
        symptom_name: "",
        severity: 5,
        notes: "",
      });

      await fetchSymptoms();
      setStatus("Symptom log added successfully");
    } catch (error) {
      setError("Could not create symptom log. Check the form and backend connection.");
    }
  };

  useEffect(() => {
    loadDashboard();
  }, []);

  return (
    <main className="dashboard-container">
      <section className="dashboard-header">
        <div>
          <p className="badge">Protected Dashboard</p>
          <h1>Health Insights Dashboard</h1>
          <p>{status}</p>
        </div>

        <button onClick={logout}>Logout</button>
      </section>

      {user && (
        <section className="profile-card">
          <h2>Logged-in User</h2>
          <p><strong>Name:</strong> {user.name}</p>
          <p><strong>Email:</strong> {user.email}</p>
        </section>
      )}

      <section className="dashboard-section">
        <div className="section-header">
          <div>
            <p className="badge">Health Logging</p>
            <h2>Symptom Logs</h2>
            <p>Add symptoms and view your previous entries.</p>
          </div>
        </div>

        <form onSubmit={createSymptom} className="log-form">
          <label>
            Symptom Name
            <input
              name="symptom_name"
              type="text"
              placeholder="Example: Headache"
              value={symptomForm.symptom_name}
              onChange={updateSymptomField}
              required
            />
          </label>

          <label>
            Severity
            <input
              name="severity"
              type="number"
              min="1"
              max="10"
              value={symptomForm.severity}
              onChange={updateSymptomField}
              required
            />
          </label>

          <label>
            Notes
            <textarea
              name="notes"
              placeholder="Example: Started after long screen time"
              value={symptomForm.notes}
              onChange={updateSymptomField}
              rows="4"
            />
          </label>

          {error && <p className="error-message">{error}</p>}

          <button type="submit">Add Symptom Log</button>
        </form>

        <div className="log-list">
          <h3>Your Symptom Logs</h3>

          {symptoms.length === 0 ? (
            <p>No symptom logs yet.</p>
          ) : (
            symptoms.map((symptom) => (
              <article key={symptom.id} className="log-item">
                <div>
                  <h4>{symptom.symptom_name}</h4>
                  <p>{symptom.notes || "No notes added"}</p>
                </div>

                <span className="severity-pill">
                  Severity {symptom.severity}/10
                </span>
              </article>
            ))
          )}
        </div>
      </section>

      <section className="dashboard-grid">
        <div>
          <h3>Sleep Logging</h3>
          <p>Upcoming: add and view sleep logs.</p>
        </div>

        <div>
          <h3>Analytics</h3>
          <p>Upcoming: symptom frequency and lifestyle pattern charts.</p>
        </div>

        <div>
          <h3>ML Prediction</h3>
          <p>Upcoming: symptom risk prediction form.</p>
        </div>
      </section>
    </main>
  );
}

export default DashboardPage;
