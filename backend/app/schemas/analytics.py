from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class AnalyticsSummary(BaseModel):
    total_symptom_logs: int
    total_sleep_logs: int
    total_food_logs: int
    total_lifestyle_logs: int
    total_medication_logs: int
    total_activity_logs: int

    average_sleep_hours: Optional[float]
    average_stress_level: Optional[float]
    average_screen_time_hours: Optional[float]

    most_recent_symptom: Optional[str]
    most_recent_symptom_severity: Optional[int]


class SymptomFrequencyItem(BaseModel):
    symptom_name: str
    count: int
    average_severity: Optional[float]
    latest_timestamp: Optional[datetime]


class SleepSymptomPattern(BaseModel):
    total_sleep_logs: int
    low_sleep_days: int
    symptom_logs_on_low_sleep_days: int
    average_symptom_severity_on_low_sleep_days: Optional[float]
    most_common_symptom_on_low_sleep_days: Optional[str]
    insight: str


class LifestyleSymptomPattern(BaseModel):
    total_lifestyle_logs: int
    total_symptom_logs: int

    high_stress_days: int
    symptoms_on_high_stress_days: int

    high_screen_time_days: int
    symptoms_on_high_screen_time_days: int

    low_water_days: int
    symptoms_on_low_water_days: int

    high_caffeine_days: int
    symptoms_on_high_caffeine_days: int

    most_common_symptom_on_lifestyle_risk_days: Optional[str]
    insight: str
