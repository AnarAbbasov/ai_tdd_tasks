from dataclasses import dataclass
from typing import Optional

@dataclass
class Task:
    id: str
    title: str
    completed: bool = False
    due_date: Optional[str] = None