from sqlalchemy import Column, Integer, String, Enum, DateTime, func
import enum
from app.db.session import Base

class UserRole(enum.StrEnum):
    client = "client"
    freelancer = "freelancer"


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    role = Column(Enum(UserRole, name="user_role"), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
