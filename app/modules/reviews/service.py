from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.core.exceptions import (
    ForbiddenException,
    JobNotFoundException,
    JobNotCompletedException,
    ReviewAlreadyExistsException,
)
from app.modules.jobs import repository as job_repository
from app.modules.jobs.models import JobStatus
from app.modules.reviews import repository
from app.modules.reviews.schemas import ReviewCreate
from app.modules.reviews.models import Review
from app.modules.users.models import User


def create_review(db: Session, job_id: int, data: ReviewCreate, current_user: User) -> Review:
    job = job_repository.get_by_id(db=db, id=job_id)
    if job is None:
        raise JobNotFoundException()
    if job.user_id != current_user.id:
        raise ForbiddenException()
    if job.status != JobStatus.completed:
        raise JobNotCompletedException()
    existing = repository.get_by_job_id(
        db=db, job_id=job_id)

    if existing:
        raise ReviewAlreadyExistsException()
    
    review = Review(
        job_id=job_id,
        reviewer_id=current_user.id,
        reviewee_id=job.freelancer_id,
        review=data.review,
        rating=data.rating
    )   

    try:
        repository.create(db, review)
        db.commit()
    except IntegrityError:
        db.rollback()
        raise ReviewAlreadyExistsException()
    except Exception:
        db.rollback()
        raise
    return review
