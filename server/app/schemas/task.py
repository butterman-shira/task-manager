from datetime import date
from typing import Literal

from pydantic import BaseModel, Field


class TaskUpdate(BaseModel):
    title: str = Field(min_length=2, max_length=150)
    description: str = Field(default="", max_length=4000)
    priority: Literal["low", "medium", "high"] = "medium"
    due_date: date | None = None


class TaskCreate(TaskUpdate):
    project_id: int

class TaskFilters(BaseModel):
    title: str | None = None
    status: Literal["open", "in_progress", "done", "closed"] | None = None
    priority: Literal["low", "medium", "high"] | None = None
    assignee_id: int | None = None