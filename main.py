from fastapi import FastAPI
from fastapi.responses import FileResponse
from database import engine
import models
from routers import tasks, auth, history, calendar

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(tasks.router)
app.include_router(auth.router)
app.include_router(history.router, prefix="/history")
app.include_router(calendar.router, prefix="/calendar")

@app.get("/")
def read_root():
    return FileResponse("templates/index.html")
