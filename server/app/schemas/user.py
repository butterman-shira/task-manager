from typing import Literal

from pydantic import BaseModel, Field


class UserCreate(BaseModel):
    username: str = Field(pattern=r"^[a-z][a-z0-9_]{2,29}$")
    full_name: str = Field(min_length=2, max_length=80)
    password: str = Field(min_length=8, max_length=36)
    role: Literal["admin", "developer", "viewer"] = "viewer"


class UserUpdate(BaseModel):
    full_name: str = Field(min_length=2, max_length=80)
    role: Literal["admin", "developer", "viewer"]