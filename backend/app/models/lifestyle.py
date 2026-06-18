from sqlalchemy import Column, Integer, Float, String, Date, DateTime, ForeignKey
from sqlalchemy.sql import func

from app.db.database import Base


class LifestyleLog(Base):
    __tablename__ = "lifestyle_logs"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    log_date = Column(Date, nullable=False)

    stress_level = Column(Integer, nullable=True)
    water_intake_litres = Column(Float, nullable=True)
    screen_time_hours = Column(Float, nullable=True)
    caffeine_cups = Column(Float, nullable=True)
    exercise_minutes = Column(Integer, nullable=True)
    work_hours = Column(Float, nullable=True)
    travel_minutes = Column(Integer, nullable=True)

    notes = Column(String, nullable=True)

    timestamp = Column(DateTime(timezone=True), server_default=func.now())
