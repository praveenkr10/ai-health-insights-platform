# Development Notes

This document records important engineering decisions made while building the AI Health Insights Platform.

## Project Purpose

The goal of this project is to demonstrate an end-to-end AI/ML engineering workflow using a realistic health analytics use case.

The platform is designed for portfolio demonstration and learning. It is not a medical device and does not provide medical diagnosis.

## Key Engineering Decisions

## FastAPI Backend

FastAPI was selected because it is modern, Python-based, and suitable for building ML APIs.

Benefits:
- Automatic Swagger documentation
- Pydantic validation
- Easy API development
- Good fit for ML model serving

## SQLite for Local Development

SQLite is used in the early version because it is simple and requires no external database setup.

Planned improvement:
- Add PostgreSQL support for production deployment.

## JWT Authentication

JWT authentication is used to protect user-specific health logs.

This allows:
- Secure login
- Protected endpoints
- User-specific data access

## SQLAlchemy ORM

SQLAlchemy is used for database modelling and queries.

This makes it easier to move from SQLite to PostgreSQL later.

## Synthetic ML Dataset

The ML model currently uses synthetic health data.

Reasons:
- Real personal health data is sensitive.
- Synthetic data allows safe ML development.
- It demonstrates the ML pipeline without privacy risk.

Limitation:
- The model is useful for demonstration only.
- It should not be treated as medically accurate.

## Random Forest Model

A Random Forest Classifier is used for the first model version.

Reasons:
- Works well with tabular data
- Handles non-linear patterns
- Provides feature importance
- Easy to explain in interviews

## Explainability Features

The project includes:
- Global feature importance
- Prediction-level risk factor explanations

This helps users understand both overall model behaviour and individual predictions.

## Automated Testing

Basic tests were added using pytest and FastAPI TestClient.

Tests currently cover:
- Health endpoint
- Authentication flow
- Protected routes
- Symptom logging
- ML endpoint behaviour

## GitHub Safety

The project uses .gitignore to avoid committing:
- Real .env files
- Local databases
- Virtual environments
- Cache folders
- Generated model files
- Generated datasets

An .env.example file is included to show required environment variables.

## Current Limitations

- No frontend yet
- SQLite only
- Synthetic ML data only
- No Docker yet
- No cloud deployment yet
- No CI/CD pipeline yet

## Planned Improvements

- React frontend
- Dashboard charts
- Docker setup
- PostgreSQL support
- Cloud deployment
- CI/CD workflow
- Better ML evaluation
- Screenshots and architecture diagram
