from pathlib import Path

from fastapi import APIRouter, Depends, HTTPException

from app.api.users import get_current_user
from app.ml.predict import predict_symptom_risk
from app.ml.feature_importance import get_feature_importance
from app.ml.model_metrics import get_model_metrics_summary
from app.models.user import User
from app.schemas.ml_prediction import (
    SymptomRiskPredictionRequest,
    SymptomRiskPredictionResponse,
    FeatureImportanceResponse,
    ModelMetricsResponse
)

router = APIRouter(
    prefix="/ml",
    tags=["Machine Learning"]
)

MODEL_PATH = Path("app/ml/saved_models/symptom_risk_model.joblib")
METRICS_PATH = Path("app/ml/saved_models/model_metrics.json")


@router.post("/predict-symptom-risk", response_model=SymptomRiskPredictionResponse)
def predict_symptom_risk_endpoint(
    request: SymptomRiskPredictionRequest,
    current_user: User = Depends(get_current_user)
):
    if not MODEL_PATH.exists():
        raise HTTPException(
            status_code=500,
            detail="Trained ML model not found. Run app/ml/train_model.py first."
        )

    input_data = {
        "symptom_name": request.symptom_name,
        "sleep_hours": request.sleep_hours,
        "sleep_quality": request.sleep_quality,
        "stress_level": request.stress_level,
        "water_intake_litres": request.water_intake_litres,
        "screen_time_hours": request.screen_time_hours,
        "caffeine_cups": request.caffeine_cups,
        "exercise_minutes": request.exercise_minutes,
        "work_hours": request.work_hours,
        "travel_minutes": request.travel_minutes
    }

    try:
        result = predict_symptom_risk(
            input_data=input_data,
            model_path=MODEL_PATH
        )

        return result

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Prediction failed: {str(error)}"
        )


@router.get("/feature-importance", response_model=FeatureImportanceResponse)
def feature_importance_endpoint(
    current_user: User = Depends(get_current_user)
):
    if not MODEL_PATH.exists():
        raise HTTPException(
            status_code=500,
            detail="Trained ML model not found. Run app/ml/train_model.py first."
        )

    try:
        return get_feature_importance(
            model_path=MODEL_PATH,
            top_n=10
        )

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Feature importance calculation failed: {str(error)}"
        )


@router.get("/model-metrics", response_model=ModelMetricsResponse)
def model_metrics_endpoint(
    current_user: User = Depends(get_current_user)
):
    if not METRICS_PATH.exists():
        raise HTTPException(
            status_code=500,
            detail="Model metrics file not found. Run app/ml/train_model.py first."
        )

    try:
        return get_model_metrics_summary(
            metrics_path=METRICS_PATH
        )

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Loading model metrics failed: {str(error)}"
        )
