from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.db.database import Base, engine
from app.models import (
    user,
    symptom,
    sleep,
    food,
    lifestyle,
    medication,
    activity
)
from app.api import (
    users,
    symptoms,
    sleep as sleep_api,
    food as food_api,
    lifestyle as lifestyle_api,
    medication as medication_api,
    activity as activity_api,
    analytics as analytics_api,
    ml as ml_api
)

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI Health Insights Platform",
    description="A health analytics platform for discovering symptom, lifestyle, food, and activity patterns.",
    version="0.1.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(users.router)
app.include_router(symptoms.router)
app.include_router(sleep_api.router)
app.include_router(food_api.router)
app.include_router(lifestyle_api.router)
app.include_router(medication_api.router)
app.include_router(activity_api.router)
app.include_router(analytics_api.router)
app.include_router(ml_api.router)


@app.get("/")
def root():
    return {
        "message": "Welcome to AI Health Insights Platform"
    }


@app.get("/health")
def health_check():
    return {
        "status": "OK"
    }
