from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.user import User
from app.models.sleep import SleepLog
from app.schemas.sleep import SleepCreate, SleepResponse
from app.api.users import get_current_user

router = APIRouter(
    prefix="/sleep",
    tags=["Sleep"]
)


@router.post("/", response_model=SleepResponse)
def create_sleep_log(
    sleep: SleepCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    new_sleep_log = SleepLog(
        user_id=current_user.id,
        hours=sleep.hours,
        quality=sleep.quality,
        notes=sleep.notes
    )

    db.add(new_sleep_log)
    db.commit()
    db.refresh(new_sleep_log)

    return new_sleep_log


@router.get("/", response_model=list[SleepResponse])
def list_my_sleep_logs(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    sleep_logs = (
        db.query(SleepLog)
        .filter(SleepLog.user_id == current_user.id)
        .order_by(SleepLog.timestamp.desc())
        .all()
    )

    return sleep_logs
