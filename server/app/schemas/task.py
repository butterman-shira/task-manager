from datetime import date
from typing import Literal

from pydantic import BaseModel, Field


class TaskCreate(BaseModel):
    project_id: int
    title: str = Field(min_length=2, max_length=150)
    description: str = Field(default="", max_length=4000)
    priority: Literal["low", "medium", "high"] = "medium"
    due_date: date | None = None