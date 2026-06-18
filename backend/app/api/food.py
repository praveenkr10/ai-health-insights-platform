from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.user import User
from app.models.food import FoodLog
from app.schemas.food import FoodCreate, FoodResponse
from app.api.users import get_current_user

router = APIRouter(
    prefix="/food",
    tags=["Food"]
)


@router.post("/", response_model=FoodResponse)
def create_food_log(
    food: FoodCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    new_food_log = FoodLog(
        user_id=current_user.id,
        meal_type=food.meal_type,
        food_name=food.food_name,
        ingredients=food.ingredients,
        notes=food.notes
    )

    db.add(new_food_log)
    db.commit()
    db.refresh(new_food_log)

    return new_food_log


@router.get("/", response_model=list[FoodResponse])
def list_my_food_logs(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    food_logs = (
        db.query(FoodLog)
        .filter(FoodLog.user_id == current_user.id)
        .order_by(FoodLog.timestamp.desc())
        .all()
    )

    return food_logs
