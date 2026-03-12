from fastapi import APIRouter, HTTPException
from .domain.service import TaskService

router = APIRouter()
service = TaskService()

@router.post("/tasks", status_code=201)
def create_task(payload: dict):
    try:
        task = service.create_task(payload["title"])
        return task.__dict__
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/tasks")
def list_tasks():
    return [t.__dict__ for t in service.list_tasks()]

@router.patch("/tasks/{task_id}/complete")
def complete_task(task_id: str):
    try:
        task = service.complete_task(task_id)
        return task.__dict__
    except KeyError:
        raise HTTPException(status_code=404, detail="Task not found")

@router.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: str):
    service.delete_task(task_id)