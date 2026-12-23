from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime


class ReviewCreate(BaseModel):
    review: str = Field(min_length=1, max_length=2000)
    rating: int = Field(ge=1, le=5)


class ReviewResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    review: str
    rating: int
    reviewer_id: int
    reviewee_id: int
    job_id: int
    created_at: datetime
