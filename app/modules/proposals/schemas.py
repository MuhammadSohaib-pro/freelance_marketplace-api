from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime
from app.modules.proposals.models import ProposalStatus


class ProposalCreate(BaseModel):
    cover_letter: str = Field(min_length=10, max_length=5000)


class ProposalResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    job_id: int
    user_id: int
    cover_letter: str
    status: ProposalStatus
    created_at: datetime