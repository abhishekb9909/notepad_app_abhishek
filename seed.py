from database import SessionLocal, engine
import models
import crud, schemas

def seed_data():
    db = SessionLocal()
    try:
        # Create a user
        user = crud.create_user(db, schemas.UserCreate(email="test@test.com", password="test"))

        # Create some tasks
        crud.create_user_task(db, schemas.TaskCreate(title="Task 1", description="This is a long description of task 1. It is very long and needs to be summarized. I am writing a lot of text here so that the summarizer has something to work with. I hope this is enough text."), user.id)
        crud.create_user_task(db, schemas.TaskCreate(title="Task 2", description="This is another long description, this time for task 2. I am again writing a lot of text to make sure the summarizer has enough to work with. I think this should be sufficient."), user.id)
        crud.create_user_task(db, schemas.TaskCreate(title="Task 3", description="This task has a shorter description."), user.id)

    finally:
        db.close()

if __name__ == "__main__":
    models.Base.metadata.create_all(bind=engine)
    seed_data()
