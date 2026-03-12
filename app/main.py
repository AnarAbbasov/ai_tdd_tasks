from fastapi import FastAPI
from app.domain.service import TaskService

task_service = TaskService()  # ← define first

app = FastAPI()

from .routes import router  # ← import AFTER task_service exists
app.include_router(router)