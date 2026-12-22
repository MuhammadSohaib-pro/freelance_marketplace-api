from sqlalchemy.orm import Session

from app.core.exceptions import (
    ForbiddenException,
    JobNotEditableException,
    JobNotFoundException,
    JobNotInProgressException,
)
from app.modules.jobs import repository
from app.modules.jobs.models import Job, JobStatus
from app.modules.jobs.schemas import JobCreate, JobUpdate
from app.modules.users.models import User

def create_job(db: Session, data: JobCreate, current_user: User) -> Job:
    job = Job(
        title=data.title,
        content=data.content,
        category=data.category,
        user_id=current_user.id,
    )
    return repository.create(db, job)
    
def get_job_by_id(db: Session, job_id: int) -> Job:
    job = repository.get_by_id(db, job_id)
    if job is None:
        raise JobNotFoundException()
    return job

def get_jobs(db: Session, category: str | None, limit: int, offset: int):
    return repository.list_open(db, category=category, limit=limit, offset=offset)

def _get_editable_job(db: Session, job_id: int, current_user: User) -> Job:
    job = get_job_by_id(db, job_id)
    if job.user_id != current_user.id:
        raise ForbiddenException()
    if job.status != JobStatus.open:
        raise JobNotEditableException()
    return job

def update_job(db: Session, job_id: int, data: JobUpdate, current_user: User) -> Job:
    job = _get_editable_job(db, job_id, current_user)
    for field, value in data.model_dump(exclude_unset=True, exclude_none=True).items():
        setattr(job, field, value)
    return repository.update(db, job)

def delete_job(db: Session, job_id: int, current_user: User) -> None:
    job = _get_editable_job(db, job_id, current_user)
    repository.delete(db, job)

def complete_job(db: Session, job_id: int, current_user: User) -> Job:
    job = get_job_by_id(db, job_id)
    if job.user_id != current_user.id:
        raise ForbiddenException()
    if job.status != JobStatus.in_progress:
        raise JobNotInProgressException()
    try:
        job.status = JobStatus.completed
        db.commit()
    except Exception:
        db.rollback()
        raise
    return job