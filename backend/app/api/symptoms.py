from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.user import User
from app.models.symptom import SymptomLog
from app.schemas.symptom import SymptomCreate, SymptomResponse
from app.api.users import get_current_user

router = APIRouter(
    prefix="/symptoms",
    tags=["Symptoms"]
)


@router.post("/", response_model=SymptomResponse)
def create_symptom_log(
    symptom: SymptomCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    new_symptom = SymptomLog(
        user_id=current_user.id,
        symptom_name=symptom.symptom_name,
        severity=symptom.severity,
        notes=symptom.notes
    )

    db.add(new_symptom)
    db.commit()
    db.refresh(new_symptom)

    return new_symptom


@router.get("/", response_model=list[SymptomResponse])
def list_my_symptom_logs(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    symptoms = (
        db.query(SymptomLog)
        .filter(SymptomLog.user_id == current_user.id)
        .order_by(SymptomLog.timestamp.desc())
        .all()
    )

    return symptoms
