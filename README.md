# AI Health Insights Platform

AI Health Insights Platform is a full-stack health analytics and machine learning project. It allows users to log symptoms, sleep, food intake, lifestyle factors, medication, and activities. The system analyses health patterns and uses machine learning to estimate possible symptom risk from lifestyle inputs.

## Disclaimer

This project does not provide medical diagnosis, treatment advice, or clinical recommendations. All insights are correlation-based and intended for personal tracking, learning, and portfolio demonstration.

## Tech Stack

- Python
- FastAPI
- SQLAlchemy
- SQLite
- JWT Authentication
- Pydantic
- Pandas
- Scikit-learn
- Random Forest Classifier
- Joblib

## Current Features

### Authentication
- User registration
- User login
- JWT token generation
- Protected routes
- Logged-in user profile

### Health Logging
- Symptom logging
- Sleep logging
- Food logging
- Lifestyle logging
- Medication logging
- Activity logging

### Analytics
- Overall analytics summary
- Symptom frequency analytics
- Sleep vs symptom pattern analysis
- Lifestyle vs symptom pattern analysis

### Machine Learning
- Synthetic health dataset generation
- Model training pipeline
- Symptom risk prediction API
- Prediction-level risk factor explanations
- Feature importance endpoint
- Model metrics endpoint

## API Endpoints

### General
- `GET /`
- `GET /health`

### Users
- `POST /users/register`
- `POST /users/login`
- `GET /users/me`
- `GET /users/`

### Symptoms
- `POST /symptoms/`
- `GET /symptoms/`

### Sleep
- `POST /sleep/`
- `GET /sleep/`

### Food
- `POST /food/`
- `GET /food/`

### Lifestyle
- `POST /lifestyle/`
- `GET /lifestyle/`

### Medications
- `POST /medications/`
- `GET /medications/`

### Activities
- `POST /activities/`
- `GET /activities/`

### Analytics
- `GET /analytics/summary`
- `GET /analytics/symptom-frequency`
- `GET /analytics/sleep-symptom-pattern`
- `GET /analytics/lifestyle-symptom-pattern`

### Machine Learning
- `POST /ml/predict-symptom-risk`
- `GET /ml/feature-importance`
- `GET /ml/model-metrics`

## Machine Learning Overview

The ML model predicts whether a symptom may occur based on lifestyle and health inputs such as:

- Symptom name
- Sleep hours
- Sleep quality
- Stress level
- Water intake
- Screen time
- Caffeine intake
- Exercise minutes
- Work hours
- Travel minutes

The current model is a Random Forest Classifier trained on synthetic health data.

## Local Setup

Go to the backend folder:

```bash
cd backend

## Additional Documentation

- [API Examples](docs/API_EXAMPLES.md)

## Engineering Documentation

- [Project Structure](docs/PROJECT_STRUCTURE.md)
- [Development Notes](docs/DEVELOPMENT_NOTES.md)

## Docker Documentation

- [Docker Setup](docs/DOCKER.md)

## Database Documentation

- [PostgreSQL Configuration](docs/POSTGRESQL.md)

## Final Project Documentation

- [Project Summary](docs/PROJECT_SUMMARY.md)
- [Final QA Checklist](docs/FINAL_QA_CHECKLIST.md)

## Resume and GitHub Text

- [Resume and GitHub Text](docs/RESUME_GITHUB_TEXT.md)
