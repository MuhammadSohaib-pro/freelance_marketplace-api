from sqlalchemy.orm import Session
from sqlalchemy import select
from app.modules.reviews.models import Review


def create(db: Session, review: Review) -> Review:
    db.add(review)
    db.flush()
    db.refresh(review)
    return review


def get_by_job_id(db: Session, job_id: int):
    return db.execute(select(Review).where(Review.job_id == job_id)).scalars().first()
