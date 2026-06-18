from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.user import User
from app.models.activity import ActivityLog
from app.schemas.activity import ActivityCreate, ActivityResponse
from app.api.users import get_current_user

router = APIRouter(
    prefix="/activities",
    tags=["Activities"]
)


@router.post("/", response_model=ActivityResponse)
def create_activity_log(
    activity: ActivityCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    new_activity_log = ActivityLog(
        user_id=current_user.id,
        activity_type=activity.activity_type,
        duration_minutes=activity.duration_minutes,
        intensity=activity.intensity,
        notes=activity.notes
    )

    db.add(new_activity_log)
    db.commit()
    db.refresh(new_activity_log)

    return new_activity_log


@router.get("/", response_model=list[ActivityResponse])
def list_my_activity_logs(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    activity_logs = (
        db.query(ActivityLog)
        .filter(ActivityLog.user_id == current_user.id)
        .order_by(ActivityLog.timestamp.desc())
        .all()
    )

    return activity_logs
