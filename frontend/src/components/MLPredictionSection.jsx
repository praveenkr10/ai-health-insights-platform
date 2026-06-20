import { useState } from "react";
import { apiClient } from "../api/client";

function MLPredictionSection() {
  const [predictionResult, setPredictionResult] = useState(null);
  const [predictionError, setPredictionError] = useState("");

  const [predictionForm, setPredictionForm] = useState({
    symptom_name: "Headache",
    sleep_hours: 7,
    sleep_quality: 3,
    stress_level: 5,
    water_intake_litres: 2,
    screen_time_hours: 6,
    caffeine_cups: 1,
    exercise_minutes: 30,
    work_hours: 7,
    travel_minutes: 30,
  });

  const updatePredictionField = (event) => {
    setPredictionForm({
      ...predictionForm,
      [event.target.name]: event.target.value,
    });
  };

  const predictSymptomRisk = async (event) => {
    event.preventDefault();
    setPredictionError("");
    setPredictionResult(null);

    try {
      const payload = {
        symptom_name: predictionForm.symptom_name,
        sleep_hours: Number(predictionForm.sleep_hours),
        sleep_quality: Number(predictionForm.sleep_quality),
        stress_level: Number(predictionForm.stress_level),
        water_intake_litres: Number(predictionForm.water_intake_litres),
        screen_time_hours: Number(predictionForm.screen_time_hours),
        caffeine_cups: Number(predictionForm.caffeine_cups),
        exercise_minutes: Number(predictionForm.exercise_minutes),
        work_hours: Number(predictionForm.work_hours),
        travel_minutes: Number(predictionForm.travel_minutes),
      };

      const response = await apiClient.post("/ml/predict-symptom-risk", payload);

      setPredictionResult(response.data);
    } catch (error) {
      const backendMessage = error.response?.data?.detail;

      if (backendMessage) {
        setPredictionError(backendMessage);
      } else {
        setPredictionError("Could not generate prediction. Check backend and model files.");
      }
    }
  };

  return (
    <section className="dashboard-section">
      <div className="section-header">
        <p className="badge">AI Prediction</p>
        <h2>Symptom Risk Prediction</h2>
        <p>Estimate possible symptom risk from lifestyle inputs.</p>
      </div>

      <form onSubmit={predictSymptomRisk} className="prediction-form">
        <label>
          Symptom Name
          <select
            name="symptom_name"
            value={predictionForm.symptom_name}
            onChange={updatePredictionField}
          >
            <option value="Headache">Headache</option>
            <option value="Fatigue">Fatigue</option>
            <option value="Nausea">Nausea</option>
            <option value="Stomach pain">Stomach pain</option>
            <option value="Anxiety">Anxiety</option>
          </select>
        </label>

        <label>
          Sleep Hours
          <input
            name="sleep_hours"
            type="number"
            min="0"
            max="24"
            step="0.5"
            value={predictionForm.sleep_hours}
            onChange={updatePredictionField}
          />
        </label>

        <label>
          Sleep Quality
          <input
            name="sleep_quality"
            type="number"
            min="1"
            max="5"
            value={predictionForm.sleep_quality}
            onChange={updatePredictionField}
          />
        </label>

        <label>
          Stress Level
          <input
            name="stress_level"
            type="number"
            min="1"
            max="10"
            value={predictionForm.stress_level}
            onChange={updatePredictionField}
          />
        </label>

        <label>
          Water Intake Litres
          <input
            name="water_intake_litres"
            type="number"
            min="0"
            max="10"
            step="0.1"
            value={predictionForm.water_intake_litres}
            onChange={updatePredictionField}
          />
        </label>

        <label>
          Screen Time Hours
          <input
            name="screen_time_hours"
            type="number"
            min="0"
            max="24"
            step="0.5"
            value={predictionForm.screen_time_hours}
            onChange={updatePredictionField}
          />
        </label>

        <label>
          Caffeine Cups
          <input
            name="caffeine_cups"
            type="number"
            min="0"
            max="20"
            step="0.5"
            value={predictionForm.caffeine_cups}
            onChange={updatePredictionField}
          />
        </label>

        <label>
          Exercise Minutes
          <input
            name="exercise_minutes"
            type="number"
            min="0"
            max="1440"
            value={predictionForm.exercise_minutes}
            onChange={updatePredictionField}
          />
        </label>

        <label>
          Work Hours
          <input
            name="work_hours"
            type="number"
            min="0"
            max="24"
            step="0.5"
            value={predictionForm.work_hours}
            onChange={updatePredictionField}
          />
        </label>

        <label>
          Travel Minutes
          <input
            name="travel_minutes"
            type="number"
            min="0"
            max="1440"
            value={predictionForm.travel_minutes}
            onChange={updatePredictionField}
          />
        </label>

        <button type="submit">Predict Symptom Risk</button>
      </form>

      {predictionError && (
        <p className="error-message dashboard-error">{predictionError}</p>
      )}

      {predictionResult && (
        <div className="prediction-result">
          <div className="prediction-main">
            <div>
              <span>Risk Level</span>
              <strong>{predictionResult.risk_level}</strong>
            </div>

            <div>
              <span>Risk Percentage</span>
              <strong>{predictionResult.risk_percentage}%</strong>
            </div>

            <div>
              <span>Prediction</span>
              <strong>
                {predictionResult.symptom_occurred_prediction === 1
                  ? "Possible Risk"
                  : "Lower Risk"}
              </strong>
            </div>
          </div>

          <div className="prediction-explanation">
            <h3>Explanation</h3>
            <p>{predictionResult.explanation}</p>
          </div>

          <div className="risk-factor-list">
            <h3>Top Risk Factors</h3>

            {predictionResult.top_risk_factors.length === 0 ? (
              <p>No major risk factors detected from the provided inputs.</p>
            ) : (
              predictionResult.top_risk_factors.map((factor, index) => (
                <article key={index} className="risk-factor-item">
                  <strong>{factor.factor}</strong>
                  <span>Value: {factor.value}</span>
                  <p>{factor.reason}</p>
                </article>
              ))
            )}
          </div>
        </div>
      )}
    </section>
  );
}

export default MLPredictionSection;
