from sqlalchemy import Column, Integer, Text, Enum, ForeignKey, UniqueConstraint, DateTime, func
import enum
from app.db.session import Base

class ProposalStatus(enum.StrEnum):
    pending = "pending"
    accepted = "accepted"
    rejected = "rejected"

class Proposal(Base):
    __tablename__  = "proposals"
    __table_args__ = (UniqueConstraint("job_id", "user_id", name="un_proposal_job_user"),)


    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    job_id = Column(Integer, ForeignKey("jobs.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    cover_letter = Column(Text, nullable=False)
    status = Column(Enum(ProposalStatus, name="proposal_status"), nullable=False, default=ProposalStatus.pending)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)