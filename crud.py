from sqlalchemy.orm import Session

import models, schemas
from utils import get_password_hash


def get_user(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()


def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()


def get_users(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.User).offset(skip).limit(limit).all()


def create_user(db: Session, user: schemas.UserCreate):
    hashed_password = get_password_hash(user.password)
    db_user = models.User(email=user.email, hashed_password=hashed_password)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def get_tasks(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Task).offset(skip).limit(limit).all()
def get_task(db: Session, task_id: int):
    return db.query(models.Task).filter(models.Task.id == task_id).first()


def create_user_task(
    db: Session, task: schemas.TaskCreate, user_id: int
):
    db_task = models.Task(**task.dict(), owner_id=user_id)
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task

def update_task(db: Session, task_id: int, task: schemas.TaskUpdate):
    db_task = get_task(db, task_id)
    if db_task:
        update_data = task.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_task, key, value)
        db.commit()
        db.refresh(db_task)
    return db_task

def delete_task(db: Session, task_id: int):
    db_task = get_task(db, task_id)
    if db_task:
        db.delete(db_task)
        db.commit()
    return db_task

def get_tasks_by_status(db: Session, status: str, skip: int = 0, limit: int = 100):
    return db.query(models.Task).filter(models.Task.status == status).offset(skip).limit(limit).all()

def get_calendars(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Calendar).offset(skip).limit(limit).all()


def create_user_calendar(
    db: Session, calendar: schemas.CalendarCreate, user_id: int
):
    db_calendar = models.Calendar(**calendar.dict(), owner_id=user_id)
    db.add(db_calendar)
    db.commit()
    db.refresh(db_calendar)
    return db_calendar
