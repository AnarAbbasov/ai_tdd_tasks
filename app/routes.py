from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.main import task_service  # ← import the shared instance

router = APIRouter()

class TaskCreate(BaseModel):
    title: str


@router.post("/tasks", status_code=201)
def create_task(task: TaskCreate):
    return task_service.create_task(task.title)


@router.get("/tasks")
def list_tasks():
    return task_service.list_tasks()

@router.put("/tasks/{task_id}/complete")
def complete_task(task_id: str):
    try:
        return task_service.complete_task(task_id)
    except KeyError:
        raise HTTPException(status_code=404, detail="Task not found")

@router.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: str):
    task_service.delete_task(task_id)