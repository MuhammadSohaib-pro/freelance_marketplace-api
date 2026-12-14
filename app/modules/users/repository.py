from sqlalchemy.orm import Session
from sqlalchemy import select
from app.modules.users.models import User

def get_by_email(db: Session, email: str):
    return db.execute(select(User).where(User.email == email)).scalars().first()

def get_by_id(db: Session, id: int):
    return db.execute(select(User).where(User.id == id)).scalars().first()

def create(db:Session, user: User)-> User:
    db.add(user)
    db.commit()
    db.refresh(user)
    return user