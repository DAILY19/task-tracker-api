from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime
from app.models import PriorityEnum, StatusEnum


# ─── Auth ────────────────────────────────────────────────────────────────────

class UserCreate(BaseModel):
    email: EmailStr
    username: str = Field(..., min_length=1, pattern=r"\S")
    password: str


class UserOut(BaseModel):
    id: int
    email: str
    username: str
    created_at: datetime

    model_config = {"from_attributes": True}


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class LoginRequest(BaseModel):
    username: str = Field(..., min_length=1, pattern=r"\S")
    password: str


# ─── Tasks ───────────────────────────────────────────────────────────────────

class TaskCreate(BaseModel):
    title: str = Field(..., min_length=1, pattern=r"\S")
    description: Optional[str] = ""
    priority: Optional[PriorityEnum] = PriorityEnum.medium
    due_date: Optional[str] = None


class TaskUpdate(BaseModel):
    title: Optional[str] = Field(default=None, min_length=1, pattern=r"\S")
    description: Optional[str] = None
    priority: Optional[PriorityEnum] = None
    status: Optional[StatusEnum] = None
    due_date: Optional[str] = None


class TaskOut(BaseModel):
    id: int
    title: str
    description: str
    priority: PriorityEnum
    status: StatusEnum
    due_date: Optional[str]
    created_at: datetime
    owner_id: int

    model_config = {"from_attributes": True}
