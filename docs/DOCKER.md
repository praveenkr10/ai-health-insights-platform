# Docker Setup

This document explains how to run the AI Health Insights Platform backend using Docker.

## Purpose

Docker allows the backend to run in a clean container environment instead of depending only on the local machine setup.

This is useful for:

- Consistent development
- Easier deployment
- Portfolio demonstration
- DevOps readiness

## Files Added

- backend/Dockerfile
- backend/.dockerignore
- docker-compose.yml

## Run Backend with Docker

From the project root:

docker compose build

docker compose up

The backend will run at:

http://127.0.0.1:8000

Swagger API docs:

http://127.0.0.1:8000/docs

Health check:

http://127.0.0.1:8000/health

## Stop Docker

Press Control + C.

Then run:

docker compose down

## ML Model Note

Generated ML files are ignored by Git and Docker by default.

If ML prediction endpoints return a model-not-found message, generate and train the model inside the container:

docker compose exec backend python app/ml/generate_synthetic_data.py --rows 5000

docker compose exec backend python app/ml/train_model.py

This will recreate the local synthetic dataset, trained model, and metrics file.
