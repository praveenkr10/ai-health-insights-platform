from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.sql import func

from app.db.database import Base


class FoodLog(Base):
    __tablename__ = "food_logs"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    meal_type = Column(String, nullable=False)
    food_name = Column(String, nullable=False)
    ingredients = Column(String, nullable=True)
    notes = Column(String, nullable=True)

    timestamp = Column(DateTime(timezone=True), server_default=func.now())
