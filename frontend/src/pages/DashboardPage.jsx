import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import { apiClient } from "../api/client";
import AnalyticsDetailsSection from "../components/AnalyticsDetailsSection";
import MLPredictionSection from "../components/MLPredictionSection";

function DashboardPage() {
  const navigate = useNavigate();

  const [user, setUser] = useState(null);
  const [symptoms, setSymptoms] = useState([]);
  const [sleepLogs, setSleepLogs] = useState([]);
  const [analyticsSummary, setAnalyticsSummary] = useState(null);
  const [status, setStatus] = useState("Loading dashboard...");
  const [error, setError] = useState("");

  const [symptomForm, setSymptomForm] = useState({
    symptom_name: "",
    severity: 5,
    notes: "",
  });

  const [sleepForm, setSleepForm] = useState({
    hours: 7,
    quality: 3,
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

  const updateSleepField = (event) => {
    setSleepForm({
      ...sleepForm,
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

  const fetchSleepLogs = async () => {
    const response = await apiClient.get("/sleep/");
    setSleepLogs(response.data);
  };

  const fetchAnalyticsSummary = async () => {
    const response = await apiClient.get("/analytics/summary");
    setAnalyticsSummary(response.data);
  };

  const refreshDashboardData = async () => {
    await fetchSymptoms();
    await fetchSleepLogs();
    await fetchAnalyticsSummary();
  };

  const loadDashboard = async () => {
    try {
      setError("");

      await fetchCurrentUser();
      await refreshDashboardData();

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

      await refreshDashboardData();
      setStatus("Symptom log added successfully");
    } catch (error) {
      setError("Could not create symptom log. Check the form and backend connection.");
    }
  };

  const createSleepLog = async (event) => {
    event.preventDefault();
    setError("");

    try {
      const payload = {
        hours: Number(sleepForm.hours),
        quality: Number(sleepForm.quality),
        notes: sleepForm.notes,
      };

      await apiClient.post("/sleep/", payload);

      setSleepForm({
        hours: 7,
        quality: 3,
        notes: "",
      });

      await refreshDashboardData();
      setStatus("Sleep log added successfully");
    } catch (error) {
      setError("Could not create sleep log. Check the form and backend connection.");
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

      {analyticsSummary && (
        <section className="dashboard-section">
          <div className="section-header">
            <p className="badge">Analytics Summary</p>
            <h2>Your Health Overview</h2>
            <p>Live summary from your health logs.</p>
          </div>

          <div className="summary-grid">
            <div className="summary-card">
              <span>Total Symptoms</span>
              <strong>{analyticsSummary.total_symptom_logs}</strong>
            </div>

            <div className="summary-card">
              <span>Total Sleep Logs</span>
              <strong>{analyticsSummary.total_sleep_logs}</strong>
            </div>

            <div className="summary-card">
              <span>Average Sleep</span>
              <strong>
                {analyticsSummary.average_sleep_hours !== null
                  ? `${analyticsSummary.average_sleep_hours} hrs`
                  : "N/A"}
              </strong>
            </div>

            <div className="summary-card">
              <span>Average Stress</span>
              <strong>
                {analyticsSummary.average_stress_level !== null
                  ? analyticsSummary.average_stress_level
                  : "N/A"}
              </strong>
            </div>

            <div className="summary-card">
              <span>Average Screen Time</span>
              <strong>
                {analyticsSummary.average_screen_time_hours !== null
                  ? `${analyticsSummary.average_screen_time_hours} hrs`
                  : "N/A"}
              </strong>
            </div>

            <div className="summary-card">
              <span>Most Recent Symptom</span>
              <strong>
                {analyticsSummary.most_recent_symptom || "N/A"}
              </strong>
            </div>
          </div>
        </section>
      )}

      {error && <p className="error-message dashboard-error">{error}</p>}

      <section className="dashboard-section">
        <div className="section-header">
          <p className="badge">Health Logging</p>
          <h2>Symptom Logs</h2>
          <p>Add symptoms and view your previous entries.</p>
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

      <section className="dashboard-section">
        <div className="section-header">
          <p className="badge">Sleep Tracking</p>
          <h2>Sleep Logs</h2>
          <p>Add sleep duration, quality, and notes.</p>
        </div>

        <form onSubmit={createSleepLog} className="log-form">
          <label>
            Sleep Hours
            <input
              name="hours"
              type="number"
              min="0"
              max="24"
              step="0.5"
              value={sleepForm.hours}
              onChange={updateSleepField}
              required
            />
          </label>

          <label>
            Sleep Quality
            <input
              name="quality"
              type="number"
              min="1"
              max="5"
              value={sleepForm.quality}
              onChange={updateSleepField}
              required
            />
          </label>

          <label>
            Notes
            <textarea
              name="notes"
              placeholder="Example: Poor sleep due to stress"
              value={sleepForm.notes}
              onChange={updateSleepField}
              rows="4"
            />
          </label>

          <button type="submit">Add Sleep Log</button>
        </form>

        <div className="log-list">
          <h3>Your Sleep Logs</h3>

          {sleepLogs.length === 0 ? (
            <p>No sleep logs yet.</p>
          ) : (
            sleepLogs.map((sleep) => (
              <article key={sleep.id} className="log-item">
                <div>
                  <h4>{sleep.hours} hours</h4>
                  <p>{sleep.notes || "No notes added"}</p>
                </div>

                <span className="severity-pill">
                  Quality {sleep.quality}/5
                </span>
              </article>
            ))
          )}
        </div>
      </section>

            <AnalyticsDetailsSection />

      <MLPredictionSection />

      <section className="dashboard-grid">
        <div>
          <h3>Food & Lifestyle</h3>
          <p>Upcoming: food and lifestyle logging forms.</p>
        </div>

        <div>
          <h3>Advanced Analytics</h3>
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
