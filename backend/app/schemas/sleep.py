from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class SleepCreate(BaseModel):
    hours: float = Field(gt=0, le=24)
    quality: int = Field(ge=1, le=5)
    notes: Optional[str] = None


class SleepResponse(BaseModel):
    id: int
    user_id: int
    hours: float
    quality: int
    notes: Optional[str]
    timestamp: datetime

    model_config = ConfigDict(from_attributes=True)
