from sqlalchemy import Column, Integer, String, Text, Enum, ForeignKey, DateTime, func
import enum
from app.db.session import Base

class JobStatus(enum.StrEnum):
    open = "open"
    in_progress = "in_progress"
    completed = "completed"

class Job(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    title = Column(String, nullable=False)
    content = Column(Text, nullable=False)
    category = Column(String, nullable=False)
    status = Column(Enum(JobStatus, name="job_status"), nullable=False, default=JobStatus.open)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    freelancer_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
