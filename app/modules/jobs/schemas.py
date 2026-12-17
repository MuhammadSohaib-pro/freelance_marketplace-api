from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime
from app.modules.jobs.models import JobStatus


class JobCreate(BaseModel):
    title: str = Field(min_length=3, max_length=100)
    content: str = Field(min_length=10, max_length=5000)
    category: str = Field(min_length=3, max_length=50)


class JobUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=3, max_length=100)
    content: str | None = Field(default=None, min_length=10, max_length=5000)
    category: str | None = Field(default=None, min_length=3, max_length=50)


class JobResponse(JobCreate):
    model_config = ConfigDict(from_attributes=True)
    id: int
    status: JobStatus
    user_id: int
    freelancer_id: int | None
    created_at: datetime