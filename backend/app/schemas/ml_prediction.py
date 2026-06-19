from typing import Optional

from pydantic import BaseModel, Field


class SymptomRiskPredictionRequest(BaseModel):
    symptom_name: str

    sleep_hours: float = Field(ge=0, le=24)
    sleep_quality: int = Field(ge=1, le=5)
    stress_level: int = Field(ge=1, le=10)
    water_intake_litres: float = Field(ge=0, le=10)
    screen_time_hours: float = Field(ge=0, le=24)
    caffeine_cups: float = Field(ge=0, le=20)
    exercise_minutes: int = Field(ge=0, le=1440)
    work_hours: float = Field(ge=0, le=24)
    travel_minutes: int = Field(ge=0, le=1440)


class RiskFactorItem(BaseModel):
    factor: str
    value: float
    reason: str


class SymptomRiskPredictionResponse(BaseModel):
    symptom_name: str
    symptom_occurred_prediction: int
    risk_probability: float
    risk_percentage: float
    risk_level: str
    top_risk_factors: list[RiskFactorItem]
    explanation: str


class FeatureImportanceItem(BaseModel):
    feature: str
    importance: float


class FeatureImportanceResponse(BaseModel):
    model_name: str
    top_features: list[FeatureImportanceItem]


class ModelMetricsResponse(BaseModel):
    model_type: str
    dataset_type: str
    accuracy: Optional[float]
    precision: Optional[float]
    recall: Optional[float]
    f1_score: Optional[float]
    roc_auc: Optional[float]
    note: str
