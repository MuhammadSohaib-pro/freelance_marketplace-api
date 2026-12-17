from sqlalchemy.orm import Session
from sqlalchemy import select
from app.modules.jobs.models import Job, JobStatus

def create(db:Session, user: Job)-> Job:
    db.add(user)
    db.commit()
    db.refresh(user)
    return user    

def list_open(db: Session, category: str | None = None, limit: int = 10, offset: int = 0):
    query = select(Job).where(Job.status == JobStatus.open)
    if category:
        query = query.where(Job.category == category)
    query = query.order_by(Job.created_at.desc()).limit(limit).offset(offset)
    return db.execute(query).scalars().all()

def get_by_id(db: Session, id: int):
    return db.execute(select(Job).where(Job.id == id)).scalars().first()

def update(db: Session, job: Job)-> Job:
    db.add(job)
    db.commit()
    db.refresh(job)
    return job

def delete(db: Session, job: Job):
    db.delete(job)
    db.commit()