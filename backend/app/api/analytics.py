from fastapi import APIRouter, Depends
from sqlalchemy import func
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.user import User
from app.models.symptom import SymptomLog
from app.models.sleep import SleepLog
from app.models.food import FoodLog
from app.models.lifestyle import LifestyleLog
from app.models.medication import MedicationLog
from app.models.activity import ActivityLog
from app.schemas.analytics import AnalyticsSummary
from app.api.users import get_current_user

router = APIRouter(
    prefix="/analytics",
    tags=["Analytics"]
)


@router.get("/summary", response_model=AnalyticsSummary)
def get_analytics_summary(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    total_symptom_logs = (
        db.query(SymptomLog)
        .filter(SymptomLog.user_id == current_user.id)
        .count()
    )

    total_sleep_logs = (
        db.query(SleepLog)
        .filter(SleepLog.user_id == current_user.id)
        .count()
    )

    total_food_logs = (
        db.query(FoodLog)
        .filter(FoodLog.user_id == current_user.id)
        .count()
    )

    total_lifestyle_logs = (
        db.query(LifestyleLog)
        .filter(LifestyleLog.user_id == current_user.id)
        .count()
    )

    total_medication_logs = (
        db.query(MedicationLog)
        .filter(MedicationLog.user_id == current_user.id)
        .count()
    )

    total_activity_logs = (
        db.query(ActivityLog)
        .filter(ActivityLog.user_id == current_user.id)
        .count()
    )

    average_sleep_hours = (
        db.query(func.avg(SleepLog.hours))
        .filter(SleepLog.user_id == current_user.id)
        .scalar()
    )

    average_stress_level = (
        db.query(func.avg(LifestyleLog.stress_level))
        .filter(
            LifestyleLog.user_id == current_user.id,
            LifestyleLog.stress_level.isnot(None)
        )
        .scalar()
    )

    average_screen_time_hours = (
        db.query(func.avg(LifestyleLog.screen_time_hours))
        .filter(
            LifestyleLog.user_id == current_user.id,
            LifestyleLog.screen_time_hours.isnot(None)
        )
        .scalar()
    )

    most_recent_symptom_log = (
        db.query(SymptomLog)
        .filter(SymptomLog.user_id == current_user.id)
        .order_by(SymptomLog.timestamp.desc())
        .first()
    )

    return AnalyticsSummary(
        total_symptom_logs=total_symptom_logs,
        total_sleep_logs=total_sleep_logs,
        total_food_logs=total_food_logs,
        total_lifestyle_logs=total_lifestyle_logs,
        total_medication_logs=total_medication_logs,
        total_activity_logs=total_activity_logs,
        average_sleep_hours=round(average_sleep_hours, 2) if average_sleep_hours else None,
        average_stress_level=round(average_stress_level, 2) if average_stress_level else None,
        average_screen_time_hours=round(average_screen_time_hours, 2) if average_screen_time_hours else None,
        most_recent_symptom=most_recent_symptom_log.symptom_name if most_recent_symptom_log else None,
        most_recent_symptom_severity=most_recent_symptom_log.severity if most_recent_symptom_log else None
    )
