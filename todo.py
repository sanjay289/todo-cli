
from __future__ import annotations
from dataclasses import dataclass, asdict
from typing import List, Optional
import json, time, os
from datetime import datetime

DATA_FILE = os.path.join(os.path.dirname(__file__), "tasks.json")

@dataclass
class Task:
    id: int
    text: str
    done: bool = False
    created_at: float = time.time()
    done_at: Optional[float] = None

    def to_row(self):
        created = datetime.fromtimestamp(self.created_at).strftime("%Y-%m-%d %H:%M")
        status = "✓" if self.done else "·"
        return [self.id, status, self.text, created]

class Store:
    def __init__(self, path: str = DATA_FILE):
        self.path = path
        self.tasks: List[Task] = []
        self._load()

    def _load(self):
        if os.path.exists(self.path):
            with open(self.path, "r", encoding="utf-8") as f:
                raw = json.load(f)
            self.tasks = [Task(**t) for t in raw]
        else:
            self.tasks = []

    def _save(self):
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump([asdict(t) for t in self.tasks], f, ensure_ascii=False, indent=2)

    def _next_id(self) -> int:
        return (max((t.id for t in self.tasks), default=0) + 1)

    # CRUD operations
    def add(self, text: str) -> Task:
        task = Task(id=self._next_id(), text=text.strip())
        self.tasks.append(task)
        self._save()
        return task

    def list(self, include_done: Optional[bool] = None) -> List[Task]:
        if include_done is None:
            return list(self.tasks)
        if include_done:
            return [t for t in self.tasks if t.done]
        else:
            return [t for t in self.tasks if not t.done]

    def mark_done(self, task_id: int) -> Task:
        t = self._get(task_id)
        if not t.done:
            t.done = True
            t.done_at = time.time()
            self._save()
        return t

    def remove(self, task_id: int) -> Task:
        t = self._get(task_id)
        self.tasks = [x for x in self.tasks if x.id != task_id]
        self._save()
        return t

    def clear(self):
        self.tasks = []
        self._save()

    def _get(self, task_id: int) -> Task:
        for t in self.tasks:
            if t.id == task_id:
                return t
        raise ValueError(f"Task id {task_id} not found")
