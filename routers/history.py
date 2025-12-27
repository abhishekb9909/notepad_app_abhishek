from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import crud
import schemas
from database import SessionLocal

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/tasks/done", response_model=list[schemas.Task])
def read_done_tasks(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    tasks = crud.get_tasks_by_status(db, status="done", skip=skip, limit=limit)
    return tasks

@router.get("/tasks/pending", response_model=list[schemas.Task])
def read_pending_tasks(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    tasks = crud.get_tasks_by_status(db, status="pending", skip=skip, limit=limit)
    return tasks