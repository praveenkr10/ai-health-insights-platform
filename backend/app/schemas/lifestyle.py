from datetime import date, datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class LifestyleCreate(BaseModel):
    log_date: date

    stress_level: Optional[int] = Field(default=None, ge=1, le=10)
    water_intake_litres: Optional[float] = Field(default=None, ge=0, le=10)
    screen_time_hours: Optional[float] = Field(default=None, ge=0, le=24)
    caffeine_cups: Optional[float] = Field(default=None, ge=0, le=20)
    exercise_minutes: Optional[int] = Field(default=None, ge=0, le=1440)
    work_hours: Optional[float] = Field(default=None, ge=0, le=24)
    travel_minutes: Optional[int] = Field(default=None, ge=0, le=1440)

    notes: Optional[str] = None


class LifestyleResponse(BaseModel):
    id: int
    user_id: int
    log_date: date

    stress_level: Optional[int]
    water_intake_litres: Optional[float]
    screen_time_hours: Optional[float]
    caffeine_cups: Optional[float]
    exercise_minutes: Optional[int]
    work_hours: Optional[float]
    travel_minutes: Optional[int]

    notes: Optional[str]
    timestamp: datetime

    model_config = ConfigDict(from_attributes=True)
