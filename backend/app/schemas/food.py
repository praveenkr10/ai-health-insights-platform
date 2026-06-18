from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict


class FoodCreate(BaseModel):
    meal_type: str
    food_name: str
    ingredients: Optional[str] = None
    notes: Optional[str] = None


class FoodResponse(BaseModel):
    id: int
    user_id: int
    meal_type: str
    food_name: str
    ingredients: Optional[str]
    notes: Optional[str]
    timestamp: datetime

    model_config = ConfigDict(from_attributes=True)
