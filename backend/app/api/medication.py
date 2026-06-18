from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.user import User
from app.models.medication import MedicationLog
from app.schemas.medication import MedicationCreate, MedicationResponse
from app.api.users import get_current_user

router = APIRouter(
    prefix="/medications",
    tags=["Medications"]
)


@router.post("/", response_model=MedicationResponse)
def create_medication_log(
    medication: MedicationCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    new_medication_log = MedicationLog(
        user_id=current_user.id,
        medication_name=medication.medication_name,
        dosage=medication.dosage,
        reason=medication.reason,
        notes=medication.notes,
        taken_at=medication.taken_at
    )

    db.add(new_medication_log)
    db.commit()
    db.refresh(new_medication_log)

    return new_medication_log


@router.get("/", response_model=list[MedicationResponse])
def list_my_medication_logs(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    medication_logs = (
        db.query(MedicationLog)
        .filter(MedicationLog.user_id == current_user.id)
        .order_by(MedicationLog.timestamp.desc())
        .all()
    )

    return medication_logs
