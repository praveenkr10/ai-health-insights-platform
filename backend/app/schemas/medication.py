from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict


class MedicationCreate(BaseModel):
    medication_name: str
    dosage: Optional[str] = None
    reason: Optional[str] = None
    notes: Optional[str] = None
    taken_at: Optional[datetime] = None


class MedicationResponse(BaseModel):
    id: int
    user_id: int
    medication_name: str
    dosage: Optional[str]
    reason: Optional[str]
    notes: Optional[str]
    taken_at: Optional[datetime]
    timestamp: datetime

    model_config = ConfigDict(from_attributes=True)
