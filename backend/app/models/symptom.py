from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.sql import func

from app.db.database import Base


class SymptomLog(Base):
    __tablename__ = "symptom_logs"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    symptom_name = Column(String, nullable=False)
    severity = Column(Integer, nullable=False)
    notes = Column(String, nullable=True)

    timestamp = Column(DateTime(timezone=True), server_default=func.now())
