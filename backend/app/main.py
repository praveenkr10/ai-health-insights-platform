from fastapi import FastAPI

from app.db.database import Base, engine
from app.models import user
from app.api import users

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI Health Insights Platform",
    description="A health analytics platform for discovering symptom, lifestyle, food, and activity patterns.",
    version="0.1.0"
)

app.include_router(users.router)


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
