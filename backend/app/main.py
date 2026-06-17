from fastapi import FastAPI

app = FastAPI(
    title="AI Health Insights Platform",
    description="A health analytics platform for discovering symptom, lifestyle, food, and activity patterns.",
    version="0.1.0"
)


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