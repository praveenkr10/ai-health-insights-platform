from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.sql import func

from app.db.database import Base


class ActivityLog(Base):
    __tablename__ = "activity_logs"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    activity_type = Column(String, nullable=False)
    duration_minutes = Column(Integer, nullable=False)
    intensity = Column(String, nullable=True)
    notes = Column(String, nullable=True)

    timestamp = Column(DateTime(timezone=True), server_default=func.now())
