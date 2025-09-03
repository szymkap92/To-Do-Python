import json
import os
from typing import List, Optional
from datetime import datetime

from models.task import Task


class TaskManager:
    def __init__(self, data_file: str = "tasks.json"):
        self.data_file = data_file
        self._tasks: List[Task] = []
        self._next_id = 1
        self.load_tasks()
    
    def load_tasks(self) -> None:
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self._tasks = [Task.from_dict(task_data) for task_data in data]
                    self._update_next_id()
            except (json.JSONDecodeError, KeyError, ValueError) as e:
                print(f"Błąd podczas ładowania zadań: {e}")
                self._tasks = []
                self._next_id = 1
    
    def save_tasks(self) -> bool:
        try:
            tasks_data = [task.to_dict() for task in self._tasks]
            with open(self.data_file, 'w', encoding='utf-8') as f:
                json.dump(tasks_data, f, ensure_ascii=False, indent=2)
            return True
        except Exception as e:
            print(f"Błąd podczas zapisywania zadań: {e}")
            return False
    
    def _update_next_id(self) -> None:
        if self._tasks:
            self._next_id = max(task.id for task in self._tasks) + 1
        else:
            self._next_id = 1
    
    def add_task(self, title: str, description: str = "") -> Task:
        if not title.strip():
            raise ValueError("Tytuł zadania nie może być pusty")
        
        task = Task(
            id=self._next_id,
            title=title.strip(),
            description=description.strip()
        )
        
        self._tasks.append(task)
        self._next_id += 1
        self.save_tasks()
        
        return task
    
    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        return next((task for task in self._tasks if task.id == task_id), None)
    
    def update_task(self, task_id: int, title: str = None, description: str = None) -> bool:
        task = self.get_task_by_id(task_id)
        if task:
            task.update_content(title, description)
            self.save_tasks()
            return True
        return False
    
    def toggle_task_completion(self, task_id: int) -> bool:
        task = self.get_task_by_id(task_id)
        if task:
            task.toggle_completion()
            self.save_tasks()
            return True
        return False
    
    def delete_task(self, task_id: int) -> bool:
        task = self.get_task_by_id(task_id)
        if task:
            self._tasks.remove(task)
            self.save_tasks()
            return True
        return False
    
    def get_all_tasks(self) -> List[Task]:
        return self._tasks.copy()
    
    def get_tasks_by_status(self, completed: bool) -> List[Task]:
        return [task for task in self._tasks if task.completed == completed]
    
    def get_pending_tasks(self) -> List[Task]:
        return self.get_tasks_by_status(False)
    
    def get_completed_tasks(self) -> List[Task]:
        return self.get_tasks_by_status(True)
    
    def get_tasks_sorted(self, by_date: bool = True, reverse: bool = True) -> List[Task]:
        if by_date:
            return sorted(self._tasks, 
                         key=lambda t: t.created_at or datetime.min, 
                         reverse=reverse)
        else:
            return sorted(self._tasks, key=lambda t: t.title.lower())
    
    def get_stats(self) -> dict:
        total = len(self._tasks)
        completed = len(self.get_completed_tasks())
        pending = len(self.get_pending_tasks())
        
        return {
            'total': total,
            'completed': completed,
            'pending': pending,
            'completion_rate': (completed / total * 100) if total > 0 else 0
        }
    
    def clear_completed_tasks(self) -> int:
        completed_count = len(self.get_completed_tasks())
        self._tasks = self.get_pending_tasks()
        self.save_tasks()
        return completed_count