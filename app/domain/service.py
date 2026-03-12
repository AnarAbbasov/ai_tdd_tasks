import uuid
from typing import Optional
from .models import Task

class TaskService:
    def __init__(self):
        self._tasks = []

    def create_task(self, title: str, due_date: Optional[str] = None) -> Task:
        if not title or not title.strip():
            raise ValueError("Title is required")

        task = Task(
            id=str(uuid.uuid4()),
            title=title.strip(),
            completed=False,
            due_date=due_date
        )
        self._tasks.append(task)
        return task

    def list_tasks(self):
        return list(self._tasks)

    def complete_task(self, task_id: str) -> Task:
        for t in self._tasks:
            if t.id == task_id:
                t.completed = True
                return t
        raise KeyError("Task not found")

    def delete_task(self, task_id: str):
        self._tasks = [t for t in self._tasks if t.id != task_id]
    
    def reset(self):
        self._tasks = []
    
    
    
    
    
    
    
    
