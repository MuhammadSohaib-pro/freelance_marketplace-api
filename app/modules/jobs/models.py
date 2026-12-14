from sqlalchemy import Text, Enum, ForeignKey, DateTime, func
from datetime import datetime
from sqlalchemy.orm import Mapped, mapped_column, relationship
import enum
from app.db.session import Base
from typing import Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from app.modules.proposals.models import Proposal
    from app.modules.reviews.models import Review
    from app.modules.users.models import User

class JobStatus(enum.StrEnum):
    open = "open"
    in_progress = "in_progress"
    completed = "completed"

class Job(Base):
    __tablename__ = "jobs"

    id: Mapped[int] = mapped_column(primary_key=True, index=True, autoincrement=True)
    title: Mapped[str]
    content: Mapped[str] = mapped_column(Text)
    category: Mapped[str]
    status: Mapped[JobStatus] = mapped_column(Enum(JobStatus, name="job_status"), default=JobStatus.open)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    freelancer_id:Mapped[int | None] = mapped_column(ForeignKey("users.id"))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    user: Mapped["User"] = relationship(back_populates="jobs", foreign_keys=[user_id])
    freelancer: Mapped[Optional["User"]] = relationship(back_populates="freelancer_jobs", foreign_keys=[freelancer_id])

    proposals: Mapped[list["Proposal"]] = relationship(back_populates="job")
    review: Mapped[Optional["Review"]] = relationship(back_populates="job", uselist=False)
