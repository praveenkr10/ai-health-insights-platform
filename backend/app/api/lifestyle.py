from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.user import User
from app.models.lifestyle import LifestyleLog
from app.schemas.lifestyle import LifestyleCreate, LifestyleResponse
from app.api.users import get_current_user

router = APIRouter(
    prefix="/lifestyle",
    tags=["Lifestyle"]
)


@router.post("/", response_model=LifestyleResponse)
def create_lifestyle_log(
    lifestyle: LifestyleCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    new_lifestyle_log = LifestyleLog(
        user_id=current_user.id,
        log_date=lifestyle.log_date,
        stress_level=lifestyle.stress_level,
        water_intake_litres=lifestyle.water_intake_litres,
        screen_time_hours=lifestyle.screen_time_hours,
        caffeine_cups=lifestyle.caffeine_cups,
        exercise_minutes=lifestyle.exercise_minutes,
        work_hours=lifestyle.work_hours,
        travel_minutes=lifestyle.travel_minutes,
        notes=lifestyle.notes
    )

    db.add(new_lifestyle_log)
    db.commit()
    db.refresh(new_lifestyle_log)

    return new_lifestyle_log


@router.get("/", response_model=list[LifestyleResponse])
def list_my_lifestyle_logs(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    lifestyle_logs = (
        db.query(LifestyleLog)
        .filter(LifestyleLog.user_id == current_user.id)
        .order_by(LifestyleLog.log_date.desc())
        .all()
    )

    return lifestyle_logs
