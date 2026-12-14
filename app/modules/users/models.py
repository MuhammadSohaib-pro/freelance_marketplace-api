from sqlalchemy import String, Enum, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime
import enum
from app.db.session import Base
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from app.modules.jobs.models import Job
    from app.modules.proposals.models import Proposal

class UserRole(enum.StrEnum):
    client = "client"
    freelancer = "freelancer"


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String, unique=True, index=True)
    hashed_password: Mapped[str]
    role: Mapped[UserRole] = mapped_column(Enum(UserRole, name="user_role"))
    created_at:Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    jobs: Mapped[list["Job"]] = relationship(back_populates="user", foreign_keys="Job.user_id")
    freelancer_jobs: Mapped[list["Job"]] = relationship(back_populates="freelancer", foreign_keys="Job.freelancer_id")
    proposals: Mapped[list["Proposal"]] = relationship(back_populates="user")
