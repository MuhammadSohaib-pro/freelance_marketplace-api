from datetime import datetime
from sqlalchemy import Text, Enum, ForeignKey, UniqueConstraint, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
import enum
from app.db.session import Base
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.modules.jobs.models import Job
    from app.modules.users.models import User

class ProposalStatus(enum.StrEnum):
    pending = "pending"
    accepted = "accepted"
    rejected = "rejected"

class Proposal(Base):
    __tablename__  = "proposals"
    __table_args__ = (UniqueConstraint("job_id", "user_id", name="un_proposal_job_user"),)


    id: Mapped[int] = mapped_column(primary_key=True)
    job_id: Mapped[int] = mapped_column(ForeignKey("jobs.id"))
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    cover_letter: Mapped[str] = mapped_column(Text)
    status: Mapped[ProposalStatus] = mapped_column(Enum(ProposalStatus, name="proposal_status"), default=ProposalStatus.pending)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    job: Mapped["Job"] = relationship(back_populates="proposals")
    user: Mapped["User"] = relationship(back_populates="proposals")