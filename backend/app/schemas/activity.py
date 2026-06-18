from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class ActivityCreate(BaseModel):
    activity_type: str
    duration_minutes: int = Field(ge=0, le=1440)
    intensity: Optional[str] = None
    notes: Optional[str] = None


class ActivityResponse(BaseModel):
    id: int
    user_id: int
    activity_type: str
    duration_minutes: int
    intensity: Optional[str]
    notes: Optional[str]
    timestamp: datetime

    model_config = ConfigDict(from_attributes=True)
