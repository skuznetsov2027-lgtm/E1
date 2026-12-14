import uuid
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from app.models.domain import TaskPriority, TaskStatus


class TaskBase(BaseModel):
    title: str = Field(..., min_length=3, max_length=255)
    description: str | None = None
    status: TaskStatus = TaskStatus.TODO
    priority: TaskPriority = TaskPriority.MEDIUM
    due_date: datetime | None = None
    position: int = Field(default=0, ge=0)

class TaskCreate(TaskBase):
    project_id: uuid.UUID
    assignee_id: uuid.UUID | None = None

class TaskUpdate(BaseModel):
    title: str | None = Field(None, min_length=3, max_length=255)
    description: str | None = None
    status: TaskStatus | None = None
    priority: TaskPriority | None = None
    due_date: datetime | None = None
    position: int | None = Field(None, ge=0)
    assignee_id: uuid.UUID | None = None

class TaskRead(TaskBase):
    id: uuid.UUID
    project_id: uuid.UUID
    assignee_id: uuid.UUID | None
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)