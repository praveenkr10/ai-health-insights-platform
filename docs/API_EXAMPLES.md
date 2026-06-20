# API Examples

This document provides example requests and responses for the AI Health Insights Platform backend.

## Authentication Flow

Most endpoints require a JWT access token.

Flow:

1. Register a user.
2. Login with email and password.
3. Copy the access token.
4. Click Authorize in Swagger.
5. Paste the token.

Authorization header format:

Authorization: Bearer <access_token>

## Register User

POST /users/register

Request:

{
  "name": "Test User",
  "email": "test@example.com",
  "password": "test1234"
}

## Login User

POST /users/login

Request:

{
  "email": "test@example.com",
  "password": "test1234"
}

Response:

{
  "access_token": "jwt_token_here",
  "token_type": "bearer"
}

## Create Symptom Log

POST /symptoms/

Request:

{
  "symptom_name": "Headache",
  "severity": 7,
  "notes": "Headache after long screen time"
}

## Create Sleep Log

POST /sleep/

Request:

{
  "hours": 5.5,
  "quality": 2,
  "notes": "Poor sleep due to stress"
}

## Create Lifestyle Log

POST /lifestyle/

Request:

{
  "log_date": "2026-06-20",
  "stress_level": 8,
  "water_intake_litres": 1.2,
  "screen_time_hours": 9,
  "caffeine_cups": 3,
  "exercise_minutes": 0,
  "work_hours": 8,
  "travel_minutes": 60,
  "notes": "Long work day with high screen time"
}

## Analytics Summary

GET /analytics/summary

Returns total logs, average sleep, average stress, average screen time, and most recent symptom.

## Symptom Frequency

GET /analytics/symptom-frequency

Returns symptom count, average severity, and latest timestamp for each symptom.

## ML Symptom Risk Prediction

POST /ml/predict-symptom-risk

Request:

{
  "symptom_name": "Headache",
  "sleep_hours": 5,
  "sleep_quality": 2,
  "stress_level": 8,
  "water_intake_litres": 1.2,
  "screen_time_hours": 9,
  "caffeine_cups": 3,
  "exercise_minutes": 0,
  "work_hours": 8,
  "travel_minutes": 60
}

Response includes:

- symptom_occurred_prediction
- risk_probability
- risk_percentage
- risk_level
- top_risk_factors
- explanation

## Feature Importance

GET /ml/feature-importance

Returns the most important model features used by the Random Forest model.

## Model Metrics

GET /ml/model-metrics

Returns model evaluation metrics such as accuracy, precision, recall, F1 score, and ROC AUC.

## Notes

- All protected endpoints require JWT authentication.
- The ML model is trained on synthetic health data.
- Predictions are correlation-based.
- This project is not a medical diagnosis tool.
