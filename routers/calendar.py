from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

import auth
import crud, models, schemas
from database import get_db

router = APIRouter()

@router.post("/users/{user_id}/calendars/", response_model=schemas.Calendar)
def create_calendar_for_user(
    user_id: int, calendar: schemas.CalendarCreate, db: Session = Depends(get_db), current_user: models.User = Depends(auth.get_current_active_user)
):
    return crud.create_user_calendar(db=db, calendar=calendar, user_id=user_id)


@router.get("/calendars/", response_model=list[schemas.Calendar])
def read_calendars(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: models.User = Depends(auth.get_current_active_user)):
    calendars = crud.get_calendars(db, skip=skip, limit=limit)
    return calendars