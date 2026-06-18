from fastapi import FastAPI

from app.db.database import Base, engine
from app.models import user, symptom, sleep, food, lifestyle
from app.api import users, symptoms, sleep as sleep_api, food as food_api, lifestyle as lifestyle_api

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI Health Insights Platform",
    description="A health analytics platform for discovering symptom, lifestyle, food, and activity patterns.",
    version="0.1.0"
)

app.include_router(users.router)
app.include_router(symptoms.router)
app.include_router(sleep_api.router)
app.include_router(food_api.router)
app.include_router(lifestyle_api.router)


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
