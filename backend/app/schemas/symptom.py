from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class SymptomCreate(BaseModel):
    symptom_name: str
    severity: int = Field(ge=1, le=10)
    notes: Optional[str] = None


class SymptomResponse(BaseModel):
    id: int
    user_id: int
    symptom_name: str
    severity: int
    notes: Optional[str]
    timestamp: datetime

    model_config = ConfigDict(from_attributes=True)
