# Project Structure

This document explains the structure of the AI Health Insights Platform repository.

## Root Folder

health-insights-platform/
- backend/
- docs/
- README.md
- .gitignore

## Backend Folder

backend/
- app/
- tests/
- requirements.txt
- .env.example

The backend folder contains the FastAPI application, database models, schemas, API routes, machine learning pipeline, and automated tests.

## App Folder

backend/app/
- api/
- core/
- db/
- ml/
- models/
- schemas/
- main.py

## API Layer

backend/app/api/

This folder contains FastAPI route files.

Current API modules:
- users.py
- symptoms.py
- sleep.py
- food.py
- lifestyle.py
- medication.py
- activity.py
- analytics.py
- ml.py

## Models Layer

backend/app/models/

This folder contains SQLAlchemy database models.

Examples:
- User
- SymptomLog
- SleepLog
- FoodLog
- LifestyleLog
- MedicationLog
- ActivityLog

## Schemas Layer

backend/app/schemas/

This folder contains Pydantic schemas used for request validation and response formatting.

## Database Layer

backend/app/db/

This folder contains database setup code, including SQLAlchemy engine and session handling.

## Core Layer

backend/app/core/

This folder contains shared security code such as password hashing and JWT support.

## Machine Learning Layer

backend/app/ml/

This folder contains the ML pipeline:
- Synthetic data generation
- Model training
- Prediction logic
- Feature importance
- Model metrics

## Tests Folder

backend/tests/

This folder contains automated backend tests using pytest and FastAPI TestClient.

## Docs Folder

docs/

This folder contains project documentation such as API examples, project structure, and development notes.

## Design Pattern

The project follows a layered structure:

API routes -> Schemas -> Models -> Database

API routes -> ML helper functions -> Saved model files
