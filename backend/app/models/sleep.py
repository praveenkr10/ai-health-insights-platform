from sqlalchemy import Column, Integer, Float, String, DateTime, ForeignKey
from sqlalchemy.sql import func

from app.db.database import Base


class SleepLog(Base):
    __tablename__ = "sleep_logs"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    hours = Column(Float, nullable=False)
    quality = Column(Integer, nullable=False)
    notes = Column(String, nullable=True)

    timestamp = Column(DateTime(timezone=True), server_default=func.now())
