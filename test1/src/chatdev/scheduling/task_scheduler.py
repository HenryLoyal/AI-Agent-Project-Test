from typing import Dict, Any, List, Optional
from datetime import datetime
import time

class Task:
    def __init__(self, task_id: str, description: str, priority: int = 1):
        self.task_id = task_id
        self.description = description
        self.priority = priority
        self.created_at = datetime.now()
        self.completed = False
        self.completed_at = None

    def complete(self):
        self.completed = True
        self.completed_at = datetime.now()

    def to_dict(self) -> Dict[str, Any]:
        return {
            "task_id": self.task_id,
            "description": self.description,
            "priority": self.priority,
            "created_at": self.created_at.isoformat(),
            "completed": self.completed,
            "completed_at": self.completed_at.isoformat() if self.completed_at else None
        }

class TaskScheduler:
    def __init__(self):
        self.tasks: List[Task] = []

    def add_task(self, task_id: str, description: str, priority: int = 1):
        task = Task(task_id, description, priority)
        self.tasks.append(task)
        self.tasks.sort(key=lambda x: x.priority, reverse=True)

    def get_next_task(self) -> Optional[Task]:
        for task in self.tasks:
            if not task.completed:
                return task
        return None

    def complete_task(self, task_id: str):
        for task in self.tasks:
            if task.task_id == task_id and not task.completed:
                task.complete()
                return True
        return False

    def get_all_tasks(self) -> List[Dict[str, Any]]:
        return [task.to_dict() for task in self.tasks]