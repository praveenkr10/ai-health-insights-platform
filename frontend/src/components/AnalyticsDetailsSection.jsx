import { useEffect, useState } from "react";
import { apiClient } from "../api/client";

function formatLabel(label) {
  return label
    .replaceAll("_", " ")
    .replace(/\b\w/g, (letter) => letter.toUpperCase());
}

function formatValue(value) {
  if (value === null || value === undefined) {
    return "N/A";
  }

  if (typeof value === "number") {
    return Number.isInteger(value) ? value : value.toFixed(2);
  }

  return String(value);
}

function PatternCard({ title, data }) {
  if (!data) {
    return null;
  }

  const entries = Object.entries(data).filter(([key]) => key !== "insight");

  return (
    <div className="pattern-card">
      <h3>{title}</h3>

      {data.insight && <p className="pattern-insight">{data.insight}</p>}

      <div className="pattern-grid">
        {entries.map(([key, value]) => (
          <div key={key} className="pattern-metric">
            <span>{formatLabel(key)}</span>
            <strong>{formatValue(value)}</strong>
          </div>
        ))}
      </div>
    </div>
  );
}

function AnalyticsDetailsSection() {
  const [symptomFrequency, setSymptomFrequency] = useState([]);
  const [sleepPattern, setSleepPattern] = useState(null);
  const [lifestylePattern, setLifestylePattern] = useState(null);
  const [loading, setLoading] = useState(false);
  const [analyticsError, setAnalyticsError] = useState("");

  const fetchAnalyticsDetails = async () => {
    try {
      setLoading(true);
      setAnalyticsError("");

      const [
        symptomFrequencyResponse,
        sleepPatternResponse,
        lifestylePatternResponse,
      ] = await Promise.all([
        apiClient.get("/analytics/symptom-frequency"),
        apiClient.get("/analytics/sleep-symptom-pattern"),
        apiClient.get("/analytics/lifestyle-symptom-pattern"),
      ]);

      setSymptomFrequency(symptomFrequencyResponse.data);
      setSleepPattern(sleepPatternResponse.data);
      setLifestylePattern(lifestylePatternResponse.data);
    } catch (error) {
      setAnalyticsError("Could not load analytics details. Add more logs or check backend connection.");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchAnalyticsDetails();
  }, []);

  return (
    <section className="dashboard-section">
      <div className="section-header analytics-details-header">
        <div>
          <p className="badge">Advanced Analytics</p>
          <h2>Pattern Insights</h2>
          <p>Detailed analytics generated from your health logs.</p>
        </div>

        <button type="button" onClick={fetchAnalyticsDetails} disabled={loading}>
          {loading ? "Refreshing..." : "Refresh Analytics"}
        </button>
      </div>

      {analyticsError && (
        <p className="error-message dashboard-error">{analyticsError}</p>
      )}

      <div className="analytics-details-grid">
        <div className="pattern-card">
          <h3>Symptom Frequency</h3>

          {symptomFrequency.length === 0 ? (
            <p>No symptom frequency data yet.</p>
          ) : (
            <div className="frequency-list">
              {symptomFrequency.map((item) => (
                <article key={item.symptom_name} className="frequency-item">
                  <div>
                    <strong>{item.symptom_name}</strong>
                    <p>Average severity: {formatValue(item.average_severity)}</p>
                  </div>

                  <span>{item.count} logs</span>
                </article>
              ))}
            </div>
          )}
        </div>

        <PatternCard title="Sleep vs Symptoms" data={sleepPattern} />
        <PatternCard title="Lifestyle vs Symptoms" data={lifestylePattern} />
      </div>
    </section>
  );
}

export default AnalyticsDetailsSection;
