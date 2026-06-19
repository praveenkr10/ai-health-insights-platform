from collections import Counter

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
from app.schemas.analytics import (
    AnalyticsSummary,
    SymptomFrequencyItem,
    SleepSymptomPattern,
    LifestyleSymptomPattern
)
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
    total_symptom_logs = db.query(SymptomLog).filter(SymptomLog.user_id == current_user.id).count()
    total_sleep_logs = db.query(SleepLog).filter(SleepLog.user_id == current_user.id).count()
    total_food_logs = db.query(FoodLog).filter(FoodLog.user_id == current_user.id).count()
    total_lifestyle_logs = db.query(LifestyleLog).filter(LifestyleLog.user_id == current_user.id).count()
    total_medication_logs = db.query(MedicationLog).filter(MedicationLog.user_id == current_user.id).count()
    total_activity_logs = db.query(ActivityLog).filter(ActivityLog.user_id == current_user.id).count()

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


@router.get("/symptom-frequency", response_model=list[SymptomFrequencyItem])
def get_symptom_frequency(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    results = (
        db.query(
            SymptomLog.symptom_name.label("symptom_name"),
            func.count(SymptomLog.id).label("count"),
            func.avg(SymptomLog.severity).label("average_severity"),
            func.max(SymptomLog.timestamp).label("latest_timestamp")
        )
        .filter(SymptomLog.user_id == current_user.id)
        .group_by(SymptomLog.symptom_name)
        .order_by(func.count(SymptomLog.id).desc())
        .all()
    )

    return [
        SymptomFrequencyItem(
            symptom_name=row.symptom_name,
            count=row.count,
            average_severity=round(row.average_severity, 2) if row.average_severity else None,
            latest_timestamp=row.latest_timestamp
        )
        for row in results
    ]


@router.get("/sleep-symptom-pattern", response_model=SleepSymptomPattern)
def get_sleep_symptom_pattern(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    sleep_logs = db.query(SleepLog).filter(SleepLog.user_id == current_user.id).all()
    symptom_logs = db.query(SymptomLog).filter(SymptomLog.user_id == current_user.id).all()

    low_sleep_dates = set()

    for sleep_log in sleep_logs:
        if sleep_log.hours < 6:
            low_sleep_dates.add(sleep_log.timestamp.date())

    symptoms_on_low_sleep_days = []

    for symptom_log in symptom_logs:
        if symptom_log.timestamp.date() in low_sleep_dates:
            symptoms_on_low_sleep_days.append(symptom_log)

    symptom_names = [symptom.symptom_name for symptom in symptoms_on_low_sleep_days]
    severities = [symptom.severity for symptom in symptoms_on_low_sleep_days]

    most_common_symptom = None

    if symptom_names:
        most_common_symptom = Counter(symptom_names).most_common(1)[0][0]

    average_severity = None

    if severities:
        average_severity = round(sum(severities) / len(severities), 2)

    if not sleep_logs:
        insight = "No sleep logs available yet. Add sleep data to generate sleep-related insights."
    elif not symptoms_on_low_sleep_days:
        insight = "No symptom logs were found on low-sleep days yet."
    else:
        insight = (
            f"{len(symptoms_on_low_sleep_days)} symptom log(s) were found on days "
            f"where sleep was less than 6 hours. The most common symptom was "
            f"{most_common_symptom}."
        )

    return SleepSymptomPattern(
        total_sleep_logs=len(sleep_logs),
        low_sleep_days=len(low_sleep_dates),
        symptom_logs_on_low_sleep_days=len(symptoms_on_low_sleep_days),
        average_symptom_severity_on_low_sleep_days=average_severity,
        most_common_symptom_on_low_sleep_days=most_common_symptom,
        insight=insight
    )


@router.get("/lifestyle-symptom-pattern", response_model=LifestyleSymptomPattern)
def get_lifestyle_symptom_pattern(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    lifestyle_logs = db.query(LifestyleLog).filter(LifestyleLog.user_id == current_user.id).all()
    symptom_logs = db.query(SymptomLog).filter(SymptomLog.user_id == current_user.id).all()

    high_stress_dates = set()
    high_screen_time_dates = set()
    low_water_dates = set()
    high_caffeine_dates = set()

    for log in lifestyle_logs:
        if log.stress_level is not None and log.stress_level >= 7:
            high_stress_dates.add(log.log_date)

        if log.screen_time_hours is not None and log.screen_time_hours >= 8:
            high_screen_time_dates.add(log.log_date)

        if log.water_intake_litres is not None and log.water_intake_litres <= 1.5:
            low_water_dates.add(log.log_date)

        if log.caffeine_cups is not None and log.caffeine_cups >= 3:
            high_caffeine_dates.add(log.log_date)

    symptoms_on_high_stress_days = []
    symptoms_on_high_screen_time_days = []
    symptoms_on_low_water_days = []
    symptoms_on_high_caffeine_days = []
    symptoms_on_any_lifestyle_risk_day = []

    lifestyle_risk_dates = (
        high_stress_dates
        | high_screen_time_dates
        | low_water_dates
        | high_caffeine_dates
    )

    for symptom in symptom_logs:
        symptom_date = symptom.timestamp.date()

        if symptom_date in high_stress_dates:
            symptoms_on_high_stress_days.append(symptom)

        if symptom_date in high_screen_time_dates:
            symptoms_on_high_screen_time_days.append(symptom)

        if symptom_date in low_water_dates:
            symptoms_on_low_water_days.append(symptom)

        if symptom_date in high_caffeine_dates:
            symptoms_on_high_caffeine_days.append(symptom)

        if symptom_date in lifestyle_risk_dates:
            symptoms_on_any_lifestyle_risk_day.append(symptom)

    symptom_names = [
        symptom.symptom_name
        for symptom in symptoms_on_any_lifestyle_risk_day
    ]

    most_common_symptom = None

    if symptom_names:
        most_common_symptom = Counter(symptom_names).most_common(1)[0][0]

    if not lifestyle_logs:
        insight = "No lifestyle logs available yet. Add lifestyle data to generate lifestyle-related insights."
    elif not symptoms_on_any_lifestyle_risk_day:
        insight = "No symptoms were found on high-risk lifestyle days yet."
    else:
        insight = (
            f"{len(symptoms_on_any_lifestyle_risk_day)} symptom log(s) were found on days "
            f"with high stress, high screen time, low water intake, or high caffeine. "
            f"The most common symptom was {most_common_symptom}."
        )

    return LifestyleSymptomPattern(
        total_lifestyle_logs=len(lifestyle_logs),
        total_symptom_logs=len(symptom_logs),
        high_stress_days=len(high_stress_dates),
        symptoms_on_high_stress_days=len(symptoms_on_high_stress_days),
        high_screen_time_days=len(high_screen_time_dates),
        symptoms_on_high_screen_time_days=len(symptoms_on_high_screen_time_days),
        low_water_days=len(low_water_dates),
        symptoms_on_low_water_days=len(symptoms_on_low_water_days),
        high_caffeine_days=len(high_caffeine_dates),
        symptoms_on_high_caffeine_days=len(symptoms_on_high_caffeine_days),
        most_common_symptom_on_lifestyle_risk_days=most_common_symptom,
        insight=insight
    )
